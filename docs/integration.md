# story-verify with story-audit and story-forge

[Español](integration.es.md)

Three plugins, three repositories, one team profile. Each works alone.

| Plugin | Looks at | Answers |
| --- | --- | --- |
| [story-forge](https://github.com/davilafon-popm/story-forge) | requirements and designs | writes the story |
| [story-audit](https://github.com/davilafon-popm/story-audit) | the story's text, its siblings and QA reviews | is the story precise and consistent? which QA findings came from it? |
| story-verify | the running app | does the build do what each acceptance criterion says? |

## How they connect

- **Profile.** All three read the same `story-forge.profile.yaml` (or a private `<company>.profile.yaml`). story-verify adds `markets[].apps` and `verify`; the others ignore them.
- **Check IDs.** When a criterion cannot be verified as written, story-verify names the story-audit check it relates to (Q-17 observable outcome, Q-06 vague words, Q-07 contradiction, Q-27 coverage), so the finding means the same in both plugins.
- **Records.** A verification record (`reference/verification-record.md`) tells story-audit what the app actually did: a clear criterion the app breaks points to development; a criterion nobody can verify points to the story. story-audit can read the record when it attributes QA points.
- **Ecosystem.** The shared contract — scenarios, stores, defect codes with their story safeguard, and the learning brief — is `reference/ecosystem.md`, identical in the three repositories.
- **Patterns.** `sv-patterns` can count story-audit's QA ledger together with its own records. Product-owner patterns become candidate lessons in story-audit's findings registry (through `sa-findings`); development patterns become a pre-QA checklist the Product Owner shares.
- **Writer.** Proposed rewrites of not-verifiable or ambiguous criteria go to the story writer (story-forge or your own) when you name the ticket.

story-verify never edits tickets, never writes to the wiki and never changes the findings registry.
