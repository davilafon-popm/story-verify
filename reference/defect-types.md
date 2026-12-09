# Defect types and owners

The codes, owners and story safeguards are defined once for the whole ecosystem in `reference/ecosystem.md`; this page adds examples and the rules for choosing a code during verification.

Every criterion that does not pass gets one **defect type**, one **owner** and a short **subject** (the element or area, in a few generic words, e.g. "titles of the destination sheet", "insufficient-funds message"). Patterns (`reference/patterns-format.md`) are built from these three fields, so use the same codes and keep subjects generic.

## Development (owner: `development`)

| Code | The app… | Example |
| --- | --- | --- |
| `D-TEXT` | shows a text different from the literal text in the story | title "Transfer" instead of "Own transfer" |
| `D-I18N` | shows a text in the wrong language, or untranslated | labels in Spanish with the app in English |
| `D-MARKET` | shows data of another market | another country's phone, currency, links or catalog |
| `D-ERROR` | shows a generic or technical error instead of the specified message | "UNKNOWN_ERROR" instead of "Insufficient funds" |
| `D-VALIDATION` | misses or breaks a validation | invalid email enables "Send"; amount above balance accepted |
| `D-STATE` | shows, hides, enables or disables an element against the story | shortcut visible for a feature out of scope |
| `D-NAV` | goes to the wrong screen or step | "Back" closes the flow instead of the sheet |
| `D-DATA` | shows wrong data, order or format | amount without decimals, wrong list order |
| `D-UNFINISHED` | shows "not implemented" or a placeholder for something in scope | entry point opens a "not implemented" dialog |
| `D-CRASH` | crashes, freezes or loses the session | app closes when opening the breakdown |

## Story (owner: `product-owner`)

| Code | The criterion… | story-audit check |
| --- | --- | --- |
| `S-VAGUE` | uses vague words ("valid", "correctly", "the message received") | Q-06, Q-19 |
| `S-NOT-OBSERVABLE` | has no outcome visible in the app, or only in a back-end system | Q-17 |
| `S-AMBIGUOUS` | allows more than one reading; the app's behavior is one of them | Q-07 |
| `S-GAP` | does not define a behavior the app needs (a state, an error, a limit) | Q-27, Q-18 |
| `S-SCOPE` | promises something out of the release scope, or omits something in scope | Q-29 |
| `S-DESIGN` | contradicts the design or uses another channel's design | Q-12, Q-10 |
| `S-RULE` | ignores an applicable rule of the knowledge base (language, formats, market data) | Q-14, Q-20 |

## Environment (owner: `environment`)

| Code | Cause |
| --- | --- |
| `E-SERVICE` | a back-end service is down, slow or returns an error not caused by the app |
| `E-DATA` | the test data the criterion needs does not exist |
| `E-BUILD` | wrong build, environment or configuration |

## Rules

- `fails` and `partial` are usually `D-*`; `not-verifiable` and `ambiguous` are always `S-*`; `blocked` is `E-*` (or none for a stop action).
- When the story is clear and the app breaks it, the owner is development even if the story could be better.
- When the story does not define the behavior, the owner is the product owner even if the app's behavior looks wrong.
- If evidence is not enough to choose, use the closest code with confidence `low`; low-confidence rows do not count towards patterns.
