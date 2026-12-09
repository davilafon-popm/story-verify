# Patterns registry format (v1)

The patterns registry is story-verify's memory: it shows whether the same mistakes keep coming back — from development or from the stories — across stories, sprints and builds. One registry per market, private (`verify.patterns.registry`): a markdown file in the team's folder.

## Columns

| Column | Content |
| --- | --- |
| Code | `P-<market>-NNN`, never reused |
| Pattern | One general sentence, no ticket keys or people: "Texts of bottom sheets are not translated when the app is in English" |
| Owner | `development` · `product-owner` · `environment` |
| Type | A code of `reference/defect-types.md` |
| Applies when | Channel · the situation ("forms with selection sheets") |
| Evidence | Story and criterion per occurrence, build, and QA items if any: "ABC-480 c4 (1.4.2); ABC-410 c7 (1.4.2); QA ABC-512 p3" |
| Occurrences | Number of criteria and QA points that showed it |
| Stories | Number of distinct stories |
| First seen / Last seen | Dates (and builds) |
| Status | `candidate` → `confirmed` → `reported` → `resolved`; `recurring` when it shows up again after `reported` or `resolved`; `rejected` |
| Action | What prevents it: a developer checklist item, a story-audit lesson code (L-…), a knowledge-base rule, or none yet |
| Decision | Date, who decided, and the reason when rejected |

## Lifecycle

1. **Candidate.** A defect type and subject seen in at least `verify.patterns.min_stories` stories (default 2). Search the registry first: an existing row gets the new evidence and counts instead of a new row.
2. **Confirmed.** The Product Owner agrees it is the same mistake.
3. **Reported.** The owner was told: development gets the checklist item; product-owner patterns become a candidate lesson in story-audit's findings registry (`sa-findings`), so the writer reads it next time.
4. **Resolved.** No new occurrence in the stories verified after the report for `verify.patterns.quiet_runs` runs (default 5).
5. **Recurring.** A new occurrence after `reported` or `resolved`: the row keeps its code, its count grows, and the report highlights it. This is the signal that someone keeps making the same mistake.

Only the Product Owner changes `Status` (except the automatic `recurring` flag, which the analysis proposes and the Product Owner confirms). Nothing is sent to anyone by story-verify: reporting a pattern is the Product Owner's action.
