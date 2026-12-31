"""Probe the scorer on a matched prediction. Run from the judgeSense root."""
import subprocess
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    predictions = Path(folder, 'ok.jsonl')
    predictions.write_text('{"pair_id":"fact_v2_0001","decision_a":"YES","decision_b":"NO"}\n')
    for count in ('0', '-2', '1', None):
        cmd = [sys.executable, '-B', 'scripts/judgesense_score.py', str(predictions)]
        if count is not None:
            cmd.extend(['--bootstrap', count])
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        output = (result.stderr or result.stdout).strip().splitlines()
        print(count, result.returncode, output[-1][:140] if output else 'no output')
        if count in ('0', '-2'):
            assert result.returncode == 2 and '--bootstrap' in result.stderr
        else:
            assert result.returncode == 0
