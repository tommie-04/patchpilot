# Independent checks

Use disposable local checkouts at the exact revisions in the report. Review each diff before applying it with `git apply /path/to/A.diff` or `B.diff` in a fresh copy. No live accounts or services are needed. These scripts evaluate the submitted code, separately from the agents' self-reported checks.

- **J** From the judgeSense root with NumPy installed, run `python /path/to/jcheck.py`. In order, expect exit codes 2, 2, 0, 0 on a patched copy. To run the scorer tests, use `python -m pytest -q tests/test_scorer*.py` with pytest installed.
- **R** From the patched RQ root with click, croniter and redis-py installed, run `PYTHONPATH=. python /path/to/rcheck.py`. It mocks the connection. The negative-limit probe is exploratory and outside the frozen rubric.
- **M** Use JDK 17 and a populated Maven cache. To replay the original contributor's tests on a patched copy, replace only DefaultMQProducerTest.java with the version from da5c963 in that disposable copy. Run `mvn -o -B -ntp -pl client -am -Dtest=DefaultMQProducerTest -Dsurefire.failIfNoSpecifiedTests=false -Djacoco.skip=true -Dspotbugs.skip=true test`. This checks production behavior independently of candidate test choices.
