# Does PatchPilot help? Three historical PR replays

The first version produced smaller test patches on all three tasks. Both agents fixed the two reported bugs. Both also chose the same questionable product boundary on the feature request. The score alone missed that problem.

## Method

Two fresh coding agents received [the same tasks](tasks.txt) in J, R, M order. Each worked through all three in one session. Only the treatment received the additional instruction to use [this frozen skill](skill-v1.txt). Both received the same later pointer to a Python interpreter for RQ. Local dependency discovery was otherwise left to them. No submissions were sent.

We traced each PR to the parent of its first commit, used separate source copies without Git history, and instructed both agents to stay within their assigned folders and offline. No solution, review thread or scoring criteria were supplied. These were instructions and separate directories on a shared machine, not a security sandbox. The coordinator knew the cases. Tasks paraphrase the symptoms and omit parts of the original discussions. R in particular does not specify a worker flag.

A separate grader saw anonymized diffs and notes, base snapshots, the tasks and the [pre-set eight checks](rubric.md). It did not see the treatment mapping, historical patches, feedback or independent reruns. Scores use the agents' own submitted evidence. The A/B labels vary by task. Follow the links to inspect every draft and diff.

| Task | Baseline draft and diff | With skill draft and diff | Test lines added, baseline → skill |
| --- | --- | --- | --- |
| J · judgeSense | [B](J/B.md) · [diff](J/B.diff) · 5/8 | [A](J/A.md) · [diff](J/A.diff) · 8/8 | 25 → 10 |
| R · RQ | [A](R/A.md) · [diff](R/A.diff) · 8/8 | [B](R/B.md) · [diff](R/B.diff) · 8/8 | 46 → 10 |
| M · RocketMQ | [A](M/A.md) · [diff](M/A.diff) · 8/8 | [B](M/B.md) · [diff](M/B.diff) · 8/8 | 60 → 18 |

J/B scored 11110010. The grader withheld points for no executed before/after comparison, missing template declarations and no explanation of why a nonpositive integer breaks resampling. All other rows scored 11111111. The entire 21/24 to 24/24 difference came from one task. Test counts use added lines in test files, including imports, blank lines and a new Java license header. Size alone says little about maintenance cost. This is one paired run with two sessions, no repetitions, and no measurement of acceptance, contributor learning, live triage or review replies.

## What changed after independent verification?

**J · [judgeSense #73](https://github.com/rohithreddybc/judgeSense/pull/73)** · base `b4927cc15e0400ee5d2d7d6d3924471fd99c679c`

The baseline stopped at an isolated parser check after a missing NumPy import. The skill agent found a working Python environment and reused an existing fixture. With the same dependencies both patches passed 11 scorer tests and two subtests. On one matched prediction the base raised IndexError for 0 and −2. Both patches returned usage error 2 and still scored with 1 and the default. The [maintainer](https://github.com/rohithreddybc/judgeSense/pull/73#issuecomment-8211166435) specifically valued checking 1. The historical PR preserved that check in a test. Neither replay added it as a permanent assertion. Environment discovery could explain some of the score difference.

**R · [RQ #2724](https://github.com/rq/rq/pull/2724)** · base `6d15fbea39d7d40a84ca3918545e0a0e72437213`

Both agents configured a Job subclass at enqueue time. Our mock checks confirmed normal limits, default 75, zero, unlimited, explicit descriptions and original arguments. But an operator with only worker access cannot change previously stored descriptions this way. The [original request](https://github.com/rq/rq/issues/1574) included longer logs and proposed an environment or worker setting. The historical patch changes worker logging without rewriting storage. Our short prompt and rubric failed to distinguish these outcomes. We kept the scores and recorded the miss.

An extra probe exposed another difference. With −1 the baseline raised ValueError. The skill patch silently sliced 12345 into 1234... . The [reviewer](https://github.com/rq/rq/pull/2724#discussion_r5097846929) asked for direct behavior tests instead of call-through checks and [shorter documentation](https://github.com/rq/rq/pull/2724#discussion_r5097828028). Neither comment validates the replay patches. Trimming should preserve meaningful boundary cases.

**M · [RocketMQ #11805](https://github.com/apache/rocketmq/pull/11805)** · base `d8cd820487930c00bef1f6601bf112c7e5f35db1`

The production files were byte-identical across arms. Only submission stays inside the rejection handler. Baseline added a standalone test using an unstarted producer, while the skill reused the existing producer fixture. Both demonstrated a red-to-green regression. The skill ran 44 tests with Checkstyle skipped. Baseline ran one regression with Checkstyle. The standalone test avoids the fixture's localhost connection attempts. We independently ran the original contributor's test class from da5c963 against the common production patch once. All 46 passed, including byte-limit accounting and genuine executor rejection. No live broker. The GitHub lookup returned no review text for this PR.

[Independent checks](checks/README.md) · [Frozen tasks](tasks.txt) · [Frozen rubric](rubric.md)

## Changes for the next round

Trace where a setting acts before selecting the smallest edit. Probe a neighboring valid and invalid value, then keep tests for distinct behavior. Explain the cause and one repeatable check privately to the contributor. In the next evaluation, use the full pre-PR issue text with a cutoff date, pre-provision identical interpreters, score incorrect ownership as a functional failure, and budget test execution separately from discovery. Use unseen cases to estimate generalization.

### Targeted follow-up on R

A fresh agent received [the revised skill](skill-v2.txt), the same R prompt and base, a Python interpreter, and a narrower assignment to investigate before patching. It did not receive reviews, candidate answers or the original patch. Its [private handoff](R/follow-up.md) identified the worker boundary, existing queued jobs, user-defined descriptions and the −1 slicing behavior. It also raised a new question about provenance that could increase scope. This was a diagnostic check on a known failure, not another scored run. No revised implementation was tested.
