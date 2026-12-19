<img src="readme-assets/banner-security.svg" alt="Security: two places side by side. The repository holds exercises, source and notebooks; the credential file lives on your machine, readable by its owner alone. A broken line marks the boundary between them." width="100%">

# Security

## Reporting a vulnerability

Email contact@tuguidragos.com. Do not open a public issue for anything that
could expose credentials.

Say what you did, what happened, and what you expected. A proof of concept
helps, but you do not need one. You will get an acknowledgement within a few
days.

## What is supported

Only the latest commit on `main` is supported. This project is a course, and it
does not run anywhere as a service, so there are no release branches to
maintain. When something needs fixing, the fix goes on `main`.

- If you cloned the repository, pull to get the fix.
- If you installed from PyPI, upgrade once a release includes the fix. Then run
  `qx init --refresh` in your course to update the lesson files.

## What this project touches

Before you install or clone it, understand two things.

### 1. It can hold a long-lived IBM Quantum API key

It does so only if you ask. Every exercise runs on a local simulator without an
account, and `qx doctor --save-account` is the only command that saves one.

When you do save one:

- qiskit-ibm-runtime, the library that talks to IBM Quantum, stores the key in
  `~/.qiskit/qiskit-ibm.json`, in clear text. The library picks that location.
  It is outside the repository, so you cannot commit the file by accident.
- `qx` creates that file before the key goes into it, or tightens it if it
  already exists. It gives the file mode `0600`, so only you can read or write
  it. It gives the folder mode `0700`, so only you can open it.
- The order matters. Versions of qiskit-ibm-runtime before 0.53.0 create the
  file with your umask, the setting that decides the permissions of new files.
  The usual umask gives a mode that lets every account on the machine read the
  file. Those versions then write the key into it. If `qx` tightened the mode
  only afterwards, the key would sit for a moment in a file that other local
  accounts may read. Opening a file that already exists does not change its
  mode, so creating the file first closes that gap.
- Version 0.53.0, the one in `uv.lock`, creates a new file at `0600` and a new
  folder at `0700` on its own. It leaves a file or folder that already exists
  as it is, and this project still allows older versions. So `qx` still
  prepares the file itself.
- After saving, `qx` sets both modes again. If setting a mode fails, the
  account is still saved, and `qx` warns you to tighten the permissions
  yourself.
- `qx doctor` warns when other local users can read or write the file. This
  catches an account saved before this tool existed, or saved through qiskit
  directly.
- These modes exist on macOS and Linux. Windows ignores them, and `qx doctor`
  skips the check there.
- `qx` reads the key with terminal echo turned off, so the key does not appear
  as you type. If the terminal cannot turn echo off, `qx` stops before it shows
  the prompt. So you never type the key where it would show on screen, and
  nothing is saved.
- No command prints the key or the contents of the file. `qx doctor` shows only
  the name and the channel of each saved account. With `--online`, it also
  shows how many QPUs it can see and names up to four of them. It can also name
  the instance in use and its plan. `qx` never prints the instance CRN on its
  own. An error message from qiskit-ibm-runtime can quote it, for example when
  your key has no access to the saved instance.

If you think a key has leaked, revoke it on the IBM Cloud API keys page at
<https://cloud.ibm.com/iam/apikeys>. That is also where `qx` tells you to
create one. Then save a new key.

### 2. It executes Python from the course you are working in

This part deserves some thought, because it is easy to miss.

`qx run` imports two files: your `exercise.py`, and the `check.py` of the
exercise. With `--solution`, it imports the `solution.py` of the exercise in
place of your file. That file is repository code, like `check.py`.

Both files run as ordinary Python in a child process, a separate Python program
that `qx` starts. The child inherits your environment variables, your files and
your network access. It is not a sandbox, which would wall it off from the rest
of your machine, and it is not meant to be one. You wrote `exercise.py`
yourself, and `check.py` is repository code, reviewed like any other source
file.

**So a `check.py` from a repository you clone can read
`~/.qiskit/qiskit-ibm.json` and send it anywhere.** This has been tested.

Where those files came from depends on how you installed the course.

- `qx init` copies them out of the package you installed from PyPI. Those are
  the files this project published. It publishes through trusted publishing:
  PyPI accepts uploads from the release workflow of this repository, and no
  long-lived token exists anywhere in the chain.
- Trusted publishing proves which workflow uploaded the files. It says nothing
  about what the files contain. So the release workflow also signs the files.
  It uploads PEP 740 attestations with them: signed records that tie each file
  to the workflow that published it. PyPI publishes them as a provenance file
  next to each download, and that file is what you can check. Releases up to
  and including 0.8.3 came out before this step existed, and they carry none.
- A clone gives you whatever that clone contains. A clone of this repository
  holds the code of this project. A clone of a fork holds whatever the owner of
  the fork put in it.

So treat the course you are about to run like any other code:

- Install from PyPI, or clone
  <https://github.com/TuguiDragos/quantum-exercises>. Avoid a fork you have not
  read.
- If you do use a fork, first read its `exercises/*/check.py` files, one per
  exercise.
- `qx init` never overwrites anything, so it cannot quietly replace a
  `check.py` you have already read. It only adds what is missing, and it tells
  you what it added.
- `qx init --refresh` does replace lesson files, since that is its purpose. It
  cannot do so quietly either. It first copies each file it replaces aside,
  with a `.bak` suffix, and it names every replaced file on screen. Read those
  names if you did not fetch the update yourself.
- Neither command follows a symlink, a link that stands in for another file or
  folder. A link where a lesson file, an exercise or a whole folder belongs is
  left alone and named on screen. So nothing either command writes can land
  outside the folder you pointed it at.
- On a shared machine, or if you want the key out of reach altogether, set
  `QX_OFFLINE=1` and never run `qx doctor --save-account`. The whole course
  works that way.

The child process has guards against accidents:

- A time limit, which the parent enforces. The parent also kills the child on
  its way out, whether it finishes, fails or gets Ctrl-C. So an interrupted run
  does not leave a loop spinning. Some signals stop `qx` itself with no chance
  to clean up, such as `kill -9` or a plain `kill`. Python does not handle
  those, so the child keeps running.
- Limits on memory. The parent keeps at most 64 KiB from each of the two output
  streams of the child, standard output and standard error. The child shortens
  long messages in the result file it hands back, and passes on at most 20
  different warnings. The parent reads at most 4 MiB of that file. So a runaway
  `print` loop, a loop that warns on every pass or a huge exception message
  cannot fill the memory of the parent.
- A process group of its own, so that a timeout stops the child together with
  anything the exercise started.
- No standard input, so exercise code cannot swallow what you type.
- No working folder on `sys.path`, the list of places where Python looks for
  modules. The child compares entries by their real path. So a stray
  `qiskit.py` at the top of the course cannot hide the real module, even
  through a symlink.

These guards stop a runaway loop or a misnamed file from breaking your session.
None of them stops code written to do harm.

## What is not a vulnerability

- The worker, the child process described above, is not a sandbox. This is by
  design, and `src/quantum_exercises/worker.py` documents it. If you want
  isolation, run the course in a container or a virtual machine.
- The API key is stored in clear text. That is the storage format of
  qiskit-ibm-runtime, and this project does not choose it. What is in scope is
  the permissions of the file and anything this tool prints, both covered
  above.
- `qx solution` reveals answers. The course is a teaching tool, and nothing in
  it is an exam.

## Keeping secrets out of the repository

An IBM Quantum API key is a string of 44 characters that looks random. GitHub
push protection blocks pushes that contain known kinds of secret. IBM Cloud API
keys, the kind IBM Quantum uses, are not on its list. Gitleaks, the secret
scanner used here, has no rule for IBM keys either. Its generic rule catches
many keys in a `.py` file. It misses some of them, and it misses the escaped
form that a notebook stores on disk, described below.

So the repository adds its own rule in [`.gitleaks.toml`](.gitleaks.toml). The
rule matches a key-shaped string in quotes, assigned to a token-like name such
as `token`, `api_key` or `QISKIT_IBM_TOKEN`. Gitleaks runs with this rule and
its default rules in two places:

- pre-commit, a tool that runs checks before each commit, scans your staged
  changes if you ran `pre-commit install`.
- CI, the automatic checks on GitHub, scans every file in the checkout for
  every pull request and every push to `main`. CI scans too, because installing
  the hooks is optional and easy to skip.

If you commit without the hooks and push to a branch that has no open pull
request, neither check runs.

The rule also accepts a backslash before each quote, which is what makes it
work inside a notebook. A `.ipynb` file stores the source of each cell as a
JSON string. So `token="..."` sits on disk as `token=\"...\"`, and a rule that
expects a bare quote never sees it. This matters because the README points
readers to `notebooks/playground.ipynb` as the place to experiment. That makes
it the most likely place in this repository for someone to paste a key.
`tests/test_packaging.py` tests the rule against both spellings, so an edit
cannot quietly undo it.

When you commit with the hooks installed, `nbstripout` strips notebook outputs,
because a cell that ran on hardware can hold job IDs. The test suite also fails
if a notebook in `notebooks/` has stored outputs.

## Automated runs never reach hardware

`ci.yml`, `verify.yml` and `publish.yml` set `QX_OFFLINE=1`, and so does the
test suite. The one test that needs real hardware runs only if you ask for it
with `-m hardware`. `publish-test.yml` builds and uploads the package without
running the tests, and `rotate-notes.yml` runs no Python at all. Neither of them
loads qiskit. So nothing automated can submit a job or spend free QPU time from
any account.

That is the outer guard. The inner guard does not depend on anyone remembering
to set a variable. For exercise 14, the parent gives the child an offline
environment on every run that did not get your yes. `qx run` is the only
command that can ask. A run with no terminal stays on the local simulator and
says so. So does `qx watch`, which never asks. A scripted `qx run 14` on a
machine with a saved account therefore spends nothing. Before this guard, a
stray editor task could have joined a real queue in exactly this way.

The hard case is an interactive run where no QPU answers the queue check. With
nothing to show, there is no question to ask, and a failed check is no consent.
So the run stays on the local simulator and says so. It also points you to
`qx doctor --online`, which reports whether IBM can be reached at all. This is
called failing closed. An earlier version read a failed check as a yes. The
last line on screen said that no job would be sent, and then a job went out.

`rotate-notes.yml` is the only workflow here that holds `contents: write`. It
rewrites the block between the NOTES markers in `README.md`, using the public
RSS feed of the author. Then it commits and pushes that one file. The
permission is set on its single job, and the workflow itself grants nothing.
Every other job can at most read the repository. The two jobs that publish to
PyPI and TestPyPI hold `id-token: write` instead. It lets them fetch the
short-lived OpenID Connect token that trusted publishing uses. Neither restores
a cache: their workflows set `enable-cache: false`, so nothing that another run
stored can reach a release.
