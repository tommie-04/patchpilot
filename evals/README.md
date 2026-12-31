# Evaluating PatchPilot

| Area | Evidence |
| --- | --- |
| Discovery | [Field notes](field) on real repositories outside the replay cohort |
| Contribution quality | [First paired replay](run-01/README.md) with six patches and an independent assessment |
| Pending replay | [Frozen protocol](next/README.md) with three unseen tasks and two regressions |
| Review and triage | [Practice cases](scenarios.md) for duplicate work, restraint and communication |

Run offline checks from the repository root.

```sh
python3 -B evals/check_candidate.py
python3 -B -m unittest discover -s evals
```

## Field checks

Rotate technologies and search routes. Exclude the pending cohort and tracked personal contributions. Record the date, question, sample scope, specific public evidence and what a contributor should do differently. Keep raw API payloads, credentials, personal details and upstream checkouts out of Git.

Read the entire issue before suggesting ownership. Check the target branch, previous attempts, human review, and the current contributor policy. When possible verify one small claim in a disposable workspace. Never post to upstream during a trial. Describe missing evidence and false positives. A small sample does not establish a success rate.

Change the skill only for a concrete failure or repeatable improvement. Add a regression check and rerun both commands. Keep field notes out of installed skills and preserve old comparison inputs. Never amend the frozen replay to flatter a later version. Historical evidence uses the recorded revision and does not establish a later version's success rate. The repo is public, but new raw results or held-out answers stay private; review redistribution rights before publication. See [third-party notices](../THIRD_PARTY_NOTICES.md).

[100 个仓库的方案与合并结果复盘](replay-100/README.md)（开发研究）

[RC3 安装、线上发现与本地复现](field/2026-12-31-rc3.md)
