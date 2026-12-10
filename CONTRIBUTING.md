# Contributing

Thanks for helping improve story-verify.

- Open an issue first for new results, record fields or safety rules. Safety rules can be added, never relaxed.
- Check IDs cited here (Q-06, Q-07, Q-17, Q-27) belong to [story-audit](https://github.com/davilafon-popm/story-audit)'s check catalog; do not invent new ones here.
- Every wrong verdict found in real use is a good new case for `evals/`.
- Never commit real profiles, verification records, screenshots, app ids of private builds, company names or ticket keys. Run `python tools/sanitize_check.py` (add private terms to a git-ignored `.sanitize-denylist`).
- Before a pull request: `python tools/validate_plugin.py`, `python tools/check_references.py`, `ruff check .`, `pytest -q tests`.

## Releasing

`python tools/release.py --evals` runs every check (structure, paths, shared contracts in strict mode, sensitive data, ruff, pytest, `claude plugin validate`, `claude plugin eval`) and builds `dist/story-verify.plugin` from the last commit; the same commit always gives the same bytes. With `--publish` and an authenticated `gh` it creates the release `vX.Y.Z` with that file; otherwise it prints the manual steps.

The shared files (`reference/ecosystem.md`, `reference/findings-format.md`, `reference/schemas/`, `scripts/build_brief.py`, `scripts/schema_check.py`, `tools/check_shared_contracts.py`, `tools/release.py`) change in every repository of the ecosystem in the same release. CI only warns about differences on push, because the repositories are published one after another, and fails on the release.
