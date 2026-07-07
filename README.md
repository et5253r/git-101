# git-101

A small sandbox repository for practicing Git fundamentals: commits, branches,
merges, and pull requests, using a tiny Python example project as the thing
being changed.

## Contents

- `src/greeting.py` — a small module with a `greet()` function and a CLI entry
  point, used as the example code to practice Git workflows against.
- `tests/test_greeting.py` — unit tests for `greeting.py`.

## Getting started

```bash
python3 src/greeting.py World
# -> Hello, World!

python3 -m unittest discover -s tests
```

## Suggested exercises

- Create a feature branch, add a new greeting style, and open a PR.
- Introduce a bug, write a failing test that catches it, then fix it.
- Practice rebasing a feature branch on top of updated `main`.
- Practice resolving a merge conflict by having two branches edit the same
  line in `src/greeting.py`.
