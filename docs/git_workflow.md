# Git Workflow and Repository Conventions

Task: P01-06. This document records how work is done in this repository. It describes the
current working style and can be changed whenever the way of working changes.

## 1. How changes reach `main`

- `main` always holds work that is finished and checked.
- Each task is done on its own branch, created from the latest `main` (or from the branch it
  depends on while that one is unmerged).
- A branch is merged into `main` through a pull request, so each task keeps one reviewable unit
  and the board issue can be closed by it.
- Branch names describe the work in a few words, for example `setup/python-environment` or
  `data/tick-filtering`. The task ID in the commit message links the branch to the board.

## 2. Commit messages

- First line: a short imperative summary (for example "Add tick filtering rules").
- Body when needed: why the change was made.
- Reference the task with its issue number or task ID, for example `Refs #5` or `P01-04`.
  The issue number is the one shown on the board, not the old numbers from the previous repository.

## 3. Pull requests

A pull request should say which task it completes, what changed, and tick the acceptance
criteria of that task. Before merging: the pre-commit hooks pass and the tests pass.

## 4. Labels and task IDs

- Task IDs follow `Pxx-yy` (phase and sequence), for example `P01-06`.
- Labels in use: `Setup`, `documentation`, `data`, `research`, `kalman`, `features`,
  `environment`, `rl`, `risk`, `evaluation`, `deployment`.

## 5. What never goes into Git

| Item | Where it lives instead |
|---|---|
| Raw, interim and processed market data | `data/` on the local machine (folders kept with `.gitkeep`) |
| Model checkpoints, trained policies | `models/` on the local machine or MLflow |
| MLflow runs, experiment output, logs | `tracking/`, `experiments/`, `logs/` |
| Credentials, tokens, API keys, `.env` files | Local `.env` (a `.env.example` without values may be committed) |
| Trading account or broker information | Not stored in the repository |

The `.gitignore` enforces this for the paths above. `.gitattributes` keeps line endings
consistent (LF).

## 6. If something sensitive or large is committed by mistake

1. Stop and do not push if it has not been pushed yet. Remove it from the commit
   (`git rm --cached <file>` and amend or reset the local commit).
2. If it has been pushed: treat any credential as exposed and revoke or rotate it first.
3. Then remove the file from history (for example with `git filter-repo`) and force-push, and
   tell anyone who cloned the repository.
4. Add the path to `.gitignore` so it cannot happen again.

## 7. Checklist for this task (P01-06)

- [x] Workflow documented.
- [x] `.gitignore` covers data, models, tracking output, logs and environment files.
- [x] Rule about raw data and credentials documented, with the recovery steps.
- [x] `.gitattributes` added.
- [ ] Optional: pull request and issue templates under `.github/` (not added; add them if wanted).
