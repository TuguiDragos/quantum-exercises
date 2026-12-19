"""Parent side of the runner: spawn the worker and read back its verdict."""

from __future__ import annotations

import contextlib
import json
import os
import subprocess
import sys
import tempfile
import threading
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Literal

from quantum_exercises import invocation
from quantum_exercises.backends import LOCAL_REASON_ENV, OFFLINE_ENV
from quantum_exercises.registry import Exercise

Outcome = Literal["pass", "fail", "error", "internal_error", "timeout", "crash"]

# Caps memory use when an exercise prints in a runaway loop.
MAX_CAPTURED_BYTES = 64 * 1024

# The worker clips what it writes, so a verdict stays under 3 MiB even when every
# character needs escaping. Reading is bounded anyway: other code can write there.
MAX_VERDICT_BYTES = 4 * 1024 * 1024


@dataclass
class RunResult:
    outcome: Outcome
    message: str = ""
    detail: str | None = None
    hint: str | None = None
    artifacts: list[dict] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    line: int | None = None
    error_type: str | None = None
    stdout: str = ""
    stderr: str = ""
    duration: float = 0.0

    @property
    def passed(self) -> bool:
        return self.outcome == "pass"


class _BoundedReader(threading.Thread):
    """Drain a pipe to the end, keeping at most ``limit`` bytes, so the child never blocks."""

    def __init__(self, stream, limit: int = MAX_CAPTURED_BYTES) -> None:
        super().__init__(daemon=True)
        self._stream = stream
        self._limit = limit
        self._chunks: list[bytes] = []
        self.kept = 0
        self.total = 0

    def run(self) -> None:
        try:
            while True:
                # read1, not read: read(n) waits for n bytes or EOF, which never comes
                # if a grandchild holds the pipe open.
                chunk = self._stream.read1(8192)
                if not chunk:
                    break
                self.total += len(chunk)
                if self.kept < self._limit:
                    room = self._limit - self.kept
                    self._chunks.append(chunk[:room])
                    self.kept += min(room, len(chunk))
        except (ValueError, OSError):
            pass
        finally:
            with contextlib.suppress(OSError):
                self._stream.close()

    def text(self) -> str:
        body = b"".join(self._chunks).decode("utf-8", errors="replace")
        dropped = self.total - self.kept
        if dropped > 0:
            body += f"\n... {dropped} further bytes were produced and discarded ...\n"
        return body


def _child_env(
    exercise: Exercise, *, allow_hardware: bool, local_reason: str | None = None
) -> dict[str, str]:
    env = {
        **os.environ,
        # Keeps the cwd off sys.path; worker.py also drops a PYTHONPATH entry for it.
        "PYTHONSAFEPATH": "1",
        # Keeps __pycache__ out of the exercise directories.
        "PYTHONDONTWRITEBYTECODE": "1",
        # Circuit drawings need UTF-8 even on a console with another locale.
        "PYTHONIOENCODING": "utf-8",
        # Keep colored tracebacks and output out of our palette.
        "PYTHON_COLORS": "0",
        "NO_COLOR": "1",
        "PYTHONUTF8": "1",
    }
    env.pop(LOCAL_REASON_ENV, None)
    if exercise.hardware and not allow_hardware:
        # No consent to use a QPU. An existing QX_OFFLINE is never cleared.
        env[OFFLINE_ENV] = "1"
        if local_reason:
            env[LOCAL_REASON_ENV] = local_reason
    return env


def _spawn_kwargs() -> dict:
    """Put the child in its own group, so a timeout can take its children too."""
    if os.name == "nt":  # pragma: no cover - exercised only on Windows
        return {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP}
    return {"start_new_session": True}


def _process_group(process: subprocess.Popen) -> int | None:
    """The process group of the child, read once up front, before its pid can be reused."""
    if os.name == "nt":  # pragma: no cover - exercised only on Windows
        return None
    try:
        return os.getpgid(process.pid)
    except (ProcessLookupError, PermissionError, OSError):  # pragma: no cover
        return None


def _kill_tree(process: subprocess.Popen, pgid: int | None = None) -> None:
    """Kill the worker and anything it spawned."""
    if os.name == "nt":  # pragma: no cover - exercised only on Windows
        subprocess.run(  # noqa: S603, S607 - fixed argv, no shell
            ["taskkill", "/F", "/T", "/PID", str(process.pid)],
            capture_output=True,
            check=False,
        )
    else:
        import signal

        group = pgid if pgid is not None else _process_group(process)
        if group is not None:
            with contextlib.suppress(ProcessLookupError, PermissionError, OSError):
                os.killpg(group, signal.SIGKILL)

    with contextlib.suppress(OSError):
        process.kill()
    # Reap it to avoid a zombie.
    with contextlib.suppress(subprocess.TimeoutExpired):
        process.wait(timeout=5)


def run_exercise(
    exercise: Exercise,
    *,
    root: Path,
    target: Path | None = None,
    timeout: int | None = None,
    allow_hardware: bool = False,
    local_reason: str | None = None,
) -> RunResult:
    """Run one exercise in a child process and return a structured verdict.

    ``allow_hardware`` defaults to False so no caller spends QPU quota by accident.
    ``local_reason`` says why a hardware exercise stays local, for its result panel.
    """
    target = target or exercise.exercise_file
    if not target.is_file():
        return RunResult(
            outcome="internal_error",
            message=f"{target} does not exist.",
            detail=(
                f"The exercise file is missing. `{invocation()} reset` can restore it "
                "from the template."
            ),
        )

    limit = timeout if timeout is not None else exercise.timeout
    started = time.monotonic()

    with tempfile.TemporaryDirectory(prefix="qx-run-") as tmp:
        result_path = Path(tmp) / "result.json"
        command = [
            sys.executable,
            "-m",
            "quantum_exercises.worker",
            str(exercise.path),
            str(result_path),
            "--file",
            str(target),
        ]

        process = subprocess.Popen(  # noqa: S603 - fixed argv, no shell
            command,
            cwd=root,
            stdin=subprocess.DEVNULL,  # exercise code must not eat what the user types
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            env=_child_env(exercise, allow_hardware=allow_hardware, local_reason=local_reason),
            **_spawn_kwargs(),
        )

        pgid = _process_group(process)

        # Always kill the group on the way out: Ctrl-C reaches only this process, and
        # leftover grandchildren would keep the pipes open.
        try:
            out_reader = _BoundedReader(process.stdout)
            err_reader = _BoundedReader(process.stderr)
            out_reader.start()
            err_reader.start()

            timed_out = False
            try:
                returncode = process.wait(timeout=limit)
            except subprocess.TimeoutExpired:
                timed_out = True
                _kill_tree(process, pgid)
                returncode = process.returncode if process.returncode is not None else -1
            else:
                # Kill leftovers before joining, or they hold the pipes open.
                _kill_tree(process, pgid)

            out_reader.join(timeout=5)
            err_reader.join(timeout=5)
            stdout, stderr = out_reader.text(), err_reader.text()
            duration = time.monotonic() - started

            # Even after a timeout: the worker may have finished while a grandchild ran on.
            payload = _read_payload(result_path)

            if payload is None:
                if timed_out:
                    return RunResult(
                        outcome="timeout",
                        message=(
                            f"Your code did not finish within {limit} seconds, so it was stopped."
                        ),
                        detail=_timeout_detail(exercise, explicit=timeout is not None),
                        stdout=stdout,
                        stderr=stderr,
                        duration=duration,
                    )
                # No result file means the process died outright (os._exit, segfault).
                return RunResult(
                    outcome="crash",
                    message="Your code stopped the whole process before it could be checked.",
                    detail=(
                        f"The process exited with code {returncode}. Calling `os._exit()`, or a "
                        "crash inside a compiled extension, does this."
                    ),
                    stdout=stdout,
                    stderr=stderr,
                    duration=duration,
                )
        finally:
            _kill_tree(process, pgid)

    return RunResult(
        outcome=payload.get("outcome", "internal_error"),
        message=payload.get("message", ""),
        detail=payload.get("detail"),
        hint=payload.get("hint"),
        artifacts=[a for a in (payload.get("artifacts") or []) if isinstance(a, dict)],
        warnings=payload.get("warnings") or [],
        line=payload.get("line"),
        error_type=payload.get("error_type"),
        stdout=stdout,
        stderr=stderr,
        duration=duration,
    )


def _timeout_detail(exercise: Exercise, *, explicit: bool) -> str:
    """Point at the limit the reader actually set: --timeout or meta.toml."""
    where = (
        "pass a larger `--timeout`" if explicit else f"raise `timeout` in {exercise.slug}/meta.toml"
    )
    return (
        "An endless `while` loop is the usual cause. If this exercise genuinely "
        f"needs longer, {where}."
    )


def ran_on(artifacts: list[dict]) -> str | None:
    """Which backend an exercise reported running on, if any artifact said so."""
    for artifact in artifacts:
        if not isinstance(artifact, dict):
            continue
        meta = artifact.get("meta") or {}
        if isinstance(meta, dict) and meta.get("ran_on"):
            return str(meta["ran_on"])
    return None


def _read_payload(path: Path) -> dict | None:
    if not path.is_file():
        return None
    try:
        with path.open("rb") as handle:
            raw = handle.read(MAX_VERDICT_BYTES + 1)
        if len(raw) > MAX_VERDICT_BYTES:
            return _oversized_verdict()
        # ValueError covers bytes that are not UTF-8 as well as broken JSON.
        payload = json.loads(raw)
    except (ValueError, OSError):
        return None
    return payload if isinstance(payload, dict) else None


def _oversized_verdict() -> dict:
    return {
        "outcome": "internal_error",
        "message": "The verdict of this run was too large to read, so your answer was not judged.",
        "detail": (
            f"The verdict file holds more than {MAX_VERDICT_BYTES // (1024 * 1024)} MiB, "
            "far more than a verdict needs."
        ),
    }


__all__ = [
    "MAX_CAPTURED_BYTES",
    "MAX_VERDICT_BYTES",
    "Outcome",
    "RunResult",
    "ran_on",
    "run_exercise",
]
