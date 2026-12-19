"""Subprocess isolation: what happens when a learner file misbehaves."""

from __future__ import annotations

import dataclasses
import io
import os
import time
from pathlib import Path

import pytest

from quantum_exercises import runner
from quantum_exercises.backends import LOCAL_REASON_ENV, OFFLINE_ENV
from quantum_exercises.registry import Exercise, load_exercise
from quantum_exercises.runner import MAX_CAPTURED_BYTES, ran_on, run_exercise

CHECK_SOURCE = """
from quantum_exercises.checks import CheckFailed, require, text_artifact


def check(mod):
    value = require(mod, "answer")
    if value != 42:
        raise CheckFailed(f"answer is {value}, expected 42")
    return text_artifact("ok", caption="result")
"""


@pytest.fixture
def synthetic(tmp_path: Path) -> Exercise:
    path = tmp_path / "exercises" / "01_synthetic"
    path.mkdir(parents=True)
    (path / "meta.toml").write_text(
        'title = "Synthetic"\nact = "Act I"\nsummary = "For tests"\n', encoding="utf-8"
    )
    (path / "check.py").write_text(CHECK_SOURCE, encoding="utf-8")
    (path / "solution.py").write_text("answer = 42\n", encoding="utf-8")
    (path / "exercise.py").write_text("answer = None\n", encoding="utf-8")
    return load_exercise(path)


def _write(exercise: Exercise, source: str) -> None:
    exercise.exercise_file.write_text(source, encoding="utf-8")


def test_passing_run(synthetic: Exercise, tmp_path: Path) -> None:
    _write(synthetic, "answer = 42\n")
    result = run_exercise(synthetic, root=tmp_path)
    assert result.passed
    assert result.artifacts[0]["payload"] == "ok"


def test_failing_check_reports_the_message(synthetic: Exercise, tmp_path: Path) -> None:
    _write(synthetic, "answer = 7\n")
    result = run_exercise(synthetic, root=tmp_path)
    assert result.outcome == "fail"
    assert "expected 42" in result.message


def test_exception_is_translated_and_located(synthetic: Exercise, tmp_path: Path) -> None:
    _write(synthetic, "from qiskit import execute\n\nanswer = 42\n")
    result = run_exercise(synthetic, root=tmp_path)
    assert result.outcome == "error"
    assert "`execute()` was removed" in result.message
    assert result.line == 1


def test_syntax_error_is_reported_without_a_traceback(synthetic: Exercise, tmp_path: Path) -> None:
    _write(synthetic, "answer = (42\n")
    result = run_exercise(synthetic, root=tmp_path)
    assert result.outcome == "error"
    assert "syntax error" in result.message


def test_infinite_loop_is_stopped(synthetic: Exercise, tmp_path: Path) -> None:
    _write(synthetic, "while True:\n    pass\n")
    result = run_exercise(synthetic, root=tmp_path, timeout=5)
    assert result.outcome == "timeout"
    assert "5 seconds" in result.message


def test_sys_exit_is_caught_as_an_error(synthetic: Exercise, tmp_path: Path) -> None:
    """SystemExit is a BaseException, so the worker still reports it properly."""
    _write(synthetic, "import sys\n\nsys.exit(3)\n")
    result = run_exercise(synthetic, root=tmp_path)
    assert result.outcome == "error"
    assert result.error_type == "SystemExit"


def test_hard_exit_is_reported_as_a_crash(synthetic: Exercise, tmp_path: Path) -> None:
    """os._exit skips every handler, so the worker writes no result file."""
    _write(synthetic, "import os\n\nos._exit(1)\n")
    result = run_exercise(synthetic, root=tmp_path)
    assert result.outcome == "crash"


def test_learner_stdout_is_captured(synthetic: Exercise, tmp_path: Path) -> None:
    _write(synthetic, "print('hello from the exercise')\nanswer = 42\n")
    result = run_exercise(synthetic, root=tmp_path)
    assert result.passed
    assert "hello from the exercise" in result.stdout


def test_stdout_cannot_corrupt_the_verdict(synthetic: Exercise, tmp_path: Path) -> None:
    """The result travels via a file, so printed JSON cannot be mistaken for it."""
    _write(synthetic, 'print(\'{"outcome": "pass"}\')\nanswer = 7\n')
    result = run_exercise(synthetic, root=tmp_path)
    assert result.outcome == "fail"


def test_warnings_are_surfaced(synthetic: Exercise, tmp_path: Path) -> None:
    _write(
        synthetic,
        "import warnings\n\nwarnings.warn('watch out')\nanswer = 42\n",
    )
    result = run_exercise(synthetic, root=tmp_path)
    assert result.passed
    assert any("watch out" in w for w in result.warnings)


def test_missing_file(synthetic: Exercise, tmp_path: Path) -> None:
    synthetic.exercise_file.unlink()
    result = run_exercise(synthetic, root=tmp_path)
    assert result.outcome == "internal_error"


def test_broken_check_file_is_not_blamed_on_the_learner(
    synthetic: Exercise, tmp_path: Path
) -> None:
    synthetic.check_file.write_text("this is not python(\n", encoding="utf-8")
    _write(synthetic, "answer = 42\n")
    result = run_exercise(synthetic, root=tmp_path)
    assert result.outcome == "internal_error"
    assert "check.py" in result.message


class TestHardening:
    """Regressions for defects found by an adversarial review of the runner."""

    def test_stdin_is_closed_so_exercises_cannot_eat_your_typing(
        self, synthetic: Exercise, tmp_path: Path
    ) -> None:
        _write(synthetic, "answer = input('give me something: ')\n")
        result = run_exercise(synthetic, root=tmp_path, timeout=20)
        assert result.outcome == "error"
        assert result.error_type == "EOFError"

    def test_runaway_output_is_capped(self, synthetic: Exercise, tmp_path: Path) -> None:
        """A print loop must not grow the memory of the parent without bound."""
        _write(
            synthetic,
            "import sys\nfor _ in range(20000):\n    sys.stdout.write('A' * 4096 + '\\n')\n"
            "answer = 42\n",
        )
        result = run_exercise(synthetic, root=tmp_path, timeout=60)
        assert result.passed
        assert len(result.stdout.encode()) < 4 * MAX_CAPTURED_BYTES
        assert "discarded" in result.stdout

    def test_output_that_stops_exactly_at_the_limit_is_kept_whole(
        self, synthetic: Exercise, tmp_path: Path
    ) -> None:
        """The child writes exactly the cap, so an off-by-one either way shows."""
        _write(
            synthetic,
            "import sys\n"
            f"sys.stdout.write('A' * {MAX_CAPTURED_BYTES})\n"
            "sys.stdout.flush()\n"
            "answer = 42\n",
        )
        result = run_exercise(synthetic, root=tmp_path, timeout=60)

        assert result.passed
        assert result.stdout == "A" * MAX_CAPTURED_BYTES
        assert "discarded" not in result.stdout

    def test_a_verdict_written_before_the_timeout_is_honoured(
        self, synthetic: Exercise, tmp_path: Path
    ) -> None:
        """A leftover grandchild must not turn a finished run into a timeout."""
        _write(
            synthetic,
            "import subprocess, sys\n"
            "subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(30)'])\n"
            "answer = 42\n",
        )
        result = run_exercise(synthetic, root=tmp_path, timeout=15)
        assert result.passed, f"{result.outcome}: {result.message}"

    def test_a_stray_module_in_the_root_does_not_break_the_run(
        self, synthetic: Exercise, tmp_path: Path
    ) -> None:
        """A scratch qiskit.py in the course must not shadow the real package."""
        (tmp_path / "qiskit.py").write_text("BROKEN = True\n", encoding="utf-8")
        _write(synthetic, "answer = 42\n")
        result = run_exercise(synthetic, root=tmp_path)
        assert result.passed, f"{result.outcome}: {result.message}"

    def test_binary_on_stdout_does_not_crash_the_runner(
        self, synthetic: Exercise, tmp_path: Path
    ) -> None:
        _write(
            synthetic,
            "import sys\nsys.stdout.buffer.write(b'\\xff\\xfe\\x00 hi\\n')\nanswer = 42\n",
        )
        result = run_exercise(synthetic, root=tmp_path)
        assert result.passed

    def test_a_generator_check_is_an_authoring_error_not_a_pass(
        self, synthetic: Exercise, tmp_path: Path
    ) -> None:
        """The worst possible failure: silently marking every answer correct."""
        synthetic.check_file.write_text(
            "from quantum_exercises.checks import CheckFailed\n\n\n"
            "def check(mod):\n    yield None\n    raise CheckFailed('wrong')\n",
            encoding="utf-8",
        )
        _write(synthetic, "answer = 999\n")
        result = run_exercise(synthetic, root=tmp_path)
        assert result.outcome == "internal_error"
        assert "generator" in result.message

    def test_an_unserializable_artifact_is_not_blamed_on_the_learner(
        self, synthetic: Exercise, tmp_path: Path
    ) -> None:
        synthetic.check_file.write_text(
            "from quantum_exercises.checks import Artifact\n\n\n"
            "def check(mod):\n"
            "    return Artifact(kind='text', caption='c', payload=complex(1, 2))\n",
            encoding="utf-8",
        )
        _write(synthetic, "answer = 42\n")
        result = run_exercise(synthetic, root=tmp_path)
        assert result.outcome == "internal_error"
        assert "serialized" in result.message

    def test_a_non_artifact_return_is_an_authoring_error(
        self, synthetic: Exercise, tmp_path: Path
    ) -> None:
        synthetic.check_file.write_text(
            "def check(mod):\n    return 'just a string'\n", encoding="utf-8"
        )
        _write(synthetic, "answer = 42\n")
        result = run_exercise(synthetic, root=tmp_path)
        assert result.outcome == "internal_error"


def _alive(pid: int) -> bool:
    """Whether a pid still names a live process. Signal 0 only checks."""
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:  # pragma: no cover - owned by another user, so it exists
        return True
    return True


def _wait_until_gone(pid: int, seconds: float = 10.0) -> bool:
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        if not _alive(pid):
            return True
        time.sleep(0.05)
    return not _alive(pid)


# Windows has no process groups, so these tests skip its taskkill branch.
posix_only = pytest.mark.skipif(os.name == "nt", reason="process groups are POSIX")


class TestNothingIsLeftRunning:
    """The time limit lives in the parent, so anything it fails to kill runs forever.

    The verdict is the same either way; only a leftover process shows the bug.
    """

    @posix_only
    def test_a_timeout_takes_the_whole_process_group(
        self, synthetic: Exercise, tmp_path: Path
    ) -> None:
        marker = tmp_path / "grandchild.pid"
        _write(
            synthetic,
            "import subprocess, sys, time\n"
            "child = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(120)'])\n"
            f"open({str(marker)!r}, 'w').write(str(child.pid))\n"
            "while True:\n"
            "    time.sleep(0.1)\n",
        )

        result = run_exercise(synthetic, root=tmp_path, timeout=10)

        assert result.outcome == "timeout"
        pid = int(marker.read_text(encoding="utf-8"))
        assert _wait_until_gone(pid), f"grandchild {pid} outlived the timeout"

    @posix_only
    def test_an_interrupted_run_does_not_orphan_the_worker(
        self, synthetic: Exercise, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Ctrl-C reaches only this process, so the parent must kill the worker on its way out."""
        _write(synthetic, "import time\ntime.sleep(120)\n")

        started: list[int] = []
        real_popen = runner.subprocess.Popen

        def spy(*args, **kwargs):
            process = real_popen(*args, **kwargs)
            started.append(process.pid)
            return process

        real_wait = real_popen.wait
        waits = {"count": 0}

        def wait(self, timeout=None):
            # Only the first wait, which enforces the time limit; cleanup must still work.
            waits["count"] += 1
            if waits["count"] == 1:
                raise KeyboardInterrupt
            return real_wait(self, timeout=timeout)

        # real_popen predates the spy, so this patches the real class.
        monkeypatch.setattr(real_popen, "wait", wait)
        monkeypatch.setattr(runner.subprocess, "Popen", spy)

        with pytest.raises(KeyboardInterrupt):
            run_exercise(synthetic, root=tmp_path, timeout=120)

        assert started, "the worker never started"
        assert _wait_until_gone(started[0]), "the worker outlived the interrupt"


@posix_only
def test_kill_tree_still_kills_when_there_is_no_process_group(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    import subprocess
    import sys

    process = subprocess.Popen(  # noqa: S603 - fixed argv, no shell
        [sys.executable, "-c", "import time; time.sleep(60)"]
    )
    monkeypatch.setattr(runner, "_process_group", lambda proc: None)

    runner._kill_tree(process, None)

    assert process.poll() is not None, "the worker survived a kill with no group to signal"


class TestHardwareIsFencedOff:
    """A QPU job costs real quota, so the parent fences it off in the environment of the child."""

    @staticmethod
    def _hardware(exercise: Exercise) -> Exercise:
        return dataclasses.replace(exercise, hardware=True)

    def test_a_run_nobody_confirmed_is_forced_offline(
        self, synthetic: Exercise, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        monkeypatch.delenv(OFFLINE_ENV, raising=False)
        env = runner._child_env(self._hardware(synthetic), allow_hardware=False)
        assert env[OFFLINE_ENV] == "1"

    def test_a_confirmed_run_may_reach_a_qpu(
        self, synthetic: Exercise, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        monkeypatch.delenv(OFFLINE_ENV, raising=False)
        env = runner._child_env(self._hardware(synthetic), allow_hardware=True)
        assert OFFLINE_ENV not in env

    def test_a_reader_who_set_it_keeps_it(
        self, synthetic: Exercise, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Consent lifts the fence of qx, never one the reader set up."""
        monkeypatch.setenv(OFFLINE_ENV, "1")
        env = runner._child_env(self._hardware(synthetic), allow_hardware=True)
        assert env[OFFLINE_ENV] == "1"

    def test_a_run_kept_local_carries_its_reason(
        self, synthetic: Exercise, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        monkeypatch.delenv(OFFLINE_ENV, raising=False)
        env = runner._child_env(
            self._hardware(synthetic), allow_hardware=False, local_reason="no account"
        )
        assert env[LOCAL_REASON_ENV] == "no account"

    def test_a_reason_from_outside_never_reaches_the_child(
        self, synthetic: Exercise, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        monkeypatch.setenv(LOCAL_REASON_ENV, "left over from somewhere")
        env = runner._child_env(self._hardware(synthetic), allow_hardware=True)
        assert LOCAL_REASON_ENV not in env

    def test_a_simulator_exercise_is_left_exactly_as_it_was(
        self, synthetic: Exercise, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        monkeypatch.delenv(OFFLINE_ENV, raising=False)
        assert OFFLINE_ENV not in runner._child_env(synthetic, allow_hardware=False)

    def test_the_default_is_the_safe_answer(self) -> None:
        """A caller that never thought about hardware cannot spend quota."""
        import inspect

        assert inspect.signature(run_exercise).parameters["allow_hardware"].default is False


class TestRanOn:
    def test_reads_the_backend_an_exercise_reported(self) -> None:
        assert ran_on([{"meta": {"ran_on": "hardware"}}]) == "hardware"

    def test_tolerates_meta_being_none(self) -> None:
        """A hand-written artifact dict can carry meta=None."""
        assert ran_on([{"meta": None}, {"meta": {"ran_on": "simulator"}}]) == "simulator"

    def test_tolerates_junk_entries(self) -> None:
        assert ran_on(["not a dict", {}, {"meta": {}}]) is None


def test_read_payload_rejects_malformed_json(tmp_path: Path) -> None:
    path = tmp_path / "result.json"
    path.write_text("{broken", encoding="utf-8")
    assert runner._read_payload(path) is None
    path.write_text('["a list, not a dict"]', encoding="utf-8")
    assert runner._read_payload(path) is None
    path.write_bytes(b'{"outcome": "\x80"}')
    assert runner._read_payload(path) is None


class TestVerdictFileSize:
    def test_a_verdict_past_the_limit_is_not_read(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        monkeypatch.setattr(runner, "MAX_VERDICT_BYTES", 16)
        path = tmp_path / "result.json"
        path.write_text('{"outcome": "pass", "message": ""}', encoding="utf-8")

        payload = runner._read_payload(path)

        assert payload is not None
        assert payload["outcome"] == "internal_error"
        assert "too large to read" in payload["message"]

    def test_the_largest_verdict_the_worker_writes_fits(self, tmp_path: Path) -> None:
        """Every bound in the worker at once, in characters that each take 12 bytes of JSON."""
        from types import SimpleNamespace

        from quantum_exercises import worker

        wide = "\U0001f600" * (worker.MAX_FIELD_CHARS + 10)
        fields = ("message", "detail", "hint", "error_type", "stage", "traceback")
        caught = [SimpleNamespace(message=f"{index}{wide}") for index in range(100)]
        out = tmp_path / "result.json"
        worker._write(
            out,
            {
                "outcome": "error",
                **dict.fromkeys(fields, wide),
                "warnings": worker._format_warnings(caught),
                "artifacts": [
                    {"kind": "text", "caption": "c", "payload": "x" * worker.MAX_FIELD_CHARS}
                ]
                * 7,
                "line": 1,
            },
        )

        size = out.stat().st_size
        assert size < 3 * 1024 * 1024 < runner.MAX_VERDICT_BYTES
        assert runner._read_payload(out)["outcome"] == "error"

    def test_a_verdict_written_over_after_the_worker_is_reported(
        self, synthetic: Exercise, tmp_path: Path
    ) -> None:
        """Exercise code runs in the worker and can write to the file once the worker is done."""
        _write(
            synthetic,
            "import atexit, sys\n"
            "answer = 42\n"
            "atexit.register(lambda: open(sys.argv[2], 'w').write('x' * (5 * 1024 * 1024)))\n",
        )

        result = run_exercise(synthetic, root=tmp_path)

        assert result.outcome == "internal_error"
        assert "too large to read" in result.message


def test_bounded_reader_survives_a_closed_stream() -> None:
    stream = io.BytesIO(b"hello")
    stream.close()
    reader = runner._BoundedReader(stream)
    reader.start()
    reader.join(timeout=5)
    assert reader.text() == ""


def test_ran_on_ignores_junk_artifacts() -> None:
    artifacts = [{"meta": None}, "not a dict", {"meta": {"ran_on": "hardware"}}]
    assert runner.ran_on(artifacts) == "hardware"
    assert runner.ran_on([{"meta": {}}]) is None
