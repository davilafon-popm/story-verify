# Changelog

## 0.4.0 — 2026-12-09

Integrity, speed and calibration.

- `sv-plan` saves the plan per story update (`plan-<story last update>.md`) and reuses it while the story does not change; `sv-verify` starts from it.
- `sv-patterns` reads story-audit's QA ledger (`audit.qa_ledger`) and builds the learning brief with `scripts/build_brief.py` (shared with story-audit).
- JSON schemas for the verification record, the audit record and the QA ledger (`reference/schemas/`), checked by `scripts/schema_check.py` (shared) and `summarize.py --check`.
- mobile-mcp pinned to 1.0.21 in the setup guide; Android 15/16 (API 35/36) images recommended.
- `tools/release.py` (shared) runs every check, builds a deterministic `.plugin` and creates the release. CI warns about shared-contract differences on push and is strict on releases.

## 0.3.0 — 2026-12-09

The story ecosystem.

- `reference/ecosystem.md` (shared word for word with story-forge and story-audit): scenarios with one, two or three members, shared stores, one defect taxonomy with the **safeguard** each story must state, the learning brief and the handoffs.
- `sv-patterns` now shares confirmed patterns: product-owner patterns become candidate lessons and development patterns become candidate safeguard lessons in the findings registry, and it refreshes the market's learning brief that writers read first.
- Carries `reference/findings-format.md` (shared) and the multi-repository `tools/check_shared_contracts.py` (strict in CI).
- Fix: plugin description shortened to the 500-character limit; the validator now checks every description.

## 0.2.0 — 2026-12-09

It learns which mistakes keep repeating.

- Defect types and owners for every criterion that does not pass (`reference/defect-types.md`): development `D-*`, product owner `S-*` (linked to story-audit checks), environment `E-*`, plus a short generic subject.
- Patterns registry per market (`reference/patterns-format.md`): candidate → confirmed → reported → resolved, and `recurring` when a reported mistake comes back.
- New skill `sv-patterns` and subagent `pattern-analyst`; `scripts/summarize.py --patterns` counts defects by owner and type across stories, epics, sprints and builds, optionally with story-audit's QA ledger (`--ledger`).
- Verification record v2: `epic`, `sprint`, and `defect_type`, `owner`, `subject` per criterion (v1 records are still read).
- New evaluation case `patterns-recurring`.

## 0.1.0 — 2026-12-09

First release.

- Skills `sv-setup` (device, connector, build under test, profile), `sv-plan` (verification plan from acceptance criteria, reviewed before running) and `sv-verify` (run, judge, record, report).
- Subagents `criteria-planner`, `device-runner` and `evidence-judge`, with the runner and the judge kept apart.
- Safety rules always on: the user signs in, no secrets typed, stop before actions that move money or cannot be undone, test builds and data only (`reference/safety.md`).
- Results `passes`, `fails`, `partial`, `blocked`, `not-verifiable`, `ambiguous` with confidence; links to story-audit check IDs.
- Verification record v1 and `scripts/summarize.py` (counts, `--compare`, `--folder`).
- Device setup guide for Android emulators, phones and iOS simulators with mobile-mcp, in English and Spanish.
