# Verification record (v2)

One machine-readable record per story and run. Records make runs comparable, keep the evidence index, and let story-audit use what the app actually did when it attributes QA findings.

## Where

`verify.records.location` in the profile:

```
<records>/<market>/<STORY-KEY>/<YYYY-MM-DD>-<run>.json
<records>/<market>/<STORY-KEY>/<YYYY-MM-DD>-<run>/<criterion>-<n>.png   (evidence)
```

Without a location, ask once where to save them. Records and evidence are private.

## Schema

```json
{
  "record_version": 2,
  "story": "ABC-480", "market": "main", "channel": "mobile",
  "epic": "ABC-10", "sprint": "Sprint 27",
  "run": "2026-12-09-1",
  "story_updated": "2026-12-01T15:18:41-06:00",
  "app": {"id": "com.example.app.qa", "version": "1.4.2 (88)", "environment": "qa"},
  "device": {"id": "Pixel_8", "platform": "android", "os": "15", "type": "emulator"},
  "language": "es",
  "plan_approved": true,
  "criteria": [
    {"n": 3, "text": "Given … when … then …",
     "steps": ["open Transfers", "tap Own accounts"],
     "expected": ["title 'Own transfer' is shown"],
     "observed": ["title 'Own transfer' is shown"],
     "result": "fails", "confidence": "high",
     "defect_type": "D-I18N", "owner": "development",
     "subject": "titles of the destination sheet",
     "evidence": ["ABC-480/2026-12-09-1/c3-1.png"],
     "notes": ""}
  ],
  "summary": {"passes": 0, "fails": 1, "partial": 0, "blocked": 0, "not-verifiable": 0, "ambiguous": 0},
  "other_observations": ["…"],
  "stop_actions_reached": ["c7: 'Execute' not tapped"],
  "user_steps": ["sign-in done by the user at 10:42"]
}
```

- `result` uses only the values of `reference/results.md`; `defect_type`, `owner` and `subject` follow `reference/defect-types.md` and are empty for `passes`.
- `epic` and `sprint` (when the tracker has them) let `sv-patterns` tell whether a mistake repeats across features and sprints.
- Version 1 records (without defect type) are still read; they count in results but not in patterns.
- `story_updated` lets a later run tell whether the story changed since this verification.
- `scripts/summarize.py --check <files>` validates records against `reference/schemas/verification-record.schema.json` (shared with story-audit through `scripts/schema_check.py`).
- `scripts/summarize.py` summarizes records, compares runs and groups defects for patterns (`--patterns`).
