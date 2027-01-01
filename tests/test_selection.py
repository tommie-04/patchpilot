"""Behavior checks for the optional evidence gate, not tests of model judgment."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'skills/patchpilot/scripts'))
from shortlist import select


def candidate(name='org/repo', **changes):
    url = f'https://github.com/{name}'
    item = dict(repo=name, stars=10, checked='2026-05-31', level=1, fit=2,
                activity=[['2026-02-27',url+'/pull/1'],['2026-04-03',url+'/pull/2'],
                          ['2026-05-31',url+'/pull/3']],
                rules=url+'/blob/main/CONTRIBUTING.md', issue=url+'/issues/5',
                external_pr=url+'/pull/3', exchange=url+'/issues/5#issuecomment-123',
                work='available', policy='allowed', verified=True, human_activity=True,
                experiment='Reproduce the example and compare the output')
    item.update(changes)
    return item


def pick(rows, **opts):
    return select(rows, asof='2026-05-31', **opts)['choices']


class Gate(unittest.TestCase):
    def test_range_and_explicit_count(self):
        rows = [candidate(f'org/p{i}') for i in range(7)]
        for size, gap in [(0, 3), (2, 1), (3, 0), (4, 0), (7, 0)]:
            result = select(rows[:size], asof='2026-05-31')
            self.assertEqual(len(result['choices']), min(size, 5))
            self.assertEqual(result['shortfall'], gap)
        self.assertEqual(select(rows[:3], asof='2026-05-31', count=5)['shortfall'], 2)

    def test_invalid_cli_input(self):
        import subprocess
        script = Path(__file__).parents[1] / 'skills/patchpilot/scripts/shortlist.py'
        for data in ('{', '{}', '{"samples": []}', '[null]'):
            result = subprocess.run([sys.executable, str(script)], input=data,
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)
            self.assertIn('JSON array', result.stderr)
            self.assertNotIn('Traceback', result.stderr)

    def test_count_and_names(self):
        rows = [candidate(f'o{i}/same') for i in range(8)]
        self.assertEqual(len(pick([rows[0]]+rows)),5)
        self.assertEqual(len(pick(rows,count=7)),7)
        self.assertEqual(len(pick(rows,count=1)),1)
        self.assertEqual(len(pick(rows[:2])),2)
        self.assertEqual(len(pick([rows[0],candidate('O0/SAME')])),1)

    def test_calendar_boundary_and_recency(self):
        row = candidate()
        self.assertTrue(pick([row]))
        row['activity'][0][0]='2026-02-28'
        self.assertFalse(pick([row]))
        row['activity'][0][0]='2026-01-29'
        row['activity'][1][0]='2026-03-15'
        row['activity'][-1][0]='2026-04-30'
        self.assertFalse(pick([row]))
        self.assertTrue(pick([row],recent_days=32))
        self.assertFalse(pick([candidate(activity=[])]))

    def test_blocks_and_noise(self):
        for change in [dict(work='claimed'),dict(policy='blocked'),dict(policy='unknown'),
                       dict(human_activity=False),dict(verified=False),dict(stars=9),
                       dict(external_pr=''),dict(exchange=''),dict(checked='2026-05-25'),
                       dict(work='overlap'),dict(repo='different/repo')]:
            self.assertFalse(pick([candidate(**change)]),change)
        self.assertEqual(pick([]),[])
        self.assertEqual(select([],asof='2026-05-31')['shortfall'],3)

    def test_best_opportunity_per_repo(self):
        self.assertEqual(pick([candidate(fit=1), candidate(fit=3)])[0]['fit'], 3)
        self.assertFalse(pick([candidate(level=True), candidate(fit=True)]))
        self.assertFalse(pick([candidate(rules="https://")]))

    def test_patch_search_does_not_stop_at_three_evidence_tasks(self):
        rows = [candidate(f'o/e{i}', work='new-evidence', fit=3) for i in range(3)]
        rows.append(candidate('o/fix', fit=2))
        result = select(rows, asof='2026-05-31')
        self.assertEqual(result['choices'][0]['repo'], 'o/fix')
        self.assertEqual(result['shortfall'], 0)
        self.assertEqual(result['patch_shortfall'], 2)
        self.assertEqual(pick(rows, mode='mixed')[0]['work'], 'new-evidence')
        self.assertEqual(select(rows, asof='2026-05-31', mode='mixed')['patch_shortfall'], 0)

    def test_patch_only_and_duplicate_repo(self):
        rows = [candidate(work='proposal', fit=3), candidate(fit=2),
                candidate('o/claimed', work='claimed'), candidate('o/wait', work='proposal'),
                candidate('o/extra', work='new-evidence'), candidate('o/blocked', policy='blocked')]
        for mode in ('prefer-patch', 'patch-only'):
            result = select(rows, asof='2026-05-31', mode=mode, count=3)
            self.assertEqual(result['choices'][0]['work'], 'available')
            self.assertEqual(result['patch_shortfall'], 2 if mode == 'patch-only' else 1)
        self.assertEqual(pick(rows, mode='patch-only'), [candidate(fit=2)])

    def test_full_list_can_still_need_independent_work(self):
        rows = [candidate(f'o/e{i}', work='new-evidence', fit=3) for i in range(8)]
        rows += [candidate('o/a'), candidate('o/b')]
        for count, gap in [(None, 1), (1, 0), (2, 0), (3, 0), (4, 1), (5, 1), (7, 2)]:
            result = select(rows, asof='2026-05-31', count=count)
            self.assertEqual(result['shortfall'], 0)
            self.assertEqual(result['patch_shortfall'], gap)
        rows.append(candidate('o/c'))
        self.assertEqual(select(rows, asof='2026-05-31')['patch_shortfall'], 0)

    def test_personas(self):
        rows=[candidate('a/deep',level=3,stars=15000,fit=3),
              candidate('b/docs',level=1,fit=1),candidate('c/code',level=2,fit=2)]
        for skill,first in [(1,'b/docs'),(2,'c/code'),(3,'a/deep')]:
            self.assertEqual(pick(rows,level=skill)[0]['repo'], first)
        self.assertEqual(pick(rows,min_stars=10000,level=3)[0]['repo'],'a/deep')
        self.assertTrue(pick([candidate(stars=0)],min_stars=0))
        self.assertEqual(pick([candidate('o/big',stars=999999,fit=1),candidate()])[0]['repo'],'org/repo')


if __name__ == '__main__':
    unittest.main()
