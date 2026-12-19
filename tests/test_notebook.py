"""Run every code cell of every notebook under notebooks/, so a Qiskit change fails CI."""

from __future__ import annotations

import contextlib
import io
import json
from pathlib import Path

import pytest

NOTEBOOKS_DIR = "notebooks"

# Named, so deleting or renaming one fails rather than silently dropping out.
EXPECTED = frozenset(
    {"playground", "lab-1-qiskit-patterns", "lab-2-noise", "lab-3-dynamic-circuits"}
)


def _notebook_paths(root: Path) -> list[Path]:
    return sorted(
        path
        for path in (root / NOTEBOOKS_DIR).glob("*.ipynb")
        if ".ipynb_checkpoints" not in path.parts
    )


def pytest_generate_tests(metafunc: pytest.Metafunc) -> None:
    """One case per notebook on disk, named after the file."""
    if "notebook_path" not in metafunc.fixturenames:
        return
    from quantum_exercises.registry import find_project_root

    found = _notebook_paths(find_project_root(Path(__file__).resolve().parent.parent))
    metafunc.parametrize("notebook_path", found, ids=[path.stem for path in found])


@pytest.fixture
def notebook(notebook_path: Path) -> dict:
    return json.loads(notebook_path.read_text(encoding="utf-8"))


def test_every_expected_notebook_is_present(root: Path) -> None:
    names = {path.stem for path in _notebook_paths(root)}
    assert names >= EXPECTED, f"missing from {NOTEBOOKS_DIR}/: {sorted(EXPECTED - names)}"


def test_is_a_valid_notebook(notebook: dict) -> None:
    assert notebook["nbformat"] == 4
    assert notebook["cells"]
    assert notebook["metadata"]["kernelspec"]["name"] == "python3"


def test_carries_no_outputs(notebook: dict) -> None:
    """What nbstripout exists to guarantee: no stored outputs, no stray job ids."""
    for index, cell in enumerate(notebook["cells"]):
        if cell["cell_type"] != "code":
            continue
        assert cell["outputs"] == [], f"cell {index} has stored output"
        assert cell["execution_count"] is None, f"cell {index} has an execution count"


def test_opens_with_a_title(notebook: dict) -> None:
    """The first cell names the notebook, so it does not open as a wall of code."""
    first = notebook["cells"][0]
    assert first["cell_type"] == "markdown"
    assert "".join(first["source"]).lstrip().startswith("# ")


def test_every_code_cell_runs(
    notebook: dict, notebook_path: Path, root: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    import matplotlib

    # Headless: the notebooks draw figures and there is no display in CI.
    matplotlib.use("Agg")
    monkeypatch.chdir(root)

    name = notebook_path.name
    namespace: dict = {"__name__": "__notebook__"}
    for index, cell in enumerate(notebook["cells"]):
        if cell["cell_type"] != "code":
            continue
        source = "".join(cell["source"])
        try:
            exec(compile(source, f"<{name} cell {index}>", "exec"), namespace)  # noqa: S102
        except Exception as exc:  # noqa: BLE001 - reported with the offending cell
            pytest.fail(f"{name} cell {index} failed: {type(exc).__name__}: {exc}\n\n{source}")


@pytest.fixture(scope="module")
def noise_lab_on_eagle(root: Path) -> dict:
    """Lab 2 up to its GHZ table, on FakeSherbrooke swapped in as the lab describes.

    Holds the device, what each code cell printed, and the circuits the GHZ cell
    handed to a simulator.
    """
    from qiskit_aer import AerSimulator

    path = root / NOTEBOOKS_DIR / "lab-2-noise.ipynb"
    notebook = json.loads(path.read_text(encoding="utf-8"))
    namespace: dict = {"__name__": "__notebook__"}
    printed: list[str] = []
    simulated: list = []
    real_run = AerSimulator.run

    def recording_run(self, circuits, *args, **kwargs):
        simulated.append(circuits)
        return real_run(self, circuits, *args, **kwargs)

    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(AerSimulator, "run", recording_run)
        for index, cell in enumerate(notebook["cells"]):
            if cell["cell_type"] != "code":
                continue
            source = "".join(cell["source"]).replace("FakeManilaV2", "FakeSherbrooke")
            if 'target["cx"]' in source:  # the table cell, edited as the lab says
                source = source.replace("cx", "ecr")
            simulated.clear()
            shown = io.StringIO()
            with contextlib.redirect_stdout(shown):
                exec(compile(source, f"<{path.name} cell {index}>", "exec"), namespace)  # noqa: S102
            printed.append(shown.getvalue())
            if "def ghz(" in source:
                break
    return {"device": namespace["device"], "printed": printed, "simulated": list(simulated)}


class TestTheNoiseLabOnAnotherDevice:
    """Lab 2 ends by suggesting a newer device. What it shows must stay true on one.

    The swap is made as the lab describes, on an Eagle device, whose two qubit gate
    works in one direction only.
    """

    def test_the_first_cell_describes_the_device_in_use(self, noise_lab_on_eagle: dict) -> None:
        first = noise_lab_on_eagle["printed"][0]
        assert "fake_sherbrooke: 127 qubits, two qubit gate ecr" in first
        assert "manila" not in first.lower()

    def test_every_ghz_gate_runs_where_the_device_has_it(self, noise_lab_on_eagle: dict) -> None:
        """NoiseModel.from_backend gives an error only to the gates the target lists,
        each on its own qubits in its own direction. A gate anywhere else is noiseless.
        """
        from qiskit.circuit import Gate

        device = noise_lab_on_eagle["device"]
        checked = 0
        for circuit in noise_lab_on_eagle["simulated"]:
            for instruction in circuit.data:
                gate = instruction.operation
                if not isinstance(gate, Gate) or gate.num_qubits != 2:
                    continue
                qubits = tuple(circuit.find_bit(qubit).index for qubit in instruction.qubits)
                assert device.target.instruction_supported(gate.name, qubits), (
                    f"{gate.name} on {qubits} is not a gate the device has, so it runs noiseless"
                )
                checked += 1
        assert checked, "the GHZ cell ran no two qubit gate at all"
