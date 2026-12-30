# Proofs checked by machine

The proofs from the lectures, checked with Lean 4 and its library Mathlib.
They are literate programs: the `.lean` files are tangled from them.

- `common.nw` is the chapter that the lectures share: how to read Lean,
  probability, adversaries that ask questions, and `check.py`, which runs
  Lean and compares the result with what the notes print.
- Each lecture has its own part in its `proofs.nw`.
- `lean-toolchain` and `lake-manifest.json` fix the versions.
- `leansigns.tex` declares Lean's mathematical signs for LaTeX.

Building notes and slides never needs Lean.

## Checking

You need `noweb`, and `elan`, which installs Lean:

    make fetch    # once: Mathlib's prebuilt files, a few gigabytes
    make check    # every lecture's proofs, and those in common.nw

`make check-proofs` in a lecture's directory checks only that lecture.

## Adding a lecture

Its `proofs.nw` tangles the `.lean` files, `lean.txt` with the axioms that we
expect for each theorem, and `lean.py`, which calls `check.py`.
Its `Makefile` lists them before it includes `noweb.mk`:

    PROOFS+=	examples/lean.py examples/lean.txt
    PROOFS+=	examples/Hash.lean examples/Mac.lean
    NOWEB_SUFFIXES+=	.lean

and the last line of its `preamble.tex` is

    \input{../../proofs/leansigns.tex}

A file can import another lecture's file.  `check.py` finds it by its name, so
two lectures can't have files with the same name.
