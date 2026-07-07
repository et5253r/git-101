# CLAUDE.md

Guidance for Claude Code (and other AI assistants) working in this repository.

## What this repo is

`git-101` is a small sandbox for practicing Git workflows (branching,
committing, merging, rebasing, conflict resolution, PRs). The code itself is
intentionally trivial — a single greeting module and its tests — so that the
Git operations, not the application logic, are the focus.

Do not over-engineer this project. If asked to "add a feature," keep it as
simple as the existing code (small functions, no frameworks, no external
dependencies) unless explicitly told otherwise.

## Structure

```
src/greeting.py         - greet(name) function + CLI entry point
tests/test_greeting.py  - unittest tests for greeting.py
README.md               - usage and suggested Git exercises
```

There is no build step, no package manifest, and no external dependencies —
just the Python 3 standard library.

## Running things

```bash
# Run the CLI
python3 src/greeting.py [name]

# Run tests
python3 -m unittest discover -s tests
```

## Conventions

- Plain standard-library Python only; do not introduce a dependency manager
  (pip/poetry/etc.) or third-party packages unless the task explicitly
  requires it.
- Keep `src/` and `tests/` mirroring each other: new modules in `src/` get a
  corresponding `tests/test_<module>.py`.
- Tests use `unittest` (already in use) rather than introducing pytest or
  another framework.
- Favor small, focused commits — this repo exists to demonstrate clean Git
  history, so commit messages and commit granularity matter here more than
  in a typical project.

## Working on this repo

- This repo is a teaching/practice sandbox, so when asked to demonstrate a
  Git concept (branch, merge, rebase, conflict, revert, etc.), actually
  perform the Git operations rather than just describing them.
- When adding example features (e.g. a new greeting style), keep them
  small enough to be a good subject for a single commit or PR.
