"""Discover exercises on disk and read their metadata.

Ordering comes from the numeric directory prefix, so adding an exercise means
creating one directory. There is no central index file. The table in the main
README lists the exercises by hand, and a test checks that it still matches.
"""

from __future__ import annotations

import os
import re
import tomllib
from dataclasses import dataclass
from pathlib import Path

from quantum_exercises import invocation

EXERCISES_DIR = "exercises"
NOTEBOOKS_DIR = "notebooks"
SLUG_PATTERN = re.compile(r"^(\d{2})_[a-z0-9_]+$")

# The installed package. In a checkout, an editable install or `uv run`, it sits
# inside the repository.
PACKAGE_DIR = Path(__file__).resolve().parent

# The course shipped in the wheel. Nested below the package so find_project_root,
# which walks up, never mistakes this read-only copy for the learner's.
BUNDLED_COURSE = PACKAGE_DIR / "_course"

EXERCISE_FILE = "exercise.py"
SOLUTION_FILE = "solution.py"
CHECK_FILE = "check.py"
HINTS_FILE = "hints.md"
README_FILE = "README.md"
META_FILE = "meta.toml"
TEMPLATE_FILE = "template.py"


class RegistryError(RuntimeError):
    """The exercises directory is missing or an exercise is malformed."""


# Room for a slow first Qiskit import without letting an infinite loop hang.
DEFAULT_TIMEOUT = 120


@dataclass(frozen=True)
class Exercise:
    slug: str
    number: int
    path: Path
    title: str
    act: str
    summary: str
    hardware: bool
    timeout: int

    @property
    def exercise_file(self) -> Path:
        return self.path / EXERCISE_FILE

    @property
    def solution_file(self) -> Path:
        return self.path / SOLUTION_FILE

    @property
    def check_file(self) -> Path:
        return self.path / CHECK_FILE

    @property
    def hints_file(self) -> Path:
        return self.path / HINTS_FILE

    @property
    def readme_file(self) -> Path:
        return self.path / README_FILE

    @property
    def template_file(self) -> Path:
        """Pristine copy of exercise.py, used by `qx reset`."""
        return self.path / TEMPLATE_FILE


def holds_exercises(directory: Path) -> bool:
    """Whether `exercises/` here holds a numbered exercise, unlike an unrelated `~/exercises`."""
    base = directory / EXERCISES_DIR
    try:
        return base.is_dir() and any(
            entry.is_dir() and SLUG_PATTERN.match(entry.name) for entry in base.iterdir()
        )
    except OSError:  # unreadable directory, treat as not a root
        return False


def find_project_root(start: Path | None = None) -> Path:
    """The nearest ancestor that holds_exercises. QX_ROOT overrides the search."""
    override = os.environ.get("QX_ROOT")
    if override:
        root = Path(override).expanduser().resolve()
        if not (root / EXERCISES_DIR).is_dir():
            raise RegistryError(
                f"QX_ROOT is set to {root}, but it has no {EXERCISES_DIR}/ directory."
            )
        return root

    candidates = [start or Path.cwd()]
    # Fall back to the installed package location, which covers `qx` run from
    # an unrelated directory after `uv tool install --editable .`.
    candidates.append(PACKAGE_DIR)

    for candidate in candidates:
        for directory in [candidate.resolve(), *candidate.resolve().parents]:
            if holds_exercises(directory):
                return directory

    raise RegistryError(
        f"Could not find an {EXERCISES_DIR}/ directory here or above. Run "
        f"`{invocation()} init` to put a course somewhere you can edit, or change "
        "into one you already have. QX_ROOT overrides the search."
    )


def course_template() -> Path:
    """The course `qx init` copies: the bundled one, or the checkout qx runs from.

    Searched for from the package only. The working directory and QX_ROOT point
    at the course being topped up, and a course copied onto itself gains nothing.
    """
    if (BUNDLED_COURSE / EXERCISES_DIR).is_dir():
        return BUNDLED_COURSE
    for directory in [PACKAGE_DIR, *PACKAGE_DIR.parents]:
        if holds_exercises(directory):
            return directory
    raise RegistryError(
        f"This copy of qx carries no course, and no checkout around {PACKAGE_DIR} holds one."
    )


def _read_meta(path: Path) -> dict:
    meta_file = path / META_FILE
    if not meta_file.is_file():
        raise RegistryError(f"{path.name} is missing {META_FILE}.")
    try:
        with meta_file.open("rb") as handle:
            return tomllib.load(handle)
    except tomllib.TOMLDecodeError as exc:
        raise RegistryError(f"{meta_file} is not valid TOML: {exc}") from exc


def load_exercise(path: Path) -> Exercise:
    match = SLUG_PATTERN.match(path.name)
    if not match:
        raise RegistryError(
            f"'{path.name}' is not a valid exercise directory name. "
            "Expected two digits, an underscore, then lowercase words, e.g. 03_first_circuit."
        )
    meta = _read_meta(path)

    # exercise.py is not required: a missing one must not block `qx reset`.
    for required in (SOLUTION_FILE, CHECK_FILE):
        if not (path / required).is_file():
            raise RegistryError(f"{path.name} is missing {required}.")

    missing_keys = {"title", "act", "summary"} - meta.keys()
    if missing_keys:
        raise RegistryError(f"{path.name}/{META_FILE} is missing keys: {sorted(missing_keys)}")

    # bool is a subclass of int, so `timeout = true` must be excluded explicitly.
    timeout = meta.get("timeout", DEFAULT_TIMEOUT)
    if isinstance(timeout, bool) or not isinstance(timeout, int) or timeout <= 0:
        raise RegistryError(
            f"{path.name}/{META_FILE} has timeout = {timeout!r}. "
            "It must be a positive whole number of seconds."
        )

    return Exercise(
        slug=path.name,
        number=int(match.group(1)),
        path=path,
        title=str(meta["title"]),
        act=str(meta["act"]),
        summary=str(meta["summary"]),
        hardware=bool(meta.get("hardware", False)),
        timeout=timeout,
    )


def _is_exercise_dir(entry: Path) -> bool:
    """Numbered or holding a meta.toml: a misnamed exercise still raises, `notes/` is skipped."""
    if not entry.is_dir() or entry.name.startswith("."):
        return False
    return bool(SLUG_PATTERN.match(entry.name)) or (entry / META_FILE).is_file()


def load_exercises(root: Path | None = None) -> list[Exercise]:
    """Return every exercise, ordered by its numeric prefix."""
    root = root or find_project_root()
    base = root / EXERCISES_DIR
    if not base.is_dir():
        raise RegistryError(f"No exercises directory at {base}.")

    exercises = [
        load_exercise(entry) for entry in sorted(base.iterdir()) if _is_exercise_dir(entry)
    ]
    if not exercises:
        raise RegistryError(f"No exercises found in {base}.")

    numbers = [e.number for e in exercises]
    duplicates = {n for n in numbers if numbers.count(n) > 1}
    if duplicates:
        raise RegistryError(f"Duplicate exercise numbers: {sorted(duplicates)}")

    return exercises


HINT_HEADING = re.compile(r"^##\s*Hint\s*\d+\s*$", re.IGNORECASE | re.MULTILINE)


def load_hints(exercise: Exercise) -> list[str]:
    """Split hints.md on `## Hint N` headings. Missing file means no hints."""
    if not exercise.hints_file.is_file():
        return []
    text = exercise.hints_file.read_text(encoding="utf-8")
    parts = HINT_HEADING.split(text)
    return [chunk.strip() for chunk in parts[1:] if chunk.strip()]


def resolve(name: str, exercises: list[Exercise]) -> Exercise:
    """Look up an exercise by number, slug, or unique substring."""
    # isdigit accepts characters like "²" that int() rejects.
    if name.isdecimal():
        wanted = int(name)
        for exercise in exercises:
            if exercise.number == wanted:
                return exercise
        raise RegistryError(f"There is no exercise number {wanted}.")

    for exercise in exercises:
        if exercise.slug == name:
            return exercise

    matches = [e for e in exercises if name.lower() in e.slug.lower()]
    if len(matches) == 1:
        return matches[0]
    if len(matches) > 1:
        raise RegistryError(
            f"'{name}' matches several exercises: {', '.join(m.slug for m in matches)}"
        )
    raise RegistryError(f"No exercise matches '{name}'. Run `{invocation()} list` to see them all.")


__all__ = [
    "BUNDLED_COURSE",
    "EXERCISES_DIR",
    "NOTEBOOKS_DIR",
    "PACKAGE_DIR",
    "Exercise",
    "RegistryError",
    "course_template",
    "find_project_root",
    "holds_exercises",
    "load_exercise",
    "load_exercises",
    "resolve",
]
