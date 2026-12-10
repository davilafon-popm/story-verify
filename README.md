# story-verify

[Español](README.es.md) · License: [Apache 2.0](LICENSE) · Status: early release (0.3.0) · Companions: [story-audit](https://github.com/davilafon-popm/story-audit), [story-forge](https://github.com/davilafon-popm/story-forge)

Verifies a user story's acceptance criteria on the running app — Android emulator, iOS simulator or a real phone — and records, for every criterion, whether it passes, fails, is blocked or cannot be verified as written, with screenshots as evidence.

| Skill | What it does |
| --- | --- |
| `sv-setup` | Checks the device connection, installs or locates the test build, adds the app and verify sections to the team profile |
| `sv-plan` | Turns the criteria into a verification plan to review first: start screen, data, steps, observable outcome, stop actions, criteria not verifiable as written |
| `sv-verify` | Runs the plan on the device, judges each criterion with evidence, saves a record and a report |
| `sv-patterns` | Learns which mistakes keep repeating — by developers or in the stories — across stories, sprints and builds, and whether they come back after being reported |

Subagents: `criteria-planner` (plans, never touches the device), `device-runner` (operates the device, never judges), `evidence-judge` (judges from the runner's observations, never operates the device), `pattern-analyst` (clusters repeated defects, never counts by hand). Keeping the runner and the judge apart avoids "it looked fine" verdicts.

## Safe by design

- **You sign in.** It never types passwords, PINs, one-time codes, tokens or account numbers; it waits for you to complete those steps on the device.
- **Stop actions.** It stops before anything that moves money, cannot be undone or reaches a real person (execute a transfer, pay, delete, block a card, send), even in a test environment. Your app's labels for those controls go in the profile.
- **Test builds only,** test data only, evidence kept in your private folder. Details: [reference/safety.md](reference/safety.md).

## Install

1. Prepare a device and the [mobile-mcp](https://github.com/mobile-next/mobile-mcp) connector: [docs/device-setup.md](docs/device-setup.md).
2. Claude Code:

   ```
   /plugin marketplace add davilafon-popm/story-verify
   /plugin install story-verify@story-verify
   ```

   Claude desktop or Cowork: download this repository as a zip, rename it `story-verify.plugin` and add it as a plugin.
3. Say "set up story verification", then "plan the verification of ABC-123" and "verify story ABC-123 in the app".

Your team profile (tracker, apps, stop-action labels, evidence folder) stays private in your working folder: copy `templates/profile.verify.template.yaml`, or add the `apps` and `verify` sections to the profile you use with story-forge or story-audit.

## Results

`passes` · `fails` · `partial` · `blocked` · `not-verifiable` · `ambiguous`, each with a confidence level ([reference/results.md](reference/results.md)). `not-verifiable` and `ambiguous` are findings about the story, linked to story-audit's check IDs; `fails` points to development. Records ([reference/verification-record.md](reference/verification-record.md)) can be summarized and compared between runs with `scripts/summarize.py`.

## It learns

Every criterion that does not pass gets a defect type and an owner — development (`D-I18N` untranslated text, `D-ERROR` generic error, `D-MARKET` another market's data…), product owner (`S-VAGUE`, `S-GAP`, `S-SCOPE`…) or environment ([reference/defect-types.md](reference/defect-types.md)). `sv-patterns` groups them over time (optionally with QA's findings from story-audit), keeps a private patterns registry ([reference/patterns-format.md](reference/patterns-format.md)) and flags the ones that are **recurring after being reported**. Each confirmed pattern gets a preventive action: a pre-QA checklist item for developers, or a lesson the story writer reads before the next story. Patterns are about repeated mistakes, never about people.

## Part of the story ecosystem

story-verify is one of three plugins that work alone and learn together — [story-forge](https://github.com/davilafon-popm/story-forge) writes, [story-audit](https://github.com/davilafon-popm/story-audit) reviews, story-verify checks the app. Install only what your scenario needs. They share one profile, one defect taxonomy and a small **learning brief** per market that the writer reads first, so a mistake found in the app is prevented in the next story's first draft. Details: [reference/ecosystem.md](reference/ecosystem.md) and [docs/integration.md](docs/integration.md). story-verify never edits tickets.

## Repository

```
.claude-plugin/   plugin and marketplace manifests (the plugin is the repository root)
skills/           sv-setup, sv-plan, sv-verify, sv-patterns
agents/           criteria-planner, device-runner, evidence-judge, pattern-analyst
reference/        ecosystem, findings format, safety, results, defect types, patterns registry, verification record, device tools, profile, report
scripts/          summarize.py (counts, --compare, --folder, --patterns, --check), schema_check.py and build_brief.py (shared with story-audit)
templates/        minimal profile
evals/            evaluation cases (claude plugin eval story-verify@story-verify)
docs/             device setup, integration
tools/, tests/    validation, sensitive-data scan, tests (CI: validate)
```

License: Apache 2.0. Author: David Dávila.
