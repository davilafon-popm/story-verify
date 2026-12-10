# Team profile used by story-verify

story-verify reads the same team profile as story-forge and story-audit (`story-forge.profile.yaml` or a private `<company>.profile.yaml`), so a team that uses them configures once. A team with none of them copies `templates/profile.verify.template.yaml`.

In Claude desktop or Cowork the profile usually lives in a folder on the user's computer: read it with the computer tools. Subagents cannot read it; the main conversation copies what they need into their assignment. A real profile is private and never committed to a public repository.

## Sections read

| Section | Used for |
| --- | --- |
| `story.language`, `story.criteria_style` | Report language, scenario keywords |
| `markets[].detect_by`, `markets[].tracker` | Which market a ticket belongs to; where to read the story |
| `markets[].channels` | Which channel a story belongs to (only mobile channels are verified on a device) |
| `markets[].apps` | The build under test per channel: platform, app id, environment, where the build comes from |
| `markets[].data` | Market facts to compare on screen (phone, currency, document format) |
| `verify.stop_actions` | The app's own labels for controls that must not be tapped (adds to `reference/safety.md`) |
| `verify.language_switch` | How to change the app's language, when criteria cover several languages |
| `verify.records.location` | Where verification records and evidence go |
| `verify.device` | Preferred device id; "ask" when several are available |
| `verify.patterns` | Patterns registry per market and thresholds |
| `audit.qa_ledger` | The ecosystem's single QA ledger (written by story-audit); `verify.patterns.qa_ledger` only when story-audit is not used |
| `markets[].findings` | Findings registry where confirmed patterns become candidate lessons (shared with story-audit and story-forge) |
| `markets[].learning.brief` | The ecosystem's learning brief that writers read first (`reference/ecosystem.md`) |
| `agents.routing` | Model per subagent (`criteria_planner`, `device_runner`, `evidence_judge`, `pattern_analyst`) |

## `markets[].apps`

```yaml
apps:
  - channel: mobile
    platform: android            # android | ios
    app_id: "com.example.app.qa" # package name or bundle id
    name: "Example (QA)"
    environment: qa              # qa | uat | staging — never production
    source: firebase-app-distribution   # file | firebase-app-distribution | testflight | store-internal
    source_notes: "invitation sent to the tester's work email"
```
