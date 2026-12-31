"""Read only the state of the fixed cohort via the authenticated GitHub CLI."""
import json
from pathlib import Path
import subprocess
import sys

COHORT = json.loads(Path(__file__).with_name("cohort.json").read_text())


def state(ref):
    repo, number = ref.split("#")
    result = subprocess.run(
        ["gh", "pr", "view", number, "--repo", repo, "--json", "state", "--jq", ".state"],
        capture_output=True, text=True, timeout=30, check=True,
    )
    return result.stdout.strip()


def check(read=state):
    refs = COHORT["holdout"] + COHORT["repeat"]
    if len(set(refs)) != 5 or len(refs) != 5:
        return 2
    states = []
    for ref in refs:
        try:
            value = read(ref)
        except (OSError, subprocess.SubprocessError):
            value = "UNKNOWN"
        print(ref, value)
        states.append(value)
    if any(v not in {"OPEN", "MERGED", "CLOSED"} for v in states):
        return 2
    return int("OPEN" in states)


if __name__ == "__main__":
    sys.exit(check())
