# CLAUDE.md — siteworx

Project instructions for Claude Code. This repo is **public**: keep personal or sensitive context out of this file and out of commits. Personal preferences live in the user-level `~/.claude/CLAUDE.md`.

## Repo
- `decision_tree_example.py`: two decision-tree examples, from scratch and with scikit-learn (iris dataset).
- Run it with `python3 decision_tree_example.py`. Needs `scikit-learn`. The `graphviz` visualisation step is optional.
- No tests and no build step yet. When you add code, add a runnable check and report its output.

## Working rules
- Answer the core request first. Dense and structured, no filler, no greetings or sign-offs.
- Spec before code. State inputs, decision logic, and outputs with acceptance criteria. Prefer the smaller change.
- Evidence over assertion:
  - Cite `file:line` for claims about code.
  - Show command or test output for claims about behaviour.
  - Say plainly what was not run or verified.
- Never fabricate sources, APIs, or results. Mark guesses `[UNVERIFIED]` and say how to check them.
- If a search for something comes up empty, report where you looked and propose next steps. Don't stop at "not found".
- Durable outputs go to Markdown files in Git, not chat.
- Never commit secrets: `.env`, credentials, or tokens.
