# Changelog

## 0.1.0 — 2026-12-09

First release.

- Skills `sv-setup` (device, connector, build under test, profile), `sv-plan` (verification plan from acceptance criteria, reviewed before running) and `sv-verify` (run, judge, record, report).
- Subagents `criteria-planner`, `device-runner` and `evidence-judge`, with the runner and the judge kept apart.
- Safety rules always on: the user signs in, no secrets typed, stop before actions that move money or cannot be undone, test builds and data only (`reference/safety.md`).
- Results `passes`, `fails`, `partial`, `blocked`, `not-verifiable`, `ambiguous` with confidence; links to story-audit check IDs.
- Verification record v1 and `scripts/summarize.py` (counts, `--compare`, `--folder`).
- Device setup guide for Android emulators, phones and iOS simulators with mobile-mcp, in English and Spanish.
