# 15 - Reading a noisy result honestly

Exercise 11 told you that a Bell state never produces `01` or `10`.

Exercise 14 produced them anyway:

```
{"00": 507, "11": 448, "01": 25, "10": 44}
```

These numbers come from a real run. The exercise 14 circuit ran on `ibm_fez` on
4 August 2026, with 1024 shots. `ibm_fez` is an IBM Heron processor with 156
qubits. In 69 of those shots, the two qubits disagreed. The theory says that
cannot happen.

Both statements are correct. The first one describes an ideal Bell state, which
is a mathematical object. The second one describes a physical device. Its qubits
are made of superconducting metal, held near absolute zero. On such a device,
qubits lose coherence, which means their quantum state slowly fades. Gates are
slightly off, and the readout sometimes reports the wrong bit.

At this point, your instinct is to assume you made a mistake and to search your
circuit for it. That instinct is wrong. Unlearning it is one of the last lessons
of Act III.

## The professional habit

Stop asking whether your result is clean. Ask how far it is from the ideal, and
whether that distance is normal for this machine.

For a Bell state, the natural measure is how often the two qubits agreed:

```
agreement = (count("00") + count("11")) / total_shots
```

An ideal Bell state gives 1.0. The real `ibm_fez` run above gives 0.933.

A result around 0.5 means that the two qubits came out uncorrelated. That result
is worth investigating. It does not tell you what went wrong, only that something
did. A missing `cx` lands at 0.5, and so does anything else that destroys the
correlation. What 0.5 does tell you is that this circuit did not work, and that
is the useful part.

Read the number in one direction only:

- A low agreement tells you that something is broken.
- A high agreement does not prove that the qubits were entangled. The sealed
  envelopes from exercise 11 also agree every time. A device that reported `00`
  and `11` in turn would also score 1.0, with nothing quantum going on at all.

To settle that question, you need correlations along different axes. That is
exercise 20.

So this number measures one thing: the distance from the ideal, along the one
axis you looked at. That is the question this exercise asks. Without the number,
you are guessing.

## Your task

In `exercise.py`, write two functions and answer one question:

- `agreement_rate(counts)`: the fraction of shots in which the two qubits
  agreed.
- `disagreement_rate(counts)`: the fraction of shots in which they disagreed.
- `explanation`: what causes the `01` and `10` shots in the counts above. Set it
  to one of the three strings listed in `exercise.py`: `"bug"`, `"noise"` or
  `"physics"`.

The two rates must always add up to 1, because every shot falls into exactly one
of the two groups.

## Run it

```bash
qx run 15
```

## Where this goes next

Measuring error is the first step toward error correction. Physical qubits make
too many errors for long computations. The plan is to combine many unreliable
physical qubits into one reliable "logical" qubit. That work starts from numbers
like the one you learn to compute here.
