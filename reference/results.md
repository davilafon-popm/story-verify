# Results per criterion

Every criterion of the story gets exactly one result.

| Result | Meaning | Typical cause | Feeds story-audit |
| --- | --- | --- | --- |
| `passes` | Every observable "then" of the criterion was seen on the device, with evidence | — | — |
| `fails` | The criterion is clear and testable, and the app does something else | development (or environment if the service is down) | QA category `development` / `environment` |
| `partial` | Some "then" observed, at least one did not happen | development | `development` |
| `blocked` | Could not reach the state the "given" needs: no test data, service error, sign-in not done, a stop action, a crash | environment, data, safety | `environment` (or none for stop actions) |
| `not-verifiable` | The criterion cannot be checked as written: vague words, no observable outcome, outcome only in a back-end system | story | `story-gap`, check Q-17 (and Q-06 if vague) |
| `ambiguous` | The app does something reasonable that the criterion does not clearly allow or forbid | story | `story-gap`, check Q-07 or Q-27 |

## Defect type, owner and subject

Every result other than `passes` also gets a defect type, an owner (`development`, `product-owner`, `environment`) and a short generic subject, following `reference/defect-types.md`. They are what `sv-patterns` learns from.

## Confidence

- **high**: the expected text, state or navigation was read from the screen's element list (accessibility tree) or is unmistakable in a screenshot.
- **medium**: seen only in a screenshot, or the expected text differs only in punctuation, case or spacing.
- **low**: inferred (for example from a log or a generic error) — goes to "To check" and is not counted.

## Rules

- A result cites the criterion number and quotes the observed text.
- Literal texts are compared exactly; report differences in wording as `fails` only when the story quotes the text literally.
- A design difference that the story does not mention is not a failure of the story's criteria: list it under "Other observations".
- Never mark `passes` from memory of a previous run: every result needs evidence from this run.
