# 01 - Your environment works

Before any quantum mechanics, settle one boring question. You need to know that the
code you write in this course runs, and which version of Qiskit it runs on.

Many quantum tutorials break at exactly this step, and they never warn you. You get
an error about `execute` or `Aer`. You assume you misunderstood the physics, and you
give up.

You did not misunderstand anything. You were following instructions written for an
older version of Qiskit. Qiskit 1.0 removed both `execute` and `Aer` from the
`qiskit` package.

So the first exercise checks the ground you stand on.

## Your task

Open `exercise.py` and do two things:

1. Import the `qiskit` package.
2. Set `qiskit_version` to the version string that Qiskit reports about itself.

The runner compares your answer with the Qiskit that `qx` itself runs on. It also
reads your file. If you type the version number in by hand, the check fails, even
when the number is right. So a number copied from a blog post will not pass.

## Run it

```bash
qx run 1
```

When your answer passes, the runner shows the installed versions of three packages:

- `qiskit`, the core Qiskit library
- `qiskit-aer`, a fast simulator for Qiskit circuits
- `qiskit-ibm-runtime`, the client for IBM quantum computers

## What you should take away

Many Python packages store their own version in an attribute called `__version__`,
which you read as `package.__version__`. Print it first when your code behaves
differently from a tutorial. With Qiskit, many "this does not work" moments come
from a version mismatch.

The standard library offers a second way: `importlib.metadata.version("qiskit")`
returns the same string, and the runner accepts it too.
