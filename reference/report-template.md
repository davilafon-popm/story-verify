# Verification report

Use the profile's report language. Keep it short: the record holds the detail.

```
Verification <KEY> — <title>
<market> · <channel> · app <app id> <version> (<environment>) · device <device> (<platform> <os>) · <date>

Result: <n> passes · <n> fails · <n> partial · <n> blocked · <n> not verifiable · <n> ambiguous

| # | Criterion (short) | Result | Confidence | Observed (quoted) | Evidence |
| - | ----------------- | ------ | ---------- | ----------------- | -------- |

Fails and partial: what the criterion says vs what the app did (quote both).
Blocked: why, and what is needed to unblock (test data, sign-in, service, stop action).
Not verifiable / ambiguous: the wording problem and a proposed rewrite of the criterion.
Other observations: differences from the design or other screens that the story does not cover.
Defects: type · owner · subject per failing criterion; "repeats P-…" when it matches a known pattern.
For story-audit: QA attribution hints (fails → development; not verifiable/ambiguous → story-gap with check ID).
Steps done by the user: sign-in, stop actions they chose to tap.
```

Never paste secrets or full account numbers into the report.
