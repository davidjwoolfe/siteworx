# CLAUDE.md — siteworx

Project instructions for Claude Code. This repo is **public**: keep personal or sensitive context out of this file and out of commits. Personal preferences live in the user-level `~/.claude/CLAUDE.md`.

## Repo
- `decision_tree_example.py`: two decision-tree examples, from scratch and with scikit-learn (iris dataset).
- Dependencies come in three tiers:
  - `requirements.txt`: runtime (scikit-learn, graphviz). The system `dot` binary comes from `apt-get install graphviz`.
  - `requirements-dev.txt`: adds pytest and ruff.
  - `requirements-research.txt`: optional (matplotlib, statsmodels, lifelines, biopython, anthropic).
- Install: `pip install -r requirements-dev.txt`.
- Run: `python3 decision_tree_example.py`. Without scikit-learn, Example 2 prints a note and the script still exits 0. Don't read exit 0 as success.
- Test: `python3 -m pytest -q`. The tests fail if Example 2 is skipped.
- Lint: `ruff check .`
- When you add code, add a test and report its output.
- If lifelines fails while building `autograd-gamma`, run `pip install --use-pep517 autograd-gamma` first. The old system setuptools breaks the legacy build.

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
