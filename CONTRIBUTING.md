<img src="readme-assets/banner-contributing.svg" alt="Contributing: format, lint, secrets and test, each one drawn as it passes." width="100%">

# Contributing

## Setup

You need git and uv, the Python package and project manager. These commands
clone the repository, install everything and set up the commit hooks:

```bash
git clone https://github.com/TuguiDragos/quantum-exercises
cd quantum-exercises
uv sync --all-extras --dev
uv run pre-commit install
```

`uv sync` creates a virtual environment in `.venv`: a private folder of packages
for this project. It installs every package at the exact version that `uv.lock`
pins. `pre-commit install` sets up hooks, small checks that run each time you
commit.

Before you change anything, run `uv run pytest`. Every test should pass.

The project needs Python 3.11 or newer. Python 3.10 reached its end of life in
October 2026, and current releases of qiskit-aer and qiskit-ibm-runtime no
longer support it.

Continuous integration, or CI, is the set of checks that GitHub Actions runs on
pull requests, on the `main` branch and on a schedule. CI runs the suite on
3.11, 3.12, 3.13, 3.14 and 3.15; `uv` installs 3.13 by default. The
`.python-version` file names that version, and uv downloads it if your computer
does not have it.

## The dependencies

The course has eight runtime dependencies, the packages it needs to run.
`pyproject.toml` gives each one a range of allowed versions. The committed
`uv.lock` is a lockfile: it records the exact versions to install. So `uv sync`
installs the same versions for everyone on the same Python version.

The third column of each table shows the version that `uv.lock` pins for
Python 3.13, the default Python here. Other Python versions can get older
releases, because new releases of a package can drop support for old Python
versions. Among the versions CI tests, only Python 3.11 differs. There, uv picks
numpy 2.4.6 and scipy 1.17.1, because their newer releases need Python 3.12 or
newer.

Tests in `tests/test_packaging.py` check both tables against `pyproject.toml`.
On Python 3.13, they also compare each version with the installed one. On other
Python versions, they skip that comparison.

| Dependency | Range | On Python 3.13 | Why it is here |
|---|---|---|---|
| [qiskit](https://pypi.org/project/qiskit/) `[visualization]` | `>=2.5,<3` | 2.6.3 | The Qiskit SDK itself. The extra adds matplotlib, pydot, Pillow, pylatexenc, seaborn and sympy. Plain `qiskit` installs none of them, and `draw("mpl")` needs matplotlib and pylatexenc. |
| [qiskit-ibm-runtime](https://pypi.org/project/qiskit-ibm-runtime/) | `>=0.50,<1` | 0.53.0 | Talks to IBM hardware. It also supplies the fake backends, saved snapshots of real IBM devices, that the offline noise model is copied from. |
| [qiskit-aer](https://pypi.org/project/qiskit-aer/) | `>=0.17,<1` | 0.18.4 | Local simulation, including noise models built from those snapshots of real devices. |
| [typer](https://pypi.org/project/typer/) | `>=0.27,<1` | 0.29.5 | The `qx` command and its subcommands. |
| [rich](https://pypi.org/project/rich/) | `>=15,<16` | 15.0.0 | Histograms, matrices and panels in the terminal. |
| [watchfiles](https://pypi.org/project/watchfiles/) | `>=1.2,<2` | 1.3.0 | `qx watch`, which checks an exercise again each time you save it. |
| [numpy](https://pypi.org/project/numpy/) | `>=2.0,<3` | 2.5.5 | The verification code imports it directly, so the project declares it instead of relying on Qiskit to bring it in. |
| [scipy](https://pypi.org/project/scipy/) | `>=1.14` | 1.18.1 | Chi-square critical values for the distribution checks. |

The development tools come next. `uv sync` installs them too, but you do not
need them to take the course.

| Dependency | Range | On Python 3.13 | Why it is here |
|---|---|---|---|
| [pytest](https://pypi.org/project/pytest/) | `>=9,<10` | 9.2.0 | The test suite. |
| [ruff](https://pypi.org/project/ruff/) | `>=0.17,<0.18` | 0.17.8 | Linting, which checks the code for common mistakes, and formatting. Both cover the notebooks too. |
| [pre-commit](https://pypi.org/project/pre-commit/) | `>=4,<5` | 4.7.0 | Runs the lint, format, notebook and secret-scan hooks before each commit. |
| [nbstripout](https://pypi.org/project/nbstripout/) | `>=0.9,<1` | 0.9.2 | Strips notebook outputs, which can carry IBM job ids. |
| [ipykernel](https://pypi.org/project/ipykernel/) | `>=7,<8` | 7.4.0 | The kernel the notebooks run on. |

With everything these packages pull in, `uv.lock` records 112 package entries.
That is more than any single environment holds. The lockfile keeps one entry for
each version it resolves to. The packages numpy, scipy and contourpy each
resolve to two versions: one for Python 3.11, and one for Python 3.12 and newer.
So the lockfile names 109 distinct packages.

A Linux environment on Python 3.13 ends up with 106 installed, this project
included. A Mac has exactly one more, because `ipykernel` pulls in `appnope` on
macOS and nowhere else. That is why the last figure names a platform and the
first two do not. A test checks all three numbers. It checks the installed count
only on Linux with Python 3.13, a setup that CI runs.

Two more tools stay outside the environment. The pre-commit tool downloads them
for its hooks:

- [gitleaks](https://github.com/gitleaks/gitleaks) 8.30.1 looks for secrets,
  such as API keys, in the changes you commit. The `secrets` job in CI
  downloads the same release.
- [pre-commit-hooks](https://github.com/pre-commit/pre-commit-hooks) 6.0.0
  supplies general file checks, such as trailing whitespace and leftover merge
  conflict markers.

## How the course reaches a reader

People get the course in two ways, and the build has to serve both:

- A contributor clones the repository, and the exercises are already in it.
- A reader installs the `quantum-exercises` package. The exercises travel
  inside the wheel, at `quantum_exercises/_course/`. A wheel is the built
  package file that pip and uv install. `qx init` copies the course from there
  to a folder the reader can edit.

The depth of that folder is deliberate. `find_project_root` looks for an
`exercises/` folder that holds a numbered exercise. It searches upward from the
working directory first. Then it searches upward from the folder of the
installed package. That second search is how an editable install finds its clone
from any directory. An editable install runs the code in your clone, so your
edits apply without a reinstall.

In an installed wheel, the second search starts at
`site-packages/quantum_exercises/`. The bundled course sits one level deeper,
inside `_course/`, so that search never finds it. The installed copy can
therefore never become the course you edit. If the course moved one level up,
to `quantum_exercises/exercises/`, the search would find it. `qx run` would then
check answers inside `site-packages`, and `qx reset` would try to write there.

`qx init` never overwrites a file. That makes it the upgrade path as well as the
first step. When a release adds an exercise, `qx init` adds it to an existing
course and leaves every answer alone.

One case remains: a release that corrects an exercise. Those files already
exist, so `qx init` skips them, and the fix never reaches anyone who copied the
course earlier. `qx init --refresh` covers that case:

- It compares every file of the course with the one shipped in the package.
  When they differ, it replaces the file and keeps the old one beside it, with a
  `.bak` suffix. A second backup of the same file gets `.bak.2`, and so on.
- It never replaces or recreates `exercise.py` in an exercise you already have,
  so it cannot lose an answer. It does refresh `template.py`, which keeps
  `qx reset` correct afterwards.
- It refreshes the course `README.md` at the top only when `qx init` wrote it.
  It recognizes that file by its title line, `# Your quantum-exercises course`.
  Without this rule, `qx init .` in a clone would overwrite the README of this
  repository. A README that a reader wrote also stays as it is.
- It refuses to follow a symlink, a link to another path, that stands where a
  course file belongs. So no write can land outside the course.

The packaging settings live in `[tool.hatch.build.targets.wheel]` in
`pyproject.toml`:

- `only-include` picks the package, `exercises` and `notebooks`. A `sources`
  table moves the two course folders into the package, under
  `quantum_exercises/_course/`.
- `exclude` keeps out the `__pycache__` folders that an in-process import of a
  `check.py` leaves behind, and the `.ipynb_checkpoints` folders that Jupyter
  leaves beside a notebook. The patterns in `.gitignore` apply too. Neither
  applies to files added with `force-include`, which is why the course is
  picked this way.
- `dev-mode-dirs` makes an editable install put `src` on the Python path.
  Without it, hatchling refuses an editable install, because `sources` moves
  the course to a new folder.

`readme-assets` stays out of the wheel. It holds about seven megabytes of images
that no reader of the installed package opens. The setting
`[tool.hatch.build.targets.sdist]` also leaves it out of the source archive,
called the sdist.

## Adding an exercise

Create one directory under `exercises/`. The code keeps no central list of
exercises: the number at the start of the directory name sets the order. The
numbers must run from 1 with no gaps, so a new exercise takes the next number.

One file outside the directory changes too. Add a row for the exercise to the
table in `README.md`, with the title from `meta.toml`. A test compares that
table with the exercises. If the exercise starts a new act, the README also
needs a heading for that act.

```
exercises/21_your_topic/
├── meta.toml       # title, act, summary; optional hardware and timeout
├── README.md       # the teaching text
├── exercise.py     # what the learner edits
├── template.py     # pristine copy of exercise.py, used by `qx reset`
├── solution.py     # reference answer
├── check.py        # verification, exposing check(mod)
└── hints.md        # exactly three `## Hint N` sections
```

`template.py` starts as a byte-identical copy of `exercise.py`:

```bash
cp exercises/21_your_topic/exercise.py exercises/21_your_topic/template.py
```

A test compares the two files as committed, so commit them identical.

The test suite checks everything else. Besides the list under "What CI checks"
below, it expects these:

- The first line of `README.md` starts with `# NN - `, where `NN` is the
  two-digit number.
- The title is at most 36 characters long, and the directory name at most 20.
  Longer ones break the columns of `qx list`.
- Only an exercise in Act III may set `hardware = true`.

### Writing `check.py`

`check(mod)` receives `mod`, the file the learner wrote, imported as a module.
Raise `CheckFailed` to reject an answer. To show results when the answer passes,
return an `Artifact` or a list of them. An artifact is something `qx` displays
after a pass, such as a state, a matrix or a histogram of counts.

```python
from quantum_exercises.checks import assert_state_equiv, require_circuit, statevector_artifact


def check(mod):
    qc = require_circuit(mod, "qc")
    state = assert_state_equiv(qc, TARGET, message="Your circuit does not prepare ...")
    return statevector_artifact(state, caption="Your state")
```

The test suite will not let you break two rules. `tests/test_exercises.py`
checks both by walking the syntax tree of every `check.py`. The syntax tree is
the structure Python builds when it reads source code.

1. Compare objects, never source text. Use `assert_state_equiv` and
   `assert_operator_equiv`. Both compare through the `.equiv` method of Qiskit,
   which ignores global phase. A global phase multiplies the whole state by one
   complex number of size 1, and no measurement can detect it. An answer that
   is right in an unexpected way must still pass. The test flags `open`,
   `read_text`, `inspect.getsource` and the other calls that read a file.
2. Never assert exact counts. Measurement outcomes are random, so an exact
   comparison fails by chance. The test flags any `==` or `!=` that has a
   dictionary literal or a `get_counts()` call on either side. Use one of these
   helpers instead:
   - `assert_counts_support` checks which outcomes appear, whatever their
     frequency. Use it only on a noise-free simulator.
   - `assert_counts_close` checks the share of each outcome. It allows a gap of
     up to four standard errors, often called 4 sigma.
   - `assert_counts_distribution` runs a chi-square test over the whole
     distribution. That test measures how far all the counts together sit from
     the expected ones.

There is exactly one exception to the first rule, and the test names it:
`01_environment` reads the file the learner wrote. That exercise asks you to
read the version from the package instead of typing the number in. Both routes
give the same string, so no object can tell them apart. If you think you need a
second exception, you most likely want a different exercise.

`qx run` checks each answer in a separate process. The result, artifacts
included, travels back to `qx` as JSON. So every artifact payload must be
JSON-serializable: plain numbers, strings, lists and dicts. The helpers in
`checks.py` already convert states, matrices and counts.

### Wrong answers, in `tests/test_diagnostics.py`

A check must pass the solution and fail the template. That says nothing about
the branches in between, and those branches are the reason to write a
`check.py`. So give every misconception your check names a case in
`tests/test_diagnostics.py`. A new exercise with no cases there fails the suite.

Each case is one call to `case()`. It takes the `solution.py` of the exercise
and appends an override. The answer is then correct except for the one thing
under test. The case also keeps working when someone rewrites the solution:

```python
case(
    "11_bell_entanglement",
    "label-read-big-endian",
    'label_q0_only = "10"',
    "qubit 0 is the RIGHTMOST character",
)
```

The fourth argument is a fragment of the expected message. The test looks for it
in the message and its detail together. Match the sentence that names the
mistake, and avoid a number that may drift.

A fifth argument of `True` makes the override the whole file instead of an
addition. The same file also holds `accepted()` cases. Each one is a correct
answer written differently from the reference solution, and it must pass.

These tests call `check()` in the same process, without the runner, so each case
takes well under a second. The subprocess path has its own tests in
`tests/test_runner.py`.

### Error messages

Say what is wrong in the language of the problem, then say how to fix it.
Compare the raw error

> `AttributeError: 'PrimitiveResult' object has no attribute 'get_counts'`

with the message `qx` shows instead:

> A V2 primitive result has no `get_counts()` of its own. It holds one result
> per circuit, indexed like a list.

Put new translations in `errors.py`. Trigger the real exception first, then copy
its exact message. Never write a pattern from memory. The tests in
`tests/test_errors.py` raise the real errors, so a guessed pattern fails at
once. A few errors cannot happen in a complete install, such as a missing
package. `tests/test_translations.py` builds those by hand.

## The notebooks

The test suite runs every code cell of every notebook in `notebooks/`, in order,
so CI runs them too. Treat the notebooks as code: if you change an API they use,
the suite tells you. The test lists the folder to find the notebooks, so it
covers a new notebook as soon as you add it. `tests/test_notebook.py` also names
the notebooks that must exist, so a rename cannot quietly drop one from the
suite.

When you commit, the nbstripout hook removes notebook outputs. This matters
because notebook output can carry IBM job ids and account details. A test also
fails if a notebook still holds outputs.

The labs are not graded, and they must run offline. Some code needs a real QPU,
a quantum processor at IBM. Show such code in a fenced code block inside a
markdown cell. Never put it in a cell that runs.

## Releasing

The version number appears in four files, and tests check that they agree:

- `pyproject.toml`
- `src/quantum_exercises/__init__.py`
- `CITATION.cff`
- `uv.lock`, which records this project as a package like any other

The fourth is the easy one to forget. If you edit the first three and stop, the
lockfile falls behind. Every CI job that runs `uv sync --locked` then fails at
that step, and nothing in the diff points at the reason. So after you change the
version, run:

```bash
uv lock
```

It updates the entry for this project and keeps every other package at its
locked version.

Write what changed in the notes of the GitHub release for the tag. There the
notes sit next to the download, and they cannot describe a version that was
never published.

Publishing the GitHub release is what uploads the package to PyPI. `publish.yml`
starts when you publish a release, and it runs two jobs:

1. `gate` checks that the release tag is the bare version number, such as
   `1.0.1`, with no `v` in front. Then it runs the lint and the test suite.
2. After `gate` passes, `publish` builds both distributions, the wheel and the
   sdist. It refuses to upload a wheel that carries fewer than twenty exercises
   or no notebooks. Then it uploads both with trusted publishing.

Trusted publishing means that PyPI trusts this workflow itself. The job gets a
short-lived identity from GitHub, so the repository holds no token that could
leak or need rotating.

The upload uses the PyPA action, `pypa/gh-action-pypi-publish`, instead of
`uv publish`. The reason is narrow. `uv publish` uploads attestations that
already sit beside the files, and it creates none. An attestation, defined in
PEP 740, is a signed proof that ties each file to the workflow that published
it. The releases uploaded with `uv publish`, before the switch, went up without
attestations, although each upload reported success. The PyPA action signs the
distributions with the same short-lived identity, and uploads the attestations
with them.

You tell PyPI once to trust this workflow. On PyPI, go to Your projects, click
Manage next to this project, then click Publishing. Add a GitHub publisher with
these values:

- owner: `TuguiDragos`
- repository: `quantum-exercises`
- workflow: `publish.yml`
- environment: `pypi`

Until then, the job fails at the upload step and nothing is published.

`publish-test.yml` rehearses the same upload on TestPyPI, a separate test
instance of PyPI. You start it by hand from the Actions tab on GitHub. PyPI
never accepts the same file name twice, so you can upload each version only
once. The rehearsal checks the upload before you spend a real version number.
It needs its own trusted publisher on test.pypi.org, with workflow
`publish-test.yml` and environment `testpypi`.

One ordering rule follows from the README. It gives
`uv tool install quantum-exercises` as the way to install the course, and that
command installs the newest version on PyPI. So publish the release, let
`publish.yml` finish, and check that the new version is on PyPI. Only then point
anyone at it.

## What CI checks

For every exercise, the suite checks that:

- `solution.py` passes its own check.
- `template.py` fails, so the exercise teaches something.
- the solution produces at least one artifact.
- `hints.md` holds exactly three hints, and none is empty.
- `meta.toml` is complete: a title, an act, a summary and a positive time limit.
- the check reaches the diagnoses it promises, in `tests/test_diagnostics.py`.

`ci.yml` has six jobs:

- `test` runs the suite once for each Python version in the matrix.
- `lint` runs `ruff check` and `ruff format --check` as two steps, on Python
  3.13.
- `secrets` runs gitleaks over the whole tree. It uses no Python at all.
- `coverage` runs the suite once more under coverage, a tool that records which
  lines and branches the tests run. The job fails if coverage of the package in
  `src/` drops below 100 percent.
- `install` installs the tool from the clone, as the README tells contributors
  to: `uv tool install --editable .`. Then it runs `qx` from outside the
  repository. That checks, end to end, that the editable install finds the
  exercises from any directory.
- `wheel` is the other install. It builds the wheel and installs it into an
  environment of its own, with no repository around it. It takes a learner from
  `qx init` to a passing exercise. Then it runs `qx init` and
  `qx init --refresh` again, to prove that the answer survives both.

The `wheel` job guards against a packaging slip. Without it, a reader could run
`pip install` and get a tool with no course. The course check in `publish.yml`
guards the same gap at upload time.

The steps of the `wheel` job live in `.github/scripts/wheel-smoke.sh`, outside
the workflow file. `verify.yml` runs the same steps on Linux, macOS and Windows,
and two copies would drift apart. The script is written for bash. Windows
runners have bash through Git for Windows, often called Git Bash. The script
looks for the console script, the `qx` launcher, first in `bin` and then in
`Scripts`, the folder Windows uses.

These settings under `[tool.coverage]` in `pyproject.toml` drive the `coverage`
job:

- `source = ["quantum_exercises"]` limits the measurement to this package.
- `patch = ["subprocess"]` also measures the worker. The worker checks each
  answer in a child process, so without this patch it would look untested. This
  setting needs coverage 7.10 or newer.
- `parallel = true` gives each process its own data file. The `combine` step
  gathers those files into one. The subprocess patch turns this setting on by
  itself as well.
- `branch = true` measures branches as well as lines. A condition counts as
  covered only when the tests take both of its outcomes. That catches a guard
  whose false side no test ever reaches.
- `fail_under = 100` is the gate itself.

They all live in the file, so the commands below and the commands CI runs
measure the same thing. Flags would reach the child processes too: since
coverage 7.10.3, the subprocess patch passes the whole configuration down,
wherever it came from. But the gate would then live in the CI job, and a local
run would depend on you remembering the flags.

The coverage tool is not a dependency of the project. The job adds it to its own
commands with `uv run --with coverage`. So `uv.lock` and the package counts
above stay the same. To run the same gate locally:

```bash
uv run --with coverage python -m coverage run -m pytest -q
```

```bash
uv run --with coverage python -m coverage combine && uv run --with coverage python -m coverage report
```

`ci.yml` runs on every pull request, on every push to `main`, and when you start
it by hand. The manual trigger is called `workflow_dispatch`. A push to any
other branch runs nothing until you open a pull request for it.

### Scheduled checks

Everything scheduled in this repository runs on the 1st and the 15th of each
month. So the calendar holds only two dates a month.

`verify.yml` has four jobs:

- `latest` resolves to the newest Qiskit that the version ranges allow, then
  runs the suite again. It gives early warning of a breaking release. That is
  why `pyproject.toml` declares ranges, even though `uv.lock` pins exact
  versions. The job writes the version it tested to the run summary.
- `preview` installs past the `<3` ceiling of those ranges. The release most
  likely to break an exercise is one that `latest` cannot see. Until a Qiskit
  3.x exists, `preview` only notes that there is nothing to test. It never turns
  the `verify` badge in the README red, because the job may fail without
  failing the run.
- `locked` installs the exact versions in `uv.lock`, then runs the suite on
  Linux, macOS and Windows.
- `wheel` runs the same smoke script as the `wheel` job of `ci.yml`, on those
  same three systems. It catches problems the test suite cannot see. A wheel
  might install wrongly, or a console script might land in another folder.

`latest` and `preview` run on both dates. `locked` and `wheel` run on the 1st
only. Their pinned versions change only when a commit changes `uv.lock`, and
`ci.yml` tests every such commit on Linux. GitHub-hosted runners cost nothing in
a public repository like this one. In a private repository, a macOS minute costs
about ten times a Linux minute.

The workflow declares two cron entries instead of one `1,15` entry. A cron entry
is a line that sets a schedule. GitHub passes the cron string that started a run
in `github.event.schedule`. With one entry, both days would pass the same
string. The `if` conditions on `locked` and `wheel` could then not tell the days
apart. A manual run does everything, because that field is empty on
`workflow_dispatch`.

Three tests check that the installed environment matches what the documentation
describes. They cover the Qiskit version badge in the README, the version tables above
and the package counts. They hold for a locked install. In a job that installs
newer versions on purpose, they fail as soon as a newer version exists. So
`latest` and `preview` deselect them through `PYTEST_ADDOPTS`, an environment
variable that adds options to pytest. Without that, the first Qiskit patch
release would turn the badge red because of a stale badge, while every exercise
still works.

### Keeping the schedule alive

In a public repository, GitHub disables scheduled workflows after 60 days with
no repository activity. A commit counts as activity and starts the count again.
A workflow that GitHub has already disabled stays off until someone enables it
again from the Actions tab.

`rotate-notes.yml` keeps the repository active. On the 1st and the 15th, it
rewrites the block between the NOTES markers in the README and commits the
change. Running twice a month means that even two failed runs in a row leave a
gap under sixty days. It is the only workflow here with `contents: write`, and
the only one that changes anything in the repository.

The post titles in that block come from an RSS feed outside this repository. Two
safeguards follow from that:

- The block is exempt from the two tests that scan written files for forbidden
  strings.
- The workflow escapes every square bracket in a title, so a title cannot break
  its markdown link.

A push made with `GITHUB_TOKEN`, the token GitHub creates for each workflow job,
starts no new workflow run. So no check runs when the rotation lands. Without
both safeguards, a post title could sit in the README until an unrelated pull
request failed because of it.

## No real hardware in CI or tests

Nothing automated may submit a job to real hardware. `ci.yml`, `verify.yml` and
`publish.yml` set `QX_OFFLINE=1`. `tests/conftest.py` sets it for the whole test
session. A test that uses up free QPU time is a bug. `rotate-notes.yml` runs no
Python and touches nothing quantum, and `publish-test.yml` runs no tests.

There is one exception, and you must opt in to it. One test carries the
`@pytest.mark.hardware` marker, a label pytest can select on. It sends a Bell
pair, two entangled qubits, to a real QPU. Because `conftest.py` sets
`QX_OFFLINE` for every test, that test removes the variable itself. If no QPU is
within reach, it skips.

The `addopts` setting in `pyproject.toml` carries `-m 'not hardware'`, so an
ordinary run deselects that test. That `-m` is what keeps the promise. The
marker existed for several releases before anything deselected it. Until then,
the first test to carry it would have run everywhere, CI included. To run it on
purpose:

```bash
uv run pytest -m hardware
```

`run_exercise` holds the other half of the promise. For the one exercise with
`hardware = true`, it sets `QX_OFFLINE=1` for the child process, unless the
caller passes `allow_hardware`. Only `qx run` ever passes it, and only after you
agree to send the job. Watch mode and every test that runs an exercise keep the
default, which is `False`. For the other nineteen exercises, `run_exercise`
leaves `QX_OFFLINE` as it is, because they never try to reach real hardware.

## Before opening a pull request

Run both commands and fix anything they report:

```bash
uv run pre-commit run --all-files
uv run pytest
```
