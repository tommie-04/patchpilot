"""Check agent-curated evidence locally. No network calls or model judgment."""
import argparse
import calendar
from datetime import date, datetime, timezone
import json
import re
import sys


def prior_months(day, months):
    year, m = divmod(day.year * 12 + day.month - 1 - months, 12)
    return date(year, m+1, min(day.day, calendar.monthrange(year, m+1)[1]))


def reason(row, today, minimum, level, months, recent):
    name = row['repo']
    if not re.fullmatch(r'[a-zA-Z0-9_.-]+/[a-zA-Z0-9_.-]+', name):
        return 'invalid repository'
    if row['checked'] != today.isoformat() or row['verified'] is not True:
        return 'refresh live evidence'
    if row['human_activity'] is not True or row['policy'] != 'allowed':
        return 'activity or policy unverified'
    if row['work'] not in ('available','proposal','new-evidence'):
        return 'taken, duplicate or unresolved'
    if type(row['stars']) is not int or row['stars'] < minimum:
        return 'star threshold'
    if type(row['level']) is not int or type(row['fit']) is not int:
        return 'invalid rating'
    if row['level'] not in (1,2,3) or row['level'] > level or row['fit'] not in (1,2,3):
        return 'difficulty or fit'
    prefix = 'https://github.com/' + name.lower() + '/'
    def linked(url, pattern):
        return isinstance(url,str) and url.lower().startswith(prefix) and re.fullmatch(pattern,url[len(prefix):])
    if not (linked(row['issue'],r'issues/\d+') and linked(row['external_pr'],r'pull/\d+')
            and linked(row['exchange'],r'(issues|pull)/\d+#(issuecomment-|discussion_r|pullrequestreview-)\d+')
            and re.fullmatch(r'https://[\w.-]+\.[a-zA-Z]+/\S+', row['rules']) and row['experiment'].strip()):
        return 'missing evidence links or first step'
    events = row['activity']
    if any(not linked(url,r'pull/\d+|commit/[0-9a-f]{7,40}') for _,url in events):
        return 'invalid activity source'
    days = sorted({date.fromisoformat(when) for when,_ in events})
    if len(days)<3 or len({url for _,url in events})!=len(events):
        return 'need distinct early, intermediate and recent evidence'
    if days[-1]>today or (today-days[-1]).days>recent:
        return 'stale or future activity'
    if days[0] >= prior_months(days[-1],months):
        return 'insufficient calendar span'
    if len({(day.year,day.month) for day in days}) < min(3,months+1):
        return 'insufficient spread'
    return None


MODES = ('prefer-patch', 'patch-only', 'mixed')


def select(rows, *, asof, count=None, min_stars=10, months=3, recent_days=30, level=3,
           mode='prefer-patch'):
    today = date.fromisoformat(asof)
    minimum, limit = (3, 5) if count is None else (count, count)
    if minimum < 1 or min(min_stars, months, recent_days) < 0 or months > 1200 or level not in (1, 2, 3):
        raise ValueError('Invalid selection options')
    if mode not in MODES:
        raise ValueError('Invalid contribution mode')

    def rank(row):
        indirect = row['work'] != 'available'
        if mode == 'mixed':
            return (-row['fit'], indirect, -row['stars'])
        return (indirect, -row['fit'], -row['stars'])

    eligible, skipped = {}, []
    for row in rows:
        try:
            problem = reason(row,today,min_stars,level,months,recent_days)
        except (KeyError,ValueError,TypeError,AttributeError):
            problem = 'incomplete or malformed evidence'
        if not problem and mode == 'patch-only' and row['work'] != 'available':
            problem = 'requires discussion or only adds evidence'
        if problem:
            skipped.append([row.get('repo') if isinstance(row,dict) else None,problem])
        else:
            key = row['repo'].lower()
            if key not in eligible or rank(row) < rank(eligible[key]):
                eligible[key] = row
    choices = sorted(eligible.values(), key=rank)[:limit]
    # Aim for a majority even if all optional slots are filled.
    target = {'prefer-patch': limit // 2 + 1, 'patch-only': minimum, 'mixed': 0}[mode]
    patches = sum(row['work'] == 'available' for row in choices)
    return dict(choices=choices, shortfall=max(0, minimum - len(choices)),
                patch_shortfall=max(0, target - patches), skipped=skipped)


def main():
    parser = argparse.ArgumentParser(
        description="Read a JSON array of verified candidates from stdin and print choices, shortfall, patch_shortfall and skipped as JSON.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument('--mode', choices=MODES, default='prefer-patch',
                        help='prioritize independent PRs, require them, or rank all work by fit')
    parser.add_argument('--count', type=int, help='exact target, omit for 3–5', default=argparse.SUPPRESS)
    parser.add_argument('--min-stars', type=int, default=10, help='inclusive star minimum')
    parser.add_argument('--months', type=int, default=3, help='maintenance must exceed this many calendar months')
    parser.add_argument('--recent-days', type=int, default=30, help='maximum days since last activity')
    parser.add_argument('--level', type=int, choices=(1, 2, 3), default=3, help='maximum difficulty')
    options = vars(parser.parse_args())
    if options.get('count', 1) < 1 or min(options['min_stars'], options['recent_days']) < 0 or not 0 <= options['months'] <= 1200:
        parser.error('Use --count >= 1, --months 0..1200 and nonnegative stars and days.')
    hint = 'Expected a JSON array of candidate objects on stdin. See references/evidence.md'
    try:
        rows = json.load(sys.stdin)
    except json.JSONDecodeError as error:
        parser.error(f'{hint} (line {error.lineno}, column {error.colno})')
    if not isinstance(rows, list) or not all(isinstance(row, dict) for row in rows):
        parser.error(hint)
    today = datetime.now(timezone.utc).date().isoformat()
    print(json.dumps(select(rows, asof=today, **options), ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
