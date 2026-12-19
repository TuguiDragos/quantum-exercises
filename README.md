<img src="https://raw.githubusercontent.com/TuguiDragos/quantum-exercises/main/readme-assets/hero.svg" alt="quantum-exercises: from an empty laptop to a quantum circuit on real IBM hardware. A qx session runs doctor, two exercises and list, beside a panel that fills one bar per act while a ring counts toward twenty." width="100%">

<p align="center">
  <a href="https://github.com/TuguiDragos/quantum-exercises/actions/workflows/ci.yml"><img alt="ci" src="https://github.com/TuguiDragos/quantum-exercises/actions/workflows/ci.yml/badge.svg" /></a>
  <a href="https://github.com/TuguiDragos/quantum-exercises/actions/workflows/verify.yml"><img alt="verify" src="https://github.com/TuguiDragos/quantum-exercises/actions/workflows/verify.yml/badge.svg" /></a>
  <a href="https://www.python.org/"><img alt="python 3.11 | 3.12 | 3.13 | 3.14 | 3.15" src="https://img.shields.io/badge/python-3.11%20%7C%203.12%20%7C%203.13%20%7C%203.14%20%7C%203.15-161826?style=flat&labelColor=161826&logo=python&logoColor=9184D9" /></a>
  <a href="https://pypi.org/project/qiskit/"><img alt="qiskit 2.6.3" src="https://img.shields.io/badge/qiskit-2.6.3-161826?style=flat&labelColor=161826&logo=qiskit&logoColor=9184D9" /></a>
  <a href="https://pypi.org/project/quantum-exercises/"><img alt="downloads per month" src="https://img.shields.io/pypi/dm/quantum-exercises?style=flat&labelColor=161826&color=161826&logo=pypi&logoColor=9184D9" /></a>
</p>

---

Twenty hands-on exercises take you from an empty laptop to a quantum circuit that can run on real IBM hardware. A quantum circuit is a program for qubits, the quantum version of bits. The last act ends with the CHSH inequality, a version of the Bell inequality that can be tested in a lab. There, two qubits reach a correlation that no shared coin flip can match.

Each exercise works the same way. You edit one Python file and run one command. If your answer is wrong, the message explains the mistake in the language of the problem, without a Python traceback.

## What it looks like

### When an answer is wrong

![A failing run of exercise 11. The panel reads: Your circuit does not prepare (|00> + |11>) / sqrt(2), and shows your probabilities, {'00': 1.0000}, against the target, {'00': 0.5000, '11': 0.5000}, with a note that global phase is ignored so a phase difference is not the problem.](https://raw.githubusercontent.com/TuguiDragos/quantum-exercises/main/readme-assets/02-qx-run-fail.png)

This is the core idea of the course. Each checker recognizes the common wrong answers to its exercise and explains the concept behind each one. In this example, it compares the probabilities of your state with those of the target state.

If your code raises a Python error, you get the line number in your own file. Common errors also come with a plain explanation. You never see a traceback that points into library code.

### When it passes

![A passing run showing three panels: the statevector with amplitudes and probabilities, a histogram of 2048 shots split between 00 and 11, and a demonstration of little-endian bit order.](https://raw.githubusercontent.com/TuguiDragos/quantum-exercises/main/readme-assets/03-qx-run-pass.png)

A passing exercise also shows something your own code produced: a state, a matrix, a histogram or a table of numbers. Seeing that object is the point.

## Why this course exists

Qiskit is the open-source Python toolkit that you use to program IBM quantum computers. Many quantum computing tutorials online were written for Qiskit 0.x, the versions before 1.0. Much of that code no longer runs:

- `execute()` was removed.
- `Aer`, the simulator, now comes from its own package, `qiskit_aer`.
- `IBMQ` was replaced by a service class in the `qiskit-ibm-runtime` package.
- Results come back in a different shape.

So beginners hit an `ImportError` on line 3 and conclude that they are not smart enough for quantum computing. They were following instructions for software that no longer exists.

The closest project to this one is the Microsoft Quantum Katas. Their original repository was archived in August 2024. The katas now live in the [Microsoft Quantum Development Kit](https://github.com/microsoft/qdk/tree/main/katas). You work through them in its VS Code extension, with help from GitHub Copilot.

The main difference is the language. The katas teach Q#, a quantum programming language from Microsoft. This course teaches Qiskit, the toolkit of those outdated tutorials and of IBM quantum computers.

The course checks itself against new Qiskit releases. On the 1st and the 15th of every month, a scheduled job installs the newest Qiskit 2.x release that the project allows. It runs every reference solution again and reports which Qiskit version it tested. If a new release breaks an exercise, the verify badge at the top of this page turns red.

## What you need

- A computer with macOS, Linux or Windows. The course is tested on all three.
- Basic Python: variables, functions and dictionaries. Exercise 02 covers the dictionary part, because measurement results arrive as a plain `dict`, and that trips up many beginners.
- No quantum background. The only linear algebra you need is multiplying a small matrix by a vector. Where a matrix shows up, the runner prints it for you.
- An internet connection for the install.

An IBM Quantum account is optional. Every exercise runs on a local simulator without one.

Act I takes well under an hour. The whole course takes an afternoon or two, depending on how often you stop to experiment.

## Install

### 1. Install uv

[uv](https://docs.astral.sh/uv/) is a Python package manager. It is the only thing you install by hand. uv downloads a suitable Python by itself, so you do not need Python first.

On macOS and Linux:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

On Windows, in PowerShell:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

If your terminal cannot find `uv` afterwards, open a new terminal. The installer adds uv to your PATH, the list of folders where your terminal looks for commands. Only a terminal opened after the install sees that change.

### 2. Install the course tool

```bash
uv tool install quantum-exercises
```

This puts the `qx` command on your PATH, so you can type it in any folder.

The first install downloads 90 to 140 MB, depending on your system. Most of it is Qiskit and the scientific libraries it uses. On a slow connection this can take a minute or two, so let it finish. After that, uv keeps everything in its cache, and the same install takes about a second.

If your terminal cannot find `qx` afterwards, run this command, then open a new terminal:

```bash
uv tool update-shell
```

`pipx install quantum-exercises` and `pip install quantum-exercises` also work.

### 3. Copy the course

```bash
qx init
```

```bash
cd quantum-exercises
```

The exercises ship inside the package. `qx init` copies them, together with the lab notebooks, into a new folder named `quantum-exercises`. There you can edit them, and editing them is the whole point. To use another folder name, pass it to the command: `qx init my-course`.

### 4. Check your setup

Run this inside your course folder:

```bash
qx doctor
```

It runs nine checks. They cover:

- Python and uv;
- the Qiskit SDK, the Aer simulator and the IBM Runtime client, which talks to IBM hardware;
- a circuit smoke test;
- the Qiskit visualization extra, the optional packages that draw circuits and plots;
- the exercises;
- your IBM Quantum account.

If a check fails, a line under the table tells you how to fix it.

The smoke test builds a one-qubit circuit with a Hadamard gate, which gives equal chances of measuring 0 or 1. It samples that circuit 64 times. So you find out here if your install imports Qiskit but cannot run a circuit.

`qx doctor` never uses the network. It only looks at your machine, including whether an account file exists. That is why the account row says `saved` and makes no claim that the key works. A key that IBM has revoked still sits in that file. Without an account, the row shows `warn`, and a warning does not stop you.

To test your key with IBM, add `--online`. This adds a tenth row:

```bash
qx doctor --online
```

![qx doctor --online listing ten checks, all reading ok: Python, uv, the Qiskit SDK, the Aer simulator, the IBM Runtime client, a circuit smoke test, the visualization extra, twenty exercises, the saved IBM Quantum account, and a live connection reporting three QPUs on the open plan.](https://raw.githubusercontent.com/TuguiDragos/quantum-exercises/main/readme-assets/04-qx-doctor.png)

The tenth row signs in with your saved key and lists the QPUs that your plan can use. A QPU, or quantum processing unit, is a real quantum computer. This check needs an account but costs no QPU time. Run it before you join a queue, to be sure that your key still works. It is the only check that depends on your network.

### Another way: clone the repository

Clone the repository if you want to contribute, or to read the source next to the exercises. You need `git` in addition to uv:

```bash
git clone https://github.com/TuguiDragos/quantum-exercises
```

```bash
cd quantum-exercises
```

```bash
uv tool install --editable .
```

With `--editable`, the `qx` command runs the code in your clone. It picks up your edits, and it finds the exercises of the clone from any folder. You skip `qx init`, because the exercises are already there. Then check your setup with `qx doctor`, as in step 4.

`uv tool install` picks package versions afresh. It does not read `uv.lock`, the file that pins the exact versions this repository is tested with. It also has no option that makes it read that file. To get those exact versions, run `uv sync --locked` instead.

Without the tool install, every command still works as `uv run qx <command>` from inside the clone. When `qx` suggests a command, it prints it in the form that works for you.

## Your first exercise

```bash
qx next
```

This shows the first exercise you have not finished. It gives two paths: the `README.md` with the lesson, and the `exercise.py` you edit. Then:

1. Read the lesson in `README.md`.
2. Fill in the TODOs in `exercise.py`, and save the file.
3. Run `qx run` to check your answer.

Each lesson is meant to be read before you write any code. The TODOs are short on purpose, because the explanation is in the lesson.

If you get stuck, `qx hint` shows one hint at a time. Every exercise has three.

## Everyday use

### The commands

| Command | What it does |
|---|---|
| `qx init [dir]` | copy the exercises to a folder where you can edit them |
| `qx init --refresh` | update the lesson files of a course you already have |
| `qx doctor` | check your setup, step by step |
| `qx list` | show every exercise and your progress |
| `qx next` | show the next exercise to work on |
| `qx run [n]` | check an exercise |
| `qx watch [n]` | check an exercise again every time you save it |
| `qx hint [n]` | show one more hint |
| `qx solution [n]` | show the reference answer, and record the exercise as solved rather than done |
| `qx reset [n]` | put an exercise back in its starting state |
| `qx version` | show the versions of the tool and of the quantum packages |
| `qx --version` | the same versions, as an option |

If you leave out the number, the command picks the first exercise you have not finished. You can also use the folder name of an exercise, called its slug, or any unique part of it. So `qx run 11`, `qx run bell` and `qx run 11_bell_entanglement` all check the same exercise.

You do not need to come back here for that list. `qx` on its own prints it, with a short note on where to start and how to set up an IBM account:

```bash
qx
```

`qx --help` prints the same text:

```bash
qx --help
```

Each command also has its own help. That is where you find the options this table leaves out, such as the two account options of `qx doctor`:

```bash
qx doctor --help
```

### Your progress

```bash
qx list
```

![The qx list command showing the exercises grouped by act, each row carrying its number, slug, title and status, under a progress bar.](https://raw.githubusercontent.com/TuguiDragos/quantum-exercises/main/readme-assets/01-qx-list.png)

`qx list` groups the exercises by act and shows the status of each one, with a progress bar at the end. When exercise 14 passes, its status also shows where it ran: on a QPU or on a simulator.

### Watch mode

Running `qx run` after every edit gets tiring, so there is a watch mode:

```bash
qx watch
```

![Watch mode running in the VS Code terminal, showing a failed check followed by the line: watching exercises/11_bell_entanglement/exercise.py, save to re-run, Ctrl-C to stop.](https://raw.githubusercontent.com/TuguiDragos/quantum-exercises/main/readme-assets/07-qx-watch.png)

It checks the exercise again every time you save it. When the exercise passes, it moves on to the next unfinished one by itself. Press Ctrl-C to stop it.

### Working in VS Code

Open your course folder in VS Code from the terminal:

```bash
code .
```

![VS Code with exercise.py open on the left and the integrated terminal on the right, showing a passing run of exercise 11.](https://raw.githubusercontent.com/TuguiDragos/quantum-exercises/main/readme-assets/05-vscode-split.png)

Keep `exercise.py` on one side and the terminal on the other. A course made by `qx init` needs no editor setup. `qx` is on your PATH, so any terminal in that folder can run it.

On macOS, the `code` command works only after you add it to your PATH once. In VS Code, open the Command Palette, type `shell command`, and run the command that installs `code` in PATH.

A clone of the repository also comes with `.vscode` settings, which `qx init` does not copy. They:

- turn on pytest;
- activate the environment in new terminals;
- set Ruff as the formatter;
- recommend the Python, Jupyter and Ruff extensions.

The settings leave the interpreter path unset on purpose. uv puts the interpreter in `.venv/bin` on macOS and Linux, and in `.venv/Scripts` on Windows. VS Code finds `.venv` by itself. If it picks the wrong interpreter, choose the right one from the status bar.

### Updating the course

When a new release adds an exercise, upgrade the tool and run `qx init` again in the same place. It never overwrites anything. It only copies what is missing, so every answer you wrote stays as it is.

A release can also fix an exercise you already have. Plain `qx init` skips files that already exist, so that fix would never reach you. `qx init --refresh` brings it across. Upgrade the tool first, then run the refresh from inside your course:

```bash
uv tool upgrade quantum-exercises
```

```bash
qx init --refresh
```

With no folder named, it updates the course you are in. From anywhere else, name the folder: `qx init my-course --refresh`.

The refresh updates the files that come with the course, such as lessons, hints, checkers and labs. It never touches an `exercise.py`, so it cannot lose your answers. An exercise that is missing completely arrives whole, with its starting `exercise.py`, as it would with plain `qx init`. Before the refresh replaces a file, it saves your old copy next to it with a `.bak` suffix. It lists every file it adds or updates.

## The twenty exercises

The exercises form four acts. Many of them count shots. A shot is one run of a circuit, ending in one measured result.

**Act I - Reaching a first result**

| # | Exercise | What you come away with |
|---|---|---|
| 01 | Your environment works | Prove that your tools work, and learn to print the Qiskit version, the first thing to check when a tutorial misbehaves |
| 02 | Counts is just a dictionary | Measurement results arrive as a plain `dict`. Write three small functions that read one |
| 03 | Your first circuit | Build a one-qubit circuit with a Hadamard gate, and see the matrix it represents |
| 04 | Measurement, or the result is empty | Leave out the measurement, and Qiskit returns an empty result without raising an error. Meet that trap on purpose |
| 05 | Reading counts out of a V2 result | A V2 result has no `get_counts()` of its own. Learn the three steps that lead to your counts |

**Act II - Understanding what you see**

| # | Exercise | What you come away with |
|---|---|---|
| 06 | The Born rule, on paper first | Predict the probabilities before you run anything. The runner checks them against 4096 sampled shots |
| 07 | States, amplitudes, and global phase | Prepare two target states, and find out why the runner compares states with `equiv` rather than `==` |
| 08 | Gates are matrices | Build a controlled-Z gate from Hadamard gates and one CNOT gate |
| 09 | Interference: amplitudes that cancel | Two Hadamard gates undo each other, which no coin flip can do. The next exercise is built on this cancellation |
| 10 | Deutsch's algorithm in one query | Find out with one query whether a hidden function gives the same output for 0 and for 1. Any classical method needs two queries |
| 11 | Bell state, and which bit is which | Build a Bell state, a pair of entangled qubits, and learn which character of a bitstring belongs to qubit 0 |

**Act III - The real world**

| # | Exercise | What you come away with |
|---|---|---|
| 12 | Why the simulator runs out | Each extra qubit doubles the memory a simulation needs. Find the size where a laptop can no longer check your answer |
| 13 | Code from 2021 that no longer runs | Make real Qiskit code from 2021 run on Qiskit 2.x. This is the skill that lets you repair old tutorials |
| 14 | A Bell state on a real machine | Transpile the circuit, which rewrites it into the gates a given machine supports, and run it on a QPU if you have access to one |
| 15 | Reading a noisy result honestly | Hardware produces outcomes that the theory forbids. Measure how many, instead of assuming that your circuit is broken |
| 16 | Correcting what readout got wrong | Measure how the device misreads results, then correct for it with a 4 by 4 matrix. This is error mitigation, built by hand |

**Act IV - Expectation values, and the Bell inequality**

Until now, running a circuit gave you counts. The Qiskit SDK defines two primitives, its two basic ways to run a circuit. The Sampler returns counts. The Estimator returns a number instead: an expectation value, the average result over many measurements.

Exercises 17 to 19 teach expectation values. Exercise 11 leaves one possibility open: the two qubits of a Bell state might have agreed on their answers in advance. Exercise 20 uses expectation values to show that quantum mechanics predicts a correlation no pre-agreed answers can reach. It computes that prediction exactly from the state instead of sampling it, and its lesson says so.

| # | Exercise | What you come away with |
|---|---|---|
| 17 | The Estimator, and what it returns | Get an expectation value from the Estimator, compute it again from counts, and see the two agree |
| 18 | A device that only measures Z | Hardware measures along one axis only. To measure along any other axis, you rotate the state first |
| 19 | The picture behind the numbers | Three expectation values place the qubit on a sphere, where you can see that global phase makes no difference |
| 20 | CHSH, the inequality that settles it | Correlate measurements along different axes and reach S = 2.83, past the limit of 2 that no pre-agreed answers can exceed |

## How your answers are checked

The checker runs your code and inspects the objects it produces. It never compares your code with the reference solution.

- States are compared with `Statevector.equiv`. It ignores global phase, a factor on the whole state that no experiment can detect.
- Gates are compared with `Operator.equiv`, for the same reason.
- Measured counts are never compared with a prediction for exact equality, because sampling is random. Some checks only ask which outcomes appear. Others test each proportion against the binomial standard error, `SE = sqrt(p(1-p)/N)`. Here `p` is the expected probability and `N` is the number of shots. The tolerance is 4 standard errors. Whole distributions get a chi-square test, a standard statistical test of fit.

So an answer that is right in a way the author did not expect still passes. An answer that only looks right does not.

Exercise 01 is the one check that also reads your file. It confirms that you took the version from Qiskit instead of typing it in.

Your file runs in a separate process with a time limit, which is 120 seconds for most exercises. An endless loop or a crash costs you one run, and your terminal keeps working. If an exercise needs more time, `qx run --timeout` sets a longer limit.

## Running on real IBM hardware

Exercise 14 is the only exercise that can send a job to IBM. It runs on the most realistic backend it can reach. A backend is the machine or simulator that runs your circuit:

1. A real QPU, if you have an account and a QPU is reachable.
2. Otherwise, a local simulator that copies the errors of a real IBM QPU from a snapshot of its error rates. The lesson about noise still works on it.
3. A plain simulator without errors, if that snapshot fails to load.

The result names the backend it used, and `qx list` records it.

Before it sends anything, `qx run 14` asks IBM which QPU is least busy and shows you the answer:

```
  least busy  ibm_marrakesh   1 job ahead of you
  all of them https://quantum.cloud.ibm.com/computers

  Send it now? Answering no changes nothing and costs nothing [y/N]:
```

Asking costs no QPU time, and answering no sends nothing. If you answer yes, `qx` waits up to three hours for the result, because a real queue can take that long. Ctrl-C stops the waiting. The job itself keeps running at IBM, and its result appears on the Workloads page of [IBM Quantum Platform](https://quantum.cloud.ibm.com).

`qx` skips the question when there is nothing to decide:

- when you have no account;
- when IBM cannot be reached;
- when `QX_OFFLINE` is set.

Some runs have no terminal to answer in, such as a script, an editor task or an automated test job. They stay on the local simulator and say so. They never send a job that nobody agreed to. `qx watch` also stays on the simulator, because it runs again on every save and asks nothing. Nothing automated reaches a QPU.

![Exercise 14 run on ibm_marrakesh, a real IBM QPU. The queue question is answered yes, then the histogram shows 1024 shots: 00 at 49.0 percent, 11 at 48.4 percent, and 01 and 10 together at 2.54 percent. The summary reports the circuit as submitted, its ISA form, and that the disagreeing shots are noise rather than a bug.](https://raw.githubusercontent.com/TuguiDragos/quantum-exercises/main/readme-assets/08-real-hardware.png)

The `01` and `10` shots in that picture lead into the next exercise. An ideal Bell state never produces them. A real machine produces some anyway. Exercise 15 shows you how to measure them, instead of assuming that your circuit is broken.

### Set up an account

```bash
qx doctor --save-account
```

It asks for two things. Only the first one is required.

| Field | Where it comes from |
|---|---|
| API key | Create one on the dashboard of [IBM Quantum Platform](https://quantum.cloud.ibm.com), or in [IBM Cloud, Manage &rsaquo; Access (IAM) &rsaquo; API keys](https://cloud.ibm.com/iam/apikeys). Copy it right away: IBM shows it only once. |
| Instance CRN | Optional. Press Enter to skip it, and Qiskit picks an instance for you. Each instance has a plan, such as the free Open Plan or a paid plan, and you can have several instances. Fill in the CRN, short for Cloud Resource Name, only to make one of them the default. The Instances page of IBM Quantum Platform lists your instances with their CRNs. |

The key stays hidden while you type it, so it never appears on screen or in your shell history. If your terminal cannot hide what you type, Python warns you before you type. `qx` then refuses to save the key.

Qiskit stores the key unencrypted in `~/.qiskit/qiskit-ibm.json`. That file is in your home folder, outside the course. So a git commit in your course cannot pick it up by accident. On macOS and Linux, `qx` also makes the file readable only by you.

If a key stops working later, plain `qx doctor` still reports the account as saved, because it only reads the file. This command asks IBM:

```bash
qx doctor --online
```

### Stay on the simulator

To keep exercise 14 away from IBM even when you have an account, set `QX_OFFLINE`:

```bash
QX_OFFLINE=1 qx run 14
```

Any value except an empty one turns it on, even `0`.

PowerShell has no such prefix form, so set the variable first. It then stays set until you close that window:

```powershell
$env:QX_OFFLINE = '1'; qx run 14
```

To turn it off again in the same window, run `Remove-Item -Path Env:\QX_OFFLINE`.

The automated tests of this repository, called CI, always set `QX_OFFLINE`. So no automated run can spend your free QPU minutes.

## The notebooks

The `notebooks/` folder holds four Jupyter notebooks. A notebook mixes explanations with code cells that you run one at a time. None of them is graded. They are there for you to experiment with. CI runs every code cell of every notebook, so none of them can break without anyone noticing.

| Notebook | What it is for |
|---|---|
| `playground.ipynb` | your scratch space, and the place to experiment. Change numbers and see what moves |
| `lab-1-qiskit-patterns.ipynb` | the four steps of a Qiskit pattern: map, optimize, execute, post-process |
| `lab-2-noise.ipynb` | readout error against gate error, based on the published error rates of a real IBM device. Readout turns out to do more damage than most people expect |
| `lab-3-dynamic-circuits.ipynb` | measuring partway through a circuit and acting on the result, ending in teleportation |

The exercises check your work. The labs show you more than an exercise has room for. Everything in them runs on a local simulator.

![The noise lab open in VS Code, showing an executed cell that runs the same Bell pair on three different pairs of physical qubits, and a table where the measured fidelity, 0.94, 0.88 and 0.97, tracks what the published readout rates predict.](https://raw.githubusercontent.com/TuguiDragos/quantum-exercises/main/readme-assets/06-vscode-notebook.png)

### Opening the notebooks

`qx init` copies the notebooks along with the exercises, but `qx` cannot run them. The tool keeps its packages in an environment of its own. A notebook needs a kernel, the Python process that runs its cells. This command builds a temporary environment with the course package, which brings everything the labs import, and with JupyterLab. Then it opens JupyterLab in your browser:

```bash
uv run --with quantum-exercises --with jupyterlab jupyter lab
```

Start it from your course folder, so that the notebooks appear in its file list. It installs nothing permanently. uv deletes the environment when Jupyter stops and keeps the downloads in its cache, so the next start is quick. To stop Jupyter, press Ctrl-C in its terminal.

In a clone, which has a `pyproject.toml`, you can use the project environment instead. It follows the same lockfile that the exercises are tested with:

```bash
uv sync
```

This creates `.venv` in the repository, with the kernel the notebooks run on.

In VS Code, the notebook kernel is a separate setting from the Python interpreter. If `qx doctor` passes but a notebook cannot import qiskit, that is the cause. Choose a kernel that has qiskit from the kernel picker at the top right of the notebook. In a clone, that is the one inside `.venv`.

## Troubleshooting

- `uv` or `qx` is not found after the install. Open a new terminal. If `qx` is still missing, run `uv tool update-shell` and open a new terminal again.
- `--help` on its own answers `command not found`. `--help` is an option, so it needs `qx` in front of it: `qx --help`.
- `qx` cannot find an `exercises/` directory. You are outside your course folder. Change into it with `cd`, or create a course with `qx init`.
- A run stops with TIMED OUT. An endless `while` loop is the usual cause. If the exercise needs more time, pass a longer limit with `qx run --timeout`.
- You want to start an exercise over. `qx reset` puts back the starting `exercise.py` and clears the progress of that exercise. It asks before it overwrites your file.
- A notebook in VS Code cannot import qiskit. Choose another kernel, as the notebooks section above explains.
- Your IBM key stopped working. Confirm it with `qx doctor --online`, then save a new key with `qx doctor --save-account`.

## Contributing

See [CONTRIBUTING.md](https://github.com/TuguiDragos/quantum-exercises/blob/main/CONTRIBUTING.md). To add an exercise, you create one directory and add its row to the course table above. The test suite checks the rest. CONTRIBUTING.md also lists every dependency, with the reason it is there.

## Security

[SECURITY.md](https://github.com/TuguiDragos/quantum-exercises/blob/main/SECURITY.md) explains how to report a problem and what the tool does with your IBM API key. In short, an account is optional, and the key never enters this repository. Also, `qx run` runs the `check.py` files of the copy you cloned, so clone only from a source you trust.

## Author

Tugui Dragos, [tuguidragos.com](https://tuguidragos.com).

If you use this project in written work, [CITATION.cff](https://github.com/TuguiDragos/quantum-exercises/blob/main/CITATION.cff) has the metadata. GitHub turns it into a formatted citation through the "Cite this repository" link in the sidebar.

### Notes from the author

I write down everything I learn about quantum computing, in order, on [tuguidragos.com](https://tuguidragos.com). Five of those notes appear below, picked again on the 1st and the 15th of every month:

<!-- NOTES:START -->
- [Why your qubits forget: decoherence in plain words](https://tuguidragos.com/why-your-qubits-forget-decoherence-in-plain-words/)
- [Qiskit Global Summer School 2026: 4 labs, 473 seconds of real quantum time, 1 badge](https://tuguidragos.com/qiskit-global-summer-school-2026-quantum-excellence-badge/)
- [Deutsch Jozsa: the hello world of quantum advantage](https://tuguidragos.com/deutsch-jozsa-the-hello-world-of-quantum-advantage/)
- [The honest state of quantum in 2026 (NISQ, no hype)](https://tuguidragos.com/the-honest-state-of-quantum-in-2026-nisq-no-hype/)
- [Grover's algorithm from scratch, and why only quadratic](https://tuguidragos.com/grovers-algorithm-from-scratch-and-why-only-quadratic/)
<!-- NOTES:END -->

<br>

## License

MIT. See [LICENSE](https://github.com/TuguiDragos/quantum-exercises/blob/main/LICENSE).

Qiskit is a trademark of IBM. This project is not affiliated with IBM or endorsed by it. It is an independent set of exercises written for Qiskit. That is why neither the project name nor the command contains "Qiskit" or "IBM".
