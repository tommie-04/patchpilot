**Decision** Prepare a local patch. Check and claim the issue before submission per CONTRIBUTING.md. No issue lookup or posting was done offline.

**PR draft — Reject nonpositive bootstrap counts in the public scorer**

The scorer now exits with argparse status 2 and a clear message for zero or negative counts before reading predictions or writing a report. Help describes the positive count and the unchanged 2,000 default. Added subprocess coverage for both invalid cases.

**Verification** Running unittest discovery for test_scorer_bootstrap.py failed at import because NumPy is unavailable. In an isolated check executing the actual main function extracted via AST, 0 and -3 returned 2 with the new message, non-integer input retained argparse's error, and 1 and the default reached file validation. Full scoring remains unverified.
