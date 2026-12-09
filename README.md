# story-verify

[Español](README.es.md) · License: [Apache 2.0](LICENSE) · Status: early release (0.1.0) · Companions: [story-audit](https://github.com/davilafon-popm/story-audit), [story-forge](https://github.com/davilafon-popm/story-forge)

Verifies a user story's acceptance criteria on the running app — Android emulator, iOS simulator or a real phone — and records, for every criterion, whether it passes, fails, is blocked or cannot be verified as written, with screenshots as evidence.

| Skill | What it does |
| --- | --- |
| `sv-setup` | Checks the device connection, installs or locates the test build, adds the app and verify sections to the team profile |
| `sv-plan` | Turns the criteria into a verification plan to review first: start screen, data, steps, observable outcome, stop actions, criteria not verifiable as written |
| `sv-verify` | Runs the plan on the device, judges each criterion with evidence, saves a record and a report |

Subagents: `criteria-planner` (plans, never touches the device), `device-runner` (operates the device, never judges), `evidence-judge` (judges from the runner's observations, never operates the device). Keeping the runner and the judge apart avoids "it looked fine" verdicts.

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

## With story-audit and story-forge

See [docs/integration.md](docs/integration.md). story-verify never edits tickets or writes to the wiki.

## Repository

```
.claude-plugin/   plugin and marketplace manifests (the plugin is the repository root)
skills/           sv-setup, sv-plan, sv-verify
agents/           criteria-planner, device-runner, evidence-judge
reference/        safety, results, verification record, device tools, profile, report
scripts/          summarize.py (counts, --compare, --folder)
templates/        minimal profile
evals/            evaluation cases (claude plugin eval story-verify@story-verify)
docs/             device setup, integration
tools/, tests/    validation, sensitive-data scan, tests (CI: validate)
```

License: Apache 2.0. Author: David Dávila.
