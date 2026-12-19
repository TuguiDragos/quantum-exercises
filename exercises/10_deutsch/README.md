# 10 - Deutsch's algorithm in one query

Exercise 09 showed that amplitudes can cancel. This exercise shows what that buys
you.

## The problem

Someone hands you a function `f` that takes one bit and returns one bit. You may
call it, but you may not look inside it. There are exactly four such functions:

| f | f(0) | f(1) | kind |
|---|---|---|---|
| constant zero | 0 | 0 | constant |
| constant one | 1 | 1 | constant |
| identity | 0 | 1 | balanced |
| not | 1 | 0 | balanced |

A constant function gives the same output for both inputs. A balanced function
gives 0 for one input and 1 for the other.

Your only job is to decide whether `f` is constant or balanced. Which of the four
it is does not matter.

A classical computer needs two calls to `f`. You compute `f(0)`, you compute
`f(1)`, and you compare them. One call can never settle it. Whatever that call
returns, two functions still fit, one constant and one balanced.

The Deutsch algorithm settles it with one call. Each call to the function counts
as one query. The gap between one query and two is proven, so no cleverer
classical program can close it.

## How the function is handed to you

You get `f` as a circuit called a phase oracle. An oracle is a black box: you can
use it, but you cannot look inside. This one flips the sign of an amplitude:

```
U_f |x>  =  (-1)^f(x) |x>
```

So an `|x>` where `f(x) = 1` comes back with a minus sign. An `|x>` where
`f(x) = 0` comes back unchanged.

All four oracles are written for you in `exercise.py`. Look at them. A constant
function either does nothing or negates everything. A balanced one negates
exactly one of the two basis states.

## The algorithm

```
H  ->  U_f  ->  H  ->  measure
```

That is the whole algorithm. It is the circuit from exercise 09, with the oracle
in the slot where you put `z`. That is exactly the point:

1. The first `H` puts the qubit into a superposition of both inputs, so the single
   oracle call sees both.
2. The oracle writes its answer into the signs of the amplitudes.
3. The second `H` interferes those signs.

What you measure depends only on whether the two signs agree:

- Constant: both amplitudes get the same sign. They reinforce on `|0>` and cancel
  on `|1>`, so you measure 0.
- Balanced: the signs disagree, so the cancellation lands the other way, and you
  measure 1.

The measurement tells you how `f(0)` and `f(1)` relate, and nothing about either
one on its own. That relation is all the question asked for, and it fits in one
query.

## Your task

Write two functions in `exercise.py`:

- `deutsch(oracle)` builds the circuit above, including its measurement, and
  returns it. `qc.compose(oracle, inplace=True)` inserts the oracle circuit into
  yours.
- `is_balanced(counts)` reads the verdict from the counts. It returns `True` for
  balanced and `False` for constant.

The runner tries your code on all four functions, with 256 shots each. Then it
runs two extra tests:

- It hands `deutsch` an oracle that is none of the four. Your circuit must put
  that oracle between the Hadamards too. This catches a `deutsch` that recognises
  the four oracles instead of composing whatever it is given.
- It hands `is_balanced` noisy counts like a real device gives, with a few shots
  going the wrong way. So take the outcome that occurred most often.

## Run it

```bash
qx run 10
```

## Honesty about the scale

One query instead of two will not break any encryption. The Deutsch algorithm
is a proof of concept. David Deutsch published it in 1985 to show that such a gap
exists at all.

The 1985 version differed from the circuit you built. It succeeded only half the
time, and when it failed, it said so. The deterministic one-query form you built
came in 1998, from Cleve, Ekert, Macchiavello and Mosca. It is the version people
usually mean by the name.

The mechanism matters more than the scale, because it carries on. The
Deutsch-Jozsa algorithm extends the problem to functions of n bits. A classical
computer then needs up to 2^(n-1) + 1 queries to be sure. The quantum circuit
still needs one. The Bernstein-Vazirani, Simon and Shor algorithms push the same
idea further. They put the answer into the phases, then interfere so the wrong
answers cancel.
