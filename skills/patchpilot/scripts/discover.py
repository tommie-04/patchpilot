"""Sample public GitHub activity with gh. No external Python dependencies."""
import argparse
import datetime as dt
import json
import re
import subprocess
import sys

SEARCH = """query($q:String!){ search(query:$q,type:REPOSITORY,first:12){
 nodes{... on Repository{nameWithOwner isPrivate isFork isArchived}}}}"""
SAMPLE = """query($owner:String!, $name:String!){
 repository(owner:$owner,name:$name){
 nameWithOwner stargazerCount description url isPrivate isArchived isDisabled isFork defaultBranchRef{name}
 issues(first:20,states:OPEN,orderBy:{field:UPDATED_AT,direction:DESC}){nodes{
 title url updatedAt author{__typename login} assignees(first:3){nodes{login}}
 labels(first:6){nodes{name}} comments(last:8){totalCount nodes{url createdAt authorAssociation author{__typename login}}}
 timelineItems(last:6,itemTypes:[CROSS_REFERENCED_EVENT]){nodes{... on CrossReferencedEvent{
 source{... on PullRequest{url state}}}}}
 }}
 pullRequests(first:32,states:MERGED,orderBy:{field:UPDATED_AT,direction:DESC}){nodes{
 title url mergedAt authorAssociation author{__typename login} mergedBy{__typename login}
 reviews(last:4){nodes{author{__typename login} state url}}
 }}
 }}"""


def query(document, **variables):
    cmd = ['gh', 'api', 'graphql', '-f', 'query=' + document]
    for key, value in variables.items():
        cmd.extend(['-f', key + '=' + value])
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=40)
    if proc.returncode:
        raise RuntimeError(proc.stderr.strip()[:240] or 'GitHub query failed')
    obj = json.loads(proc.stdout)
    if obj.get('errors'):
        raise RuntimeError('Incomplete GitHub response')
    return obj['data']


def human(actor):
    if actor and actor['__typename'] == 'User' and not re.search(
            r'(-bot|\[bot\]|^renovate|^dependabot|^github-actions)$', actor['login'], re.I):
        return actor['login']


def summarize(repo, since, min_stars=0):
    if not repo or any(repo[k] for k in ('isPrivate','isArchived','isDisabled','isFork')):
        return None
    if repo['stargazerCount'] < min_stars:
        return None
    merged, issues = [], []
    for pr in repo['pullRequests']['nodes']:
        author, merger = human(pr['author']), human(pr['mergedBy'])
        if not author or not merger or author == merger or pr['mergedAt'] < since:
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
        # Claims can come from ordinary contributors even when nobody is assigned.
        discussion = [c['url'] for c in comments['nodes'] if human(c['author'])]
        responses = [dict(by=human(c['author']), url=c['url'], date=c['createdAt'])
                     for c in issue['comments']['nodes']
                     if c['authorAssociation'] in ('OWNER','MEMBER','COLLABORATOR')
                     and human(c['author']) not in (None, author) and c['createdAt'] >= since]
        refs = [e['source']['url'] for e in issue['timelineItems']['nodes']
                if e and (e.get('source') or {}).get('state') == 'OPEN']
        issues.append(dict(title=issue['title'], url=issue['url'], updated=issue['updatedAt'],
                           labels=[l['name'] for l in issue['labels']['nodes']],
                           assigned=[a['login'] for a in issue['assignees']['nodes']],
                           responses=responses, related_open_prs=refs,
                           comment_count=comments['totalCount'],
                           latest_human_comment=discussion[-1] if discussion else None))
    return dict(repo=repo['nameWithOwner'], stars=repo['stargazerCount'], description=repo['description'],
                branch=(repo['defaultBranchRef'] or {}).get('name'), merges=merged, issues=issues)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--query', action='append', default=[], help='public repo search, repeatable')
    parser.add_argument('--repo', action='append', default=[], help='owner/name, repeatable')
    parser.add_argument('--days', type=int, default=90)
    parser.add_argument('--limit', type=int, default=10)
    parser.add_argument('--min-stars', type=int, default=0, help='inclusive GitHub star minimum')
    args = parser.parse_args()
    if args.min_stars < 0:
        parser.error('--min-stars must be nonnegative')
    if not (args.query or args.repo) or not 1 <= args.days <= 365 or not 1 <= args.limit <= 20:
        parser.error('Pass --query or --repo, days 1..365, limit 1..20')
    now = dt.datetime.now(dt.timezone.utc)
    since = (now - dt.timedelta(days=args.days)).isoformat(timespec='seconds').replace('+00:00','Z')
    pools = []
    for term in args.query:
        q = term + ' is:public archived:false fork:false pushed:>=' + since[:10]
        if args.min_stars:
            q += f' stars:>={args.min_stars}'
        matches = query(SEARCH, q=q)['search']['nodes']
        pools.append([r['nameWithOwner'] for r in matches if r and not
                      (r['isPrivate'] or r['isArchived'] or r['isFork'])])
    names = args.repo + [pool[i] for i in range(12) for pool in pools if i < len(pool)]
    samples, missing, seen = [], [], set()
    for name in names:
        if name.lower() in seen:
            continue
        if len(seen) == args.limit:
            break
        seen.add(name.lower())
        if not re.fullmatch(r'[\w.-]+/[\w.-]+', name, re.ASCII):
            parser.error('Expected owner/name')
        try:
            owner, slug = name.split('/')
            sample = summarize(query(SAMPLE, owner=owner, name=slug)['repository'], since, args.min_stars)
            if sample:
                samples.append(sample)
        except (RuntimeError, subprocess.TimeoutExpired, ValueError, KeyError) as error:
            missing.append([name, str(error)[:240]])
    print(json.dumps(dict(checked=now.isoformat(), since=since, min_stars=args.min_stars, errors=missing,
                          samples=samples), ensure_ascii=False, indent=2))
    return 0 if samples else 1


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, RuntimeError, ValueError, subprocess.TimeoutExpired) as error:
        sys.exit(str(error))
