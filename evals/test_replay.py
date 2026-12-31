from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).parent / 'replay-100'


class Replay(unittest.TestCase):
    def test_frozen_plans_and_results(self):
        seals = json.loads((ROOT / 'seal.json').read_text())
        results = json.loads((ROOT / 'metrics.json').read_text())
        sources = json.loads((ROOT / 'sources.json').read_text())
        notes = [line for name in ('first-80.txt', 'last-20.txt')
                 for line in (ROOT / name).read_text().splitlines()]
        self.assertEqual(len(notes), 100)
        self.assertEqual(len({r['repo'].lower() for r in results}), 100)
        self.assertEqual(Counter(r['grade'] for r in results), dict(A=65, P=25, D=10))
        for n, result in enumerate(results, 1):
            data = (ROOT / 'blind' / f'{n:03}.json').read_bytes()
            self.assertEqual(sha256(data).hexdigest(), seals[str(n)])
            plan = json.loads(data)
            self.assertEqual((plan['id'], plan['repo']), (n, result['repo']))
            self.assertEqual(result['grade'], notes[n-1].split('|')[0])
            source = sources[plan['repo'].lower()]
            self.assertEqual(source['number'], plan['number'])
            self.assertLess(plan['edited'] or plan['created'], plan['opened'])
            self.assertLessEqual(plan['opened'], source['merged'])
