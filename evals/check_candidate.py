"""Offline release checks. Run from any directory with python3 -B."""
from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
import importlib.util
import os
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills' / 'patchpilot'
NEXT = ROOT / 'evals' / 'next'


def snapshot(folder):
    return {str(f.relative_to(folder)): sha256(f.read_bytes()).hexdigest()
            for f in folder.rglob('*') if f.is_file()}


def install_tests():
    with tempfile.TemporaryDirectory(prefix='pilot test ') as temp:
        env = dict(os.environ, HOME=temp, CODEX_HOME=temp+'/.codex',
                   CLAUDE_CONFIG_DIR=temp+'/.claude')
        for agent in ('codex', 'claude'):
            cmd = ['sh', str(ROOT / 'install.sh'), agent]
            dst = Path(temp, '.'+agent, 'skills', 'patchpilot')
            for _ in range(2):
                subprocess.run(cmd, cwd=temp, env=env, check=True, capture_output=True)
                assert snapshot(dst) == snapshot(SKILL)
            (dst / 'SKILL.md').write_text('personal edit')
            assert subprocess.run(cmd, env=env, capture_output=True).returncode == 1
            assert (dst / 'SKILL.md').read_text() == 'personal edit'
        assert subprocess.run(['sh', str(ROOT/'install.sh'), 'unknown'], env=env,
                              capture_output=True).returncode == 2


def status_tests():
    spec = importlib.util.spec_from_file_location('cohort_status', NEXT / 'status.py')
    status = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(status)
    with redirect_stdout(StringIO()):
        assert status.check(lambda _: 'MERGED') == 0
        for ref in status.COHORT['holdout'] + status.COHORT['repeat']:
            for state, code in [('OPEN', 1), ('CLOSED', 0), ('', 2), ('UNREACHABLE', 2)]:
                assert status.check(lambda x: state if x == ref else 'MERGED') == code
        def unavailable(_):
            raise OSError()
        assert status.check(unavailable) == 2


if __name__ == '__main__':
    assert __debug__, 'Run without optimization'
    for file in ROOT.rglob('*.md'):
        for link in re.findall(r'\]\(([^)]+)\)', file.read_text()):
            if not link.startswith(('https://', 'http://', '#')):
                assert (file.parent / link.split('#')[0]).exists(), (file, link)
    install_tests()
    status_tests()
    print('Local links, installation, overwrite protection and state checks passed.')
