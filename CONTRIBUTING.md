# Contributing

Thanks for helping improve story-verify.

- Open an issue first for new results, record fields or safety rules. Safety rules can be added, never relaxed.
- Check IDs cited here (Q-06, Q-07, Q-17, Q-27) belong to [story-audit](https://github.com/davilafon-popm/story-audit)'s check catalog; do not invent new ones here.
- Every wrong verdict found in real use is a good new case for `evals/`.
- Never commit real profiles, verification records, screenshots, app ids of private builds, company names or ticket keys. Run `python tools/sanitize_check.py` (add private terms to a git-ignored `.sanitize-denylist`).
- Before a pull request: `python tools/validate_plugin.py`, `python tools/check_references.py`, `ruff check .`, `pytest -q tests`.
