# Check a shortlist

The optional helper checks dates, evidence completeness and filters after you read the threads. It does not infer project quality, policy, human identity, claims or skill level from text. Keep source links and write plain-language findings. Without Python, perform the same checks manually.

Run from the installed skill folder with a private temporary JSON array. Set checked to the UTC date of the live checks. Do not update a stale date without rechecking.

```sh
python3 -B scripts/shortlist.py --min-stars 10 --level 2 < candidates.json
```

Read `choices` for ranked repositories and `skipped` for rejection reasons. By default the script returns up to five projects and `shortfall` counts how many are missing from three. Pass `--count N` only for an explicit target, including five. `patch_shortfall` counts missing independent opportunities. Default target is three, or floor(N/2) + 1 for explicit N. In `patch-only` it follows the minimum count, in `mixed` it is zero. A positive value in either field triggers [another search](discovery.md). A valid empty array yields an empty list and a gap. Invalid input exits with status 2 and a diagnostic on stderr. The sampler’s JSON object is not a candidate array.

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

| Field | Meaning |
| --- | --- |
| `level` | 1 beginner, 2 bounded change, 3 specialist. `--level` sets a ceiling only. |
| `fit` | 1–3, higher for a better skills match, feasible first check and responsive project. Exclude unsuitable tasks before scoring. |
| `work` | `available` for a welcome independent patch, `proposal` for discussion, `new-evidence` for a missing case in active work. Reject `claimed` and `overlap`. |
| `policy` | Evaluate the specific action. Only `allowed` passes. Use `unknown` for uncertainty or `blocked` for a prohibition. |
| `verified` | True only after checking eligibility, links, dates, rules, branch and current ownership. |
| `rules` | External HTTPS domains are intentional for project documentation sites. Confirm the project links to that policy. Issue, exchange, external PR and activity URLs must belong to this repository. |
| `experiment` | Concrete input, first check and expected signal. For fixes include the target symbol and proposed regression check. |

Use distinct substantive changes with actual dates. Review task value manually. After filtering, `prefer-patch` ranks independent work first, then fit, then stars. `patch-only` drops all discussion and evidence tasks. `mixed` orders by fit, then independent work, then stars. The same order selects one task per case-insensitive owner/repository pair.
