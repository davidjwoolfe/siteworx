# Backup manifest

Created 2026-12-12 by consolidating every branch of this repo into `claude/optimistic-gauss-yk143m`.
The source branches were **not** changed or deleted. Their original commits are kept in this branch's history.

## Source branches

| Branch | Tip commit | Project folder | Files |
|---|---|---|---|
| `claude/start-email-feature-011CUKw6Kn4FZn1AydaFz1oT` | `ef1f0621b8f71bf8fccc7b27a947235a106bf13d` | decision_tree_example.py | 1 |
| `ccr-adf88fd1-cxzmzk` | `0c5a70f81e3af19bed953ecb5b540014c4fb8ca5` | research/mric/ | 12 |
| `claude/modest-bell-v4hpap` | `25329d20ecf1b144a6782470abb3700549477d00` | iron-keep/ | 8 |
| `claude/sleepy-ritchie-qgseog` | `d309e560d54996c2f728ee89c32e0a132f91ba07` | CLAUDE.md, requirements*, tests/ | 8 |

## Verify it yourself

Each command prints nothing (or exits 0) if the backup holds that branch completely:

```bash
git fetch origin
git merge-base --is-ancestor origin/ccr-adf88fd1-cxzmzk origin/claude/optimistic-gauss-yk143m && echo OK ccr-adf88fd1-cxzmzk
git merge-base --is-ancestor origin/claude/modest-bell-v4hpap origin/claude/optimistic-gauss-yk143m && echo OK claude/modest-bell-v4hpap
git merge-base --is-ancestor origin/claude/sleepy-ritchie-qgseog origin/claude/optimistic-gauss-yk143m && echo OK claude/sleepy-ritchie-qgseog
git merge-base --is-ancestor origin/claude/start-email-feature-011CUKw6Kn4FZn1AydaFz1oT origin/claude/optimistic-gauss-yk143m && echo OK claude/start-email-feature-011CUKw6Kn4FZn1AydaFz1oT
sha256sum -c BACKUP_SHA256SUMS
```

## Known issue carried over unchanged

`tests/__pycache__/*.pyc` is a compiled cache file committed by mistake on `claude/sleepy-ritchie-qgseog`. It is kept so the backup is exact, and it is safe to delete.

## Not in this backup

- Claude artifacts (about 64 pages on claude.ai). This repo is **public**, and several of them hold medical and financial details, so they were not copied here.
- Work left only in old cloud-session containers (Lacuna desktop build, the uncommitted Design-implementation CSS fixes, the Claude Modernization repo bundle).
