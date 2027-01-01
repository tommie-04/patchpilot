"""Sample public GitHub activity with gh. No external Python dependencies."""
import argparse
import datetime as dt
import json
import re
import shutil
import subprocess
import sys

SEARCH = """query($q:String!, $cursor:String){ search(query:$q,type:REPOSITORY,first:12,after:$cursor){
 pageInfo{hasNextPage endCursor}
 nodes{... on Repository{nameWithOwner}}}}"""
SAMPLE = """query($owner:String!, $name:String!, $merged:String!){
 repository(owner:$owner,name:$name){
 nameWithOwner stargazerCount description url isPrivate isArchived isDisabled isFork mirrorUrl defaultBranchRef{name}
 issues(first:20,states:OPEN,orderBy:{field:UPDATED_AT,direction:DESC}){nodes{
 title url bodyText updatedAt author{__typename login} assignees(first:3){nodes{login}}
 opening:comments(first:8){nodes{url bodyText createdAt authorAssociation author{__typename login}}}
 labels(first:6){nodes{name}} comments(last:8){totalCount nodes{url bodyText createdAt authorAssociation author{__typename login}}}
 timelineItems(last:6,itemTypes:[CROSS_REFERENCED_EVENT]){nodes{... on CrossReferencedEvent{
 source{... on PullRequest{url state}}}}}
 }}
 }
 merges:search(query:$merged,type:ISSUE,first:32){nodes{... on PullRequest{
 title url mergedAt authorAssociation author{__typename login} mergedBy{__typename login}
 reviews(last:4){nodes{author{__typename login} state url}}
 }}
 }}"""


class AuthenticationError(RuntimeError):
    pass


def query(document, **variables):
    cmd = ['gh', 'api', 'graphql', '-f', 'query=' + document]
    for key, value in variables.items():
        cmd.extend(['-f', key + '=' + value])
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=40)
    if proc.returncode:
        message = proc.stderr.strip()
        if re.search(r'gh auth login|HTTP 401|bad credentials|not logged in|set.+GH_TOKEN', message, re.I):
            raise AuthenticationError('GitHub CLI authentication required. Run gh auth login or configure GH_TOKEN.')
        raise RuntimeError(message[:240] or 'GitHub query failed')
    obj = json.loads(proc.stdout)
    if obj.get('errors'):
        raise RuntimeError('Incomplete GitHub response')
    return obj['data']


def human(actor):
    if actor and actor['__typename'] == 'User' and not re.search(
            r'(-bot|\[bot\]|^renovate|^dependabot|^github-actions)$', actor['login'], re.I):
        return actor['login']


# Highlight places to read. Absence of a match never clears an issue.
CLAIM = re.compile(
    r"\bi(?:['’]d| would|['’]ll| will| am|['’]m| can| plan to)?\s+"
    r"(?:(?:be )?(?:happy to |interested in )|like to )?"
    r"(?:work(?:ing)? on|take (?:this|it)|submit|implement(?:ing)?|open a (?:pr|pull request)|prototype|fix this)"
    r"|\bi(?: have|['’]ve) (?:already )?(?:(?:a|the) (?:small )?(?:patch|fix)|implemented|fixed this locally)\b"
    r"|\bi can contribute (?:a |an )?(?:\w+ ){0,2}(?:fix|patch|pr)\b"
    r"|\b(?:my fix|would you accept a (?:pr|pull request))\b"
    r"|我(?:来|想|打算|准备|正在|愿意)(?:接|做|修|处理|提|实现|尝试)|/assign(?:-me| me)?\b", re.I)


def exclusion_reason(repo, min_stars):
    if not repo:
        return 'repository unavailable'
    if repo.get('mirrorUrl'):
        return 'mirror'
    for flag, reason in (('isPrivate', 'private repository'), ('isArchived', 'archived repository'),
                         ('isDisabled', 'disabled repository'), ('isFork', 'fork')):
        if repo[flag]:
            return reason
    if repo['stargazerCount'] < min_stars:
        return f"below star minimum ({repo['stargazerCount']} < {min_stars})"
    return None


def summarize(repo, since, min_stars=0):
    if exclusion_reason(repo, min_stars):
        return None
    merged, issues = [], []
    for pr in repo['pullRequests']['nodes']:
        author, merger = human(pr['author']), human(pr['mergedBy'])
        if not author or not merger or author == merger or not pr['mergedAt'] or pr['mergedAt'] < since:
            continue
        if re.match(r'^(build|chore)?\(?deps|^bump ', pr['title'], re.I):
            continue
        merged.append(dict(title=pr['title'], url=pr['url'], date=pr['mergedAt'],
                           author=author, merger=merger, association=pr['authorAssociation'],
                           reviews=[r['url'] for r in pr['reviews']['nodes']
                                    if human(r['author']) not in (None, author)]))
    for issue in repo['issues']['nodes']:
        author = human(issue['author'])
        if not author or issue['updatedAt'] < since:
            continue
        comments = issue['comments']
        # Deduplicate overlapping first/last pages in chronological order.
        pages = issue.get('opening', {}).get('nodes', []) + comments['nodes']
        thread = list({c['url']: c for c in pages}.values())
        # Claims can come from ordinary contributors even when nobody is assigned.
        discussion = [c['url'] for c in thread if human(c['author'])]
        claims = [c['url'] for c in [issue] + thread
                  if human(c['author']) and CLAIM.search(c.get('bodyText') or '')]
        responses = [dict(by=human(c['author']), url=c['url'], date=c['createdAt'])
                     for c in thread
                     if c['authorAssociation'] in ('OWNER','MEMBER','COLLABORATOR')
                     and human(c['author']) not in (None, author) and c['createdAt'] >= since]
        refs = [e['source']['url'] for e in issue['timelineItems']['nodes']
                if e and (e.get('source') or {}).get('state') == 'OPEN']
        issues.append(dict(title=issue['title'], url=issue['url'], updated=issue['updatedAt'],
                           labels=[l['name'] for l in issue['labels']['nodes']],
                           assigned=[a['login'] for a in issue['assignees']['nodes']],
                           possible_claims=claims, responses=responses, related_open_prs=refs,
                           comment_count=comments['totalCount'], comments_truncated=comments['totalCount'] > len(thread),
                           latest_human_comment=discussion[-1] if discussion else None))
    return dict(repo=repo['nameWithOwner'], stars=repo['stargazerCount'], description=repo['description'],
                branch=(repo['defaultBranchRef'] or {}).get('name'), merges=merged, issues=issues)


def search_names(term, pages):
    names = []
    variables = {'q': term}
    for _ in range(pages):
        result = query(SEARCH, **variables)['search']
        names.extend(r['nameWithOwner'] for r in result['nodes'] if r and r.get('nameWithOwner'))
        info = result['pageInfo']
        if not info['hasNextPage'] or not info['endCursor']:
            break
        variables['cursor'] = info['endCursor']
    return names


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--query', action='append', default=[], help='public repo search, repeatable')
    parser.add_argument('--repo', action='append', default=[], help='owner/name, repeatable')
    parser.add_argument('--exclude-repo', action='append', default=[], metavar='OWNER/NAME',
                        help='skip a previously checked repository before applying the limit, repeatable')
    parser.add_argument('--days', type=int, default=180, help='activity window in days (1–365, default 180)')
    parser.add_argument('--limit', type=int, default=10, help='maximum new repositories to sample (1–50, default 10)')
    parser.add_argument('--pages', type=int, choices=range(1,6), default=1)
    parser.add_argument('--min-stars', type=int, default=10, help='inclusive GitHub star minimum')
    args = parser.parse_args()
    if args.min_stars < 0:
        parser.error('--min-stars must be nonnegative')
    if not (args.query or args.repo) or not 1 <= args.days <= 365 or not 1 <= args.limit <= 50:
        parser.error('Pass --query or --repo, days 1..365, limit 1..50')
    for name in args.repo + args.exclude_repo:
        if not re.fullmatch(r'[\w.-]+/[\w.-]+', name, re.ASCII):
            parser.error('Expected owner/name')
    excluded = {name.lower() for name in args.exclude_repo}
    if not shutil.which('gh'):
        raise RuntimeError('GitHub CLI (gh) not found. Install it from https://cli.github.com/ and run gh auth login.')
    now = dt.datetime.now(dt.timezone.utc)
    since = (now - dt.timedelta(days=args.days)).isoformat(timespec='seconds').replace('+00:00','Z')
    pools = []
    for term in args.query:
        q = term + ' is:public archived:false fork:false pushed:>=' + since[:10]
        if args.min_stars:
            q += f' stars:>={args.min_stars}'
        pools.append(search_names(q, args.pages))
    names = args.repo + [pool[i] for i in range(12 * args.pages) for pool in pools if i < len(pool)]
    samples, skipped, missing, seen = [], [], [], set()
    for name in names:
        if name.lower() in excluded or name.lower() in seen:
            continue
        if len(seen) == args.limit:
            break
        seen.add(name.lower())
        if not re.fullmatch(r'[\w.-]+/[\w.-]+', name, re.ASCII):
            parser.error('Expected owner/name')
        try:
            owner, slug = name.split('/')
            # Apply the merge window before sampling, so newly commented old PRs cannot crowd it out.
            merged = f'repo:{name} is:public is:pr is:merged merged:>={since[:10]} sort:created-desc'
            data = query(SAMPLE, owner=owner, name=slug, merged=merged)
            repo = data['repository']
            if not repo:
                raise RuntimeError('Repository not found or inaccessible')
            reason = exclusion_reason(repo, args.min_stars)
            if reason:
                skipped.append([name, reason])
                continue
            repo['pullRequests'] = data['merges']
            samples.append(summarize(repo, since, args.min_stars))
        except AuthenticationError:
            raise
        except (RuntimeError, subprocess.TimeoutExpired, ValueError, KeyError) as error:
            missing.append([name, str(error)[:240]])
            if 'rate limit' in str(error).lower():
                break
    print(json.dumps(dict(checked=now.isoformat(), since=since, min_stars=args.min_stars, attempted=len(seen),
                          skipped=skipped, errors=missing, samples=samples), ensure_ascii=False, indent=2))
    return 0 if samples else 1


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, RuntimeError, ValueError, subprocess.TimeoutExpired) as error:
        sys.exit(str(error))
