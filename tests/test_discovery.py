"""Exercise evidence filters without contacting GitHub."""
import importlib.util
import json
import subprocess
import sys
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import unittest
from unittest.mock import patch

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
    def test_search_pagination_and_failure(self):
        def page(name, cursor):
            return {'search': {'nodes': [dict(nameWithOwner=name, isPrivate=False,
                       isArchived=False,isFork=False)], 'pageInfo': {'endCursor':cursor,'hasNextPage':bool(cursor)}}}
        with patch.object(mod, 'query', side_effect=[page('a/lib','C'),page('b/lib',None)]) as call:
            self.assertEqual(mod.search_names("RAG",2), ['a/lib','b/lib'])
            self.assertEqual(call.call_args.kwargs['cursor'],'C')
        with patch.object(mod,'query',side_effect=RuntimeError('offline')):
            with self.assertRaises(RuntimeError):
                mod.search_names('RAG',2)

    def test_authorship_even_without_assignment(self):
        repo = project()
        i = repo['issues']['nodes'][0]
        i.update(assignees=dict(nodes=[]), timelineItems=dict(nodes=[]), comments=dict(totalCount=0, nodes=[]))
        for text in ("I'd be happy to submit a small documentation PR", "I’d be happy to work on this once ready", "Would you accept a PR for this?", "我打算提一个 PR"):
            i['bodyText'] = text
            self.assertEqual(mod.summarize(repo, '2026-01')['issues'][0]['possible_claims'], ['i'])
        i['bodyText'] = 'I would like to see a fix'
        i['comments'] = dict(totalCount=1, nodes=[dict(bodyText="I'd like to take this on",
                        author=person("dev"), authorAssociation="NONE", url="comment")])
        self.assertEqual(mod.summarize(repo, '2026-01')['issues'][0]['possible_claims'], ['comment'])

    def test_existing_patch_and_volunteer_hints(self):
        repo = project()
        issue = repo['issues']['nodes'][0]
        examples = [
            ("I have the patch ready.", True),
            ("I’ve already fixed this locally.", True),
            ("I can contribute a focused fix.", True),
            ("I'd be interested in implementing this.", True),
            ("I have a question about this patch.", False),
            ("I don't have a fix.", False),
            ("I would like to see a patch.", False),
            ("I can reproduce this.", False),
        ]
        for body, expected in examples:
            with self.subTest(body=body):
                issue['bodyText'] = body
                hints = mod.summarize(repo, '2026-01')['issues'][0]['possible_claims']
                self.assertEqual(bool(hints), expected)

    def test_exclusions(self):
        for flag in ('isPrivate', 'isArchived', 'isDisabled', 'isFork', 'mirrorUrl'):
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


    def test_reports_skipped_repositories_and_query_errors(self):

        cases = {
            'ok': dict(project(), nameWithOwner='a/ok', stargazerCount=10),
            'fork': dict(project(), isFork=True),
            'archive': dict(project(), isArchived=True),
            'private': dict(project(), isPrivate=True),
            'disabled': dict(project(), isDisabled=True),
            'mirror': dict(project(), mirrorUrl='https://example.com/mirror'),
            'small': dict(project(), stargazerCount=9),
            'missing': None,
        }

        def sample(document, **variables):
            return {'repository': cases[variables['name']], 'merges': {'nodes': []}}

        args = ['discover.py', '--limit', '8']
        for slug in cases:
            args.extend(['--repo', 'a/' + slug])
        output = StringIO()
        with patch('shutil.which', return_value='/path/gh'), patch.object(sys, 'argv', args), \
                patch.object(mod, 'query', side_effect=sample), redirect_stdout(output):
            self.assertEqual(mod.main(), 0)
        data = json.loads(output.getvalue())
        self.assertEqual([x['repo'] for x in data['samples']], ['a/ok'])
        self.assertEqual(data['attempted'], 8)
        skipped = dict(data['skipped'])
        self.assertEqual(set(skipped), set('a/' + name for name in cases if name not in ('ok', 'missing')))
        self.assertEqual(skipped['a/fork'], 'fork')
        self.assertEqual(skipped['a/archive'], 'archived repository')
        self.assertIn('9 < 10', skipped['a/small'])
        self.assertEqual([x[0] for x in data['errors']], ['a/missing'])

    def test_search_returned_filter_is_visible(self):

        page = {'search': {'nodes': [
            dict(nameWithOwner='a/ok', isPrivate=False, isArchived=False, isFork=False),
            dict(nameWithOwner='a/fork', isPrivate=False, isArchived=False, isFork=True),
        ], 'pageInfo': {'hasNextPage': False, 'endCursor': None}}}
        replies = [page, {'repository': dict(project(), nameWithOwner='a/ok', stargazerCount=10), 'merges': {'nodes': []}},
                   {'repository': dict(project(), isFork=True)}]
        out = StringIO()
        args = ['discover.py', '--query', 'RAG', '--limit', '2']
        with patch('shutil.which', return_value='/path/gh'), patch.object(sys, 'argv', args), \
                patch.object(mod, 'query', side_effect=replies), redirect_stdout(out):
            self.assertEqual(mod.main(), 0)
        self.assertEqual(json.loads(out.getvalue())['skipped'], [['a/fork', 'fork']])

    def test_expand_without_resampling(self):
        args = ['discover.py', '--query', 'RAG', '--exclude-repo', 'A/old', '--limit', '1']
        repo = dict(project(), nameWithOwner='a/new', stargazerCount=10)
        with patch('shutil.which', return_value='gh'), patch.object(sys, 'argv', args), \
                patch.object(mod, 'search_names', return_value=['a/old', 'a/new']), \
                patch.object(mod, 'query', return_value={'repository': repo, 'merges': {'nodes': []}}) as request, \
                redirect_stdout(StringIO()) as out:
            self.assertEqual(mod.main(), 0)
        request.assert_called_once()
        data = json.loads(out.getvalue())
        self.assertEqual(request.call_args.kwargs['merged'],
                         'repo:a/new is:public is:pr is:merged merged:>=' + data['since'][:10] + ' sort:created-desc')
        self.assertIn('search(query:$merged', mod.SAMPLE)
        self.assertEqual(data['samples'][0]['merges'], [])
        self.assertEqual(json.loads(out.getvalue())['attempted'], 1)

    def test_early_claim_and_comment_gap(self):
        repo = project()
        issue = repo['issues']['nodes'][0]
        last = issue['comments']['nodes'][0]
        early = dict(last, url='early', bodyText='I have a patch ready')
        issue['opening'] = dict(nodes=[early, last])
        issue['comments']['totalCount'] = 21
        result = mod.summarize(repo, '2000-01-01')['issues'][0]
        self.assertIn('early', result['possible_claims'])
        self.assertTrue(result['comments_truncated'])
        self.assertEqual(len(result['responses']), 2)

    def test_missing_gh_message(self):
        with patch('shutil.which', return_value=None), patch.object(sys, 'argv', ['discover.py', '--repo', 'a/b']), patch.object(mod, 'query') as query:
            with self.assertRaisesRegex(RuntimeError, 'Install.*gh auth login'):
                mod.main()
            query.assert_not_called()

    def test_auth_error_stops_sampling_with_actionable_message(self):
        proc = subprocess.CompletedProcess(['gh'], 1, '', 'To get started with GitHub CLI, please run:  gh auth login')
        args = ['discover.py', '--repo', 'a/b', '--repo', 'c/d']
        with patch('shutil.which', return_value='/path/gh'), patch.object(sys, 'argv', args), \
                patch.object(mod.subprocess, 'run', return_value=proc) as run:
            with self.assertRaisesRegex(RuntimeError, 'Run gh auth login'):
                mod.main()
            run.assert_called_once()

if __name__ == '__main__':
    unittest.main()
