"""Exercise evidence filters without contacting GitHub."""
import importlib.util
from pathlib import Path
import unittest

path = Path(__file__).resolve().parents[1] / 'skills/patchpilot/scripts/discover.py'
spec = importlib.util.spec_from_file_location('discovery', path)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def person(login):
    return dict(login=login, __typename='User')


def project():
    pr = dict(author=person('dev'), mergedBy=person('maintainer'), mergedAt='2026-03-01',
              authorAssociation='CONTRIBUTOR', title='Improve retrieval', url='p',
              reviews=dict(nodes=[]))
    issue = dict(author=person('user'), updatedAt='2026-03-01', title='Repro', url='i',
                 labels=dict(nodes=[]), assignees=dict(nodes=[dict(login='taken')]),
                 comments=dict(totalCount=1, nodes=[dict(author=person('maintainer'), authorAssociation='MEMBER',
                                           createdAt='2026-03-01', url='c')]),
                 timelineItems=dict(nodes=[dict(source=dict(url='active', state='OPEN')),
                                           dict(source=dict(url='old', state='CLOSED'))]))
    return dict(isPrivate=False, isArchived=False, isDisabled=False, isFork=False,
                nameWithOwner='a/b', stargazerCount=0, description='RAG', defaultBranchRef=dict(name='main'),
                issues=dict(nodes=[issue]), pullRequests=dict(nodes=[pr]))


class Signals(unittest.TestCase):
    def test_exclusions(self):
        for flag in ('isPrivate', 'isArchived', 'isDisabled', 'isFork'):
            self.assertIsNone(mod.summarize(dict(project(), **{flag: True}), '2026-01'))

    def test_star_minimum(self):
        for count in (999, 1000, 1001):
            repo = dict(project(), stargazerCount=count)
            item = mod.summarize(repo, '2026-01', 1000)
            self.assertEqual(item is not None, count >= 1000)
            if item:
                self.assertEqual(item['stars'], count)
        self.assertIsNone(mod.summarize(dict(project(), isArchived=True, stargazerCount=999999), '2026-01', 1000))

    def test_stars_do_not_replace_maintenance_evidence(self):
        sample = mod.summarize(project(), '2026-01')
        popular = mod.summarize(dict(project(), stargazerCount=999999), '2026-01')
        self.assertEqual(sample['stars'], 0)
        self.assertEqual(popular['stars'], 999999)
        self.assertEqual(sample['merges'], popular['merges'])
        self.assertEqual(sample['issues'], popular['issues'])
        self.assertEqual(len(sample['merges']), 1)
        issue = sample['issues'][0]
        self.assertEqual(issue['related_open_prs'], ['active'])
        self.assertEqual(issue['assigned'], ['taken'])
        self.assertEqual(issue['responses'][0]['by'], 'maintainer')

    def test_unassigned_discussion_without_maintainer(self):
        repo = project()
        issue = repo['issues']['nodes'][0]
        issue['assignees']['nodes'] = []
        issue['timelineItems']['nodes'] = []
        issue['comments']['nodes'][0]['authorAssociation'] = 'NONE'
        issue['comments']['totalCount'] = 12
        item = mod.summarize(repo, '2026-01')['issues'][0]
        self.assertFalse(item['responses'] or item['assigned'] or item['related_open_prs'])
        self.assertEqual(item['comment_count'], 12)
        self.assertEqual(item['latest_human_comment'], 'c')
        issue['comments']['nodes'][0]['author'] = dict(__typename='Bot', login='ci')
        self.assertIsNone(mod.summarize(repo, '2026-01')['issues'][0]['latest_human_comment'])

    def test_noise(self):
        for actor in (person('dev'), person('ci-bot'), dict(__typename='Bot', login='ci'), None):
            repo = project()
            repo['pullRequests']['nodes'][0]['mergedBy'] = actor
            self.assertFalse(mod.summarize(repo, '2026-01')['merges'])
        for actor in (person('user'), person('ci-bot'), None):
            repo = project()
            repo['issues']['nodes'][0]['comments']['nodes'][0]['author'] = actor
            self.assertFalse(mod.summarize(repo, '2026-01')['issues'][0]['responses'])

    def test_stale(self):
        sample = mod.summarize(project(), '2026-04')
        self.assertFalse(sample['merges'] or sample['issues'])


if __name__ == '__main__':
    unittest.main()
