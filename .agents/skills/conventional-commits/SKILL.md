---
name: conventional-commits
description: Suggest a git commit message in Conventional Commits format for the staged change; the user runs the commit. Use when the user asks to commit, to write or check a commit message, or to name a squash-merge title.
---

# Conventional commits

Goal: one commit message that describes the staged change, in English, in
Conventional Commits format, checked by a script and handed to the user, who runs
`git commit` themselves.

## Steps

1. Run `git diff --staged --stat`, then `git diff --staged`.
   - Nothing staged? Stop and ask the user what to stage. Do not run `git add` on
     your own.
   - The staged change mixes unrelated things (e.g. a feature and a docs typo)?
     Suggest splitting it into two commits before writing anything.
2. Pick the **type** from what the diff does, not from the file names:

   | Type | When |
   | --- | --- |
   | `feat` | new behaviour for the player or the API |
   | `fix` | a bug fix |
   | `refactor` | code change with no behaviour change |
   | `test` | tests only |
   | `docs` | documentation only (`docs/`, README, plans) |
   | `build` | `pyproject.toml`, `uv.lock`, Dockerfile, dependencies |
   | `ci` | `.github/workflows/` |
   | `chore` | anything else that touches no source code (`.gitignore`, editor config) |

3. Pick an optional **scope** from the folder: `domain`, `api`, `ui`, `e2e`, `data`,
   `agents`. Leave it out when the change spans many areas.
4. Write the **header**: `type(scope): summary`
   - imperative mood, lower case, no final period: `add`, not `added` / `adds`;
   - 72 characters at most;
   - says *what* changes, not *which files*.
5. Add a **body** only if the *why* is not obvious from the header: a blank line,
   then short lines (≤ 72 chars) explaining the reason. Add `Refs #<n>` when there
   is an issue.
6. Breaking change to a contract (`api/schemas.py`, the `simulate_battle`
   signature)? Add `!` after the type and a `BREAKING CHANGE:` footer.
7. Check the message:

   ```bash
   python3 .agents/skills/conventional-commits/scripts/check_msg.py "<message>"
   ```

   Fix it until the script prints `OK`.
8. Give the message to the user and **stop**. The user commits, not you:
   - show the checked message in a code block;
   - add the ready-to-copy command: `git commit -m "<header>"`, or, with a body,
     `git commit -m "<header>" -m "<body>"`;
   - **never** run `git commit` or `git push`, even if the user says "commit": answer
     with the message and the command instead.

## Examples from this repo

Good:

```text
docs: add requirements for the RandomSource port
build: init python project with uv, ruff and pytest
feat(domain): add type chart with dual-type multipliers
```

Bad, and why:

```text
docs/game design          # no "type:" prefix
docs:add italian docs     # missing space after the colon
Added RandomSource.       # no type, past tense, final period
```
