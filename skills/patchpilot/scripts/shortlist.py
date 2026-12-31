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


def select(rows, *, asof, count=5, min_stars=10, months=3, recent_days=30, level=3):
    today = date.fromisoformat(asof)
    if count<1 or min(min_stars,months,recent_days)<0 or months>1200 or level not in (1,2,3):
        raise ValueError('Invalid selection options')
    def rank(x):
        return (-x['fit'], x['work'] != 'available', -x['stars'])

    eligible, skipped = {}, []
    for row in rows:
        try:
            problem = reason(row,today,min_stars,level,months,recent_days)
        except (KeyError,ValueError,TypeError,AttributeError):
            problem = 'incomplete or malformed evidence'
        if problem:
            skipped.append([row.get('repo') if isinstance(row,dict) else None,problem])
        else:
            key = row['repo'].lower()
            if key not in eligible or rank(row) < rank(eligible[key]):
                eligible[key] = row
    ranked = sorted(eligible.values(),key=rank)
    return dict(choices=ranked[:count],shortfall=max(0,count-len(ranked)),skipped=skipped)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--count', type=int, default=5)
    p.add_argument('--min-stars', type=int, default=10)
    p.add_argument('--months', type=int, default=3)
    p.add_argument('--recent-days', type=int, default=30)
    p.add_argument('--level', type=int, choices=(1,2,3), default=3)
    result=select(json.load(sys.stdin),asof=datetime.now(timezone.utc).date().isoformat(),**vars(p.parse_args()))
    print(json.dumps(result,ensure_ascii=False,indent=2))
