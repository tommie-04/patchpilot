# Check a shortlist

The optional helper checks dates, evidence completeness and filters after you read the threads. It does not infer project quality, policy, human identity, claims or skill level from text. Keep source links and write plain-language findings. Without Python, perform the same checks manually.

Run from the installed skill folder with a private temporary JSON array. Set checked to the UTC date of the live checks. Do not update a stale date without rechecking.

```sh
python3 -B scripts/shortlist.py --count 5 --min-stars 10 --level 2 < candidates.json
```

The script treats count as a cap and reports shortfall relative to that cap. For the default 3–5 range, use 5 as the cap and compute the user-facing gap as `max(0, 3 - len(choices))`. Three or four results meet the default. For an explicit count, pass it with `--count` and use the script’s shortfall. Follow the [expansion steps](discovery.md) before reporting a shortage.

Each object uses the following shape. This is a fictional historical example; for a live shortlist use newly verified dates and links. Use the [discovery gates](discovery.md) and apply user overrides supported by the script.

```json
[{
  "repo": "owner/example", "stars": 42, "checked": "2026-05-31",
  "level": 1, "fit": 3, "work": "available", "policy": "allowed",
  "verified": true, "human_activity": true,
  "rules": "https://github.com/owner/example/blob/main/CONTRIBUTING.md",
  "issue": "https://github.com/owner/example/issues/9",
  "exchange": "https://github.com/owner/example/issues/9#issuecomment-123",
  "external_pr": "https://github.com/owner/example/pull/8",
  "activity": [
    ["2026-01-05","https://github.com/owner/example/pull/1"],
    ["2026-03-08","https://github.com/owner/example/pull/4"],
    ["2026-05-16","https://github.com/owner/example/pull/8"]
  ],
  "experiment": "Run the documented example and check the generated path."
}]
```

Set level to 1 for a beginner-friendly check, 2 for a bounded engineering change or 3 for specialist work. Choose the user's highest comfortable level with --level. Fit is 1–3 based on skill match, reachable first step and project responsiveness. Higher is better. The script filters by the user's chosen maximum difficulty, then ranks by fit, availability of direct work and stars, in that order. The agent still assesses task value and verifies the evidence. Work can be available, proposal, or new-evidence when there is a verified gap in existing work. Use claimed or overlap to reject duplicates. Policy applies to the specific action. Mark uncertain cases unknown. Mark verified only after checking eligibility, links, dates, policy and current overlap. Use actual merged dates and distinct substantive changes. Exclude suspected manipulation. A successful helper run cannot replace human inspection.
