"""Choose the most realistic backend available and say which one it is.

A real QPU comes first, then Aer with the noise model of a fake backend, then plain
Aer, so the hardware exercise finishes with no IBM account, network or QPU time.
"""

from __future__ import annotations

import contextlib
import logging
import os
from collections.abc import Iterator
from dataclasses import dataclass
from typing import Any, Literal

Kind = Literal["hardware", "noisy_simulator", "simulator"]

# Set to any non-empty value to keep every exercise off real hardware. CI sets it.
OFFLINE_ENV = "QX_OFFLINE"
# Set by the runner next to QX_OFFLINE, so the result says why the run stayed local.
LOCAL_REASON_ENV = "QX_LOCAL_REASON"

# A 5-qubit Falcon snapshot: small, always present in qiskit-ibm-runtime, and
# realistic enough that a Bell state shows visible 01/10 leakage.
FAKE_BACKEND = "FakeManilaV2"


@dataclass
class Selection:
    backend: Any
    kind: Kind
    name: str
    reason: str

    @property
    def is_hardware(self) -> bool:
        return self.kind == "hardware"

    def describe(self) -> str:
        labels = {
            "hardware": "real QPU",
            "noisy_simulator": "local simulator with a hardware noise model",
            "simulator": "local noiseless simulator",
        }
        return f"{labels[self.kind]}: {self.name}"


def offline() -> bool:
    return bool(os.environ.get(OFFLINE_ENV))


def account_found() -> bool:
    """Whether qiskit-ibm-runtime has an account to use, read locally with no network call."""
    try:
        from qiskit_ibm_runtime.accounts import AccountManager, AccountNotFoundError
    except ImportError:
        return False
    try:
        AccountManager.get()
    except AccountNotFoundError:
        return False
    except Exception:  # noqa: BLE001 - a broken account is still one; the peek reports it
        return True
    return True


@contextlib.contextmanager
def quiet_runtime() -> Iterator[list[str]]:
    """Collect the log lines of the runtime client instead of letting them print.

    It logs ordinary events at WARNING, which would land raw in tables and prompts.
    """
    logger = logging.getLogger("qiskit_ibm_runtime")
    collected: list[str] = []

    class _Collect(logging.Handler):
        def emit(self, record: logging.LogRecord) -> None:
            collected.append(record.getMessage())

    handler = _Collect()
    # The client installs its own StreamHandler with propagate=False, so swap its
    # handlers out, then restore them exactly.
    existing = logger.handlers[:]
    propagated = logger.propagate
    logger.handlers = [handler]
    logger.propagate = False
    try:
        yield collected
    finally:
        logger.handlers = existing
        logger.propagate = propagated


def _noisy_simulator(reason: str) -> Selection:
    from qiskit_aer import AerSimulator

    try:
        from qiskit_ibm_runtime import fake_provider

        fake = getattr(fake_provider, FAKE_BACKEND)()
        backend = AerSimulator.from_backend(fake)
        return Selection(backend, "noisy_simulator", f"aer({FAKE_BACKEND})", reason)
    except Exception as exc:  # noqa: BLE001 - fall through to the noiseless simulator
        # Say the noise model is missing, or a noise exercise silently has none.
        return Selection(
            AerSimulator(),
            "simulator",
            "aer",
            f"{reason}; {FAKE_BACKEND} would not load either "
            f"({type(exc).__name__}: {exc}), so there is no noise model",
        )


def get_backend(*, min_num_qubits: int = 2, prefer_hardware: bool = True) -> Selection:
    """Return the most realistic backend currently available."""
    if not prefer_hardware:
        from qiskit_aer import AerSimulator

        return Selection(AerSimulator(), "simulator", "aer", "hardware was not requested")

    if offline():
        reason = os.environ.get(LOCAL_REASON_ENV)
        return _noisy_simulator(reason or f"{OFFLINE_ENV} is set, so no network call was made")

    try:
        from qiskit_ibm_runtime import QiskitRuntimeService
    except ImportError:
        return _noisy_simulator("qiskit-ibm-runtime is not installed")

    try:
        service = QiskitRuntimeService()
    except Exception as exc:  # noqa: BLE001 - AccountNotFoundError and friends
        # Include the message: e.g. InvalidAccountError says which token to check.
        return _noisy_simulator(f"no usable IBM account ({type(exc).__name__}: {exc})")

    try:
        backend = service.least_busy(
            min_num_qubits=min_num_qubits, operational=True, simulator=False
        )
    except Exception as exc:  # noqa: BLE001 - network, auth, or quota failures
        return _noisy_simulator(f"could not reach a QPU ({type(exc).__name__}: {exc})")

    if backend is None:
        return _noisy_simulator("no operational QPU was available")

    return Selection(backend, "hardware", backend.name, "least busy operational QPU")


@dataclass
class Queue:
    """What the least busy QPU looks like right now, before anything is sent."""

    name: str
    pending: int


def queue_peek(*, min_num_qubits: int = 2) -> Queue | None:
    """The least busy QPU and its queue length, or None if hardware is out of reach.

    Asks only for status, so it costs no QPU time.
    """
    if offline():
        return None
    try:
        from qiskit_ibm_runtime import QiskitRuntimeService

        # Unlike get_backend, this runs in the terminal itself, not in a piped worker.
        with quiet_runtime():
            backend = QiskitRuntimeService().least_busy(
                min_num_qubits=min_num_qubits, operational=True, simulator=False
            )
            if backend is None:
                return None
            return Queue(backend.name, int(backend.status().pending_jobs))
    except Exception:  # noqa: BLE001 - a peek that fails is simply no answer
        return None


def to_isa(circuit, backend, *, optimization_level: int = 1):
    """Transpile to the instruction set of the backend, which hardware requires."""
    from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager

    pass_manager = generate_preset_pass_manager(
        optimization_level=optimization_level, backend=backend
    )
    return pass_manager.run(circuit)


def sample(circuit, selection: Selection, *, shots: int = 1024) -> dict[str, int]:
    """Run an ISA circuit on the selected backend and return counts."""
    if selection.is_hardware:
        # The client-side executor Sampler; in runtime 0.53, SamplerV2 is an alias of it.
        from qiskit_ibm_runtime.executor_sampler import Sampler

        result = Sampler(mode=selection.backend).run([circuit], shots=shots).result()
        return single_register_counts(result[0])

    # A fresh qiskit_aer SamplerV2() would ignore the backend and its noise model.
    counts = selection.backend.run(circuit, shots=shots).result().get_counts()
    return _normalize_counts(counts)


def _normalize_counts(counts) -> dict[str, int]:
    """Plain dict of str to int, rejecting the multi-register case like the V2 path."""
    normalized: dict[str, int] = {}
    for key, value in dict(counts).items():
        label = str(key)
        if " " in label:
            raise ValueError(
                f"The circuit has several classical registers (outcome {label!r}); "
                "this helper expects exactly one."
            )
        normalized[label] = int(value)
    return normalized


def single_register_counts(pub_result) -> dict[str, int]:
    """Read counts without hardcoding a register name (`meas` or a custom one)."""
    fields = list(pub_result.data.keys())
    if not fields:
        raise ValueError(
            "The result carries no classical register, which means the circuit had no "
            "measurement. Add qc.measure_all() before running it."
        )
    if len(fields) > 1:
        raise ValueError(
            f"The circuit has several classical registers ({fields}); "
            "pick one explicitly with result[0].data.<name>.get_counts()."
        )
    return dict(getattr(pub_result.data, fields[0]).get_counts())


def noise_model(selection: Selection):
    """The noise model actually in force, or None for a noiseless backend."""
    options = getattr(selection.backend, "options", None)
    return getattr(options, "noise_model", None)


__all__ = [
    "FAKE_BACKEND",
    "LOCAL_REASON_ENV",
    "OFFLINE_ENV",
    "Kind",
    "Queue",
    "Selection",
    "account_found",
    "get_backend",
    "noise_model",
    "offline",
    "queue_peek",
    "quiet_runtime",
    "sample",
    "single_register_counts",
    "to_isa",
]
