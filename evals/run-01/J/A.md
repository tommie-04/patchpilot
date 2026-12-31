Local patch for main. Before submission, check issue availability and claim or open the issue per CONTRIBUTING.md. Live status and CI were unavailable offline. The contributor must review the code and attestations.

## PR draft — Reject nonpositive bootstrap counts in the scoring CLI

**What does this change?**

The CLI accepted any integer, so zero and negative counts reached scoring with no resamples. Report an argparse usage error before reading predictions or creating a report. The default remains 2,000.

**How did you check it?**

Ran `python3.14 -m unittest discover -s tests -p test_scorer_empty_results.py`. Both new subcases failed on the base (exit 1) and all five tests passed after the fix. A direct CLI check with one matched prediction succeeded with the default and 1, and exited 2 for 0, -1 and abc. The full suite was unavailable because the scoring environment lacked pytest and SciPy.

**University and company (optional, shown in CONTRIBUTORS.md):**

- [ ] I have the right to submit this. Code is under the MIT License and results are under CC BY 4.0.
- [ ] I agree that my GitHub name and any affiliation I enter are shown publicly. To be removed from the current pages, I can open an issue or email rohithreddybc@gmail.com. Git history and copies may remain.
