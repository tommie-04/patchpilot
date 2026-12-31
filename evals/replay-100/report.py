"""Render compact comparison cards from local API snapshots and model annotations."""
import json, re, hashlib
from collections import Counter
from pathlib import Path
def read(path):return json.loads(Path(path).read_text())
def compact(value,length=105):
    v=' '.join(value.split()).replace('<','&lt;').replace('>','&gt;').replace('|','／').replace('[','〔').replace(']','〕').replace('\\','').replace('`','')
    return v[:length]+('…' if len(v)>length else '')
TEST=re.compile(r'(^|/)(tests?|specs?|__tests__|regression|testing|testdata|fixtures?|e2e)/|(^|/)(?:test_|tests?\.)|(?:[._-](?:test|spec)|Test|Tests|Spec)\.[a-z]+$')
CONVENTION=re.compile(r'^([a-z]+)(\([^)]*\))?!?:\s')
def verdicts():
    lines=Path('first-80.txt').read_text().splitlines()+Path('last-20.txt').read_text().splitlines()
    assert len(lines)==100
    return [line.split('|',1) for line in lines]
def features(d):
    p,files=d['pr'],d['files']
    title=p['title']
    body=p['bodyText']
    reviews=p['reviews']['nodes']
    threads=[x['comments']['nodes'][0] for x in p['reviewThreads']['nodes'] if x['comments']['nodes']]
    comments=[c for c in reviews+threads if (c['author'] or {}).get('__typename')=='User' and c['bodyText'].strip()]
    tests=[f['filename'] for f in files if TEST.search(f['filename'])]
    signals=[key for key,pattern in [('关联',r'#\d+|/issues/\d+'),('验证',r'\b(?:tests?|testing|tested|pytest|reproduce|verification|validation|checks?)\b|测试|验证'),('清单',r'\[[xX ]\]'),('前后',r'\bbefore\b|\bafter\b|修复前') ] if re.search(pattern,body,re.I)]
    return comments,tests,signals
def render():
    output=Path('cards')
    output.mkdir(exist_ok=True)
    sources=read('sources.json')
    seals=read('seal.json')
    rows=[]
    for n,(grade,analysis) in enumerate(verdicts(),1):
        f=Path('blind')/f'{n:03}.json'
        assert hashlib.sha256(f.read_bytes()).hexdigest()==seals[str(n)]
        b=read(f)
        d=read(f'raw/{n}.json')
        p=d['pr']
        s=sources[b['repo'].lower()]
        assert b['number']==s['number'] and p['number']==s['pr'] and p['mergedAt']==s['merged']
        assert p['url'].lower()==f"https://github.com/{b['repo']}/pull/{s['pr']}".lower()
        assert b['created']<b['opened'] and (not b['edited'] or b['edited']<b['opened'])
        assert grade in ('A','P','D') and len(d['files'])==p['changedFiles']
        comments,tests,signals=features(d)
        commits=p['commits']
        first=commits['nodes'][0]['commit']
        merge=p['mergeCommit']
        paths=[x['filename'] for x in d['files']]
        primary=next((x for x in paths if x not in tests and not re.search(r'changelog|lock|\.md$',x,re.I)),paths[0])
        replies=[]
        if p['reviewThreads']['totalCount']:
            t=read(f'raw/t{n}.json')
            assert t['reviewThreads']['totalCount']==len(t['reviewThreads']['nodes'])
            for thread in t['reviewThreads']['nodes']:
                cm=thread['comments']
                assert cm['totalCount']==len(cm['nodes'])
                if not cm['nodes'] or cm['nodes'][0]['authorLogin']==t['author']:continue
                replies.extend(c for c in cm['nodes'][1:] if t['author'] and c['authorLogin']==t['author'])
        stats=dict(author_reply=bool(replies),grade=grade,files=len(paths),commits=commits['totalCount'],test_path=bool(tests),review_text=bool(comments),
          title_prefix=bool(CONVENTION.match(p['title'])),commit_prefix=bool(CONVENTION.match(first['messageHeadline'])),
          body_test='验证' in signals,review_threads=p['reviewThreads']['totalCount'],
          missing_hunks=sum('patch' not in f for f in d['files']),truncated=any(x['totalCount']>len(x['nodes']) for x in (commits,p['reviews'])))
        rows.append(dict(id=n,repo=b['repo'],**stats))
        if n%10==1:page=[f'# {n:03}–{n+9:03} · 方案与实际改动','']
        summary={'A':'主要机制一致','P':'部分一致','D':'方向不同'}[grade]
        pr=p['url']
        issue=pr.split('/pull/')[0]+'/issues/'+str(b['number'])
        sample='、'.join(signals) or '未匹配预设标记'
        clue=f'测试相关路径 `{tests[0]}`' if tests else '路径规则未匹配测试文件'
        discussion=f"[评审样本]({comments[0]['url']})" if comments else '未采到有正文的用户评审'
        if replies:discussion+=f" · [作者回复]({replies[0]['url']})"
        merged=f" · 合入标题 {compact(merge['messageHeadline'])}" if merge else ''
        page += [f"## {n:03} · {b['repo']} · {summary}",'',
          f"[Issue #{b['number']}]({issue}) {compact(s['issueTitle'])} · [合并 PR #{p['number']}]({pr}) · [代码]({pr}/files) · [提交]({pr}/commits) · {discussion}",'',
          f"**事前方案**　{b['approach']}。拟题 *{b['subject']}*。",'',
          f"**准备验证**　{b['check']}。",'',
          f"**实际改动与复盘**　{analysis} 主路径 `{primary}`。共 {len(paths)} 个文件，+{p['additions']} / −{p['deletions']}。{clue}。",'',
          f"**措辞与提交**　PR 标题 *{compact(p['title'])}*。正文标记为{sample}。目标分支 `{p['baseRefName']}`，{commits['totalCount']} 次提交，首条为 *{compact(first['messageHeadline'])}*{merged}。",'']
        if n%10==0:(output/f'{n-9:03}-{n:03}.md').write_text('\n'.join(page))
    assert len(set(x['repo'].lower() for x in rows))==100
    Path('metrics.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
    for group in (rows[:80],rows[80:],rows):
        print(len(group),Counter(r['grade'] for r in group),{k:sum(r[k] for r in group) for k in rows[0] if k not in ('id','grade','repo')})
if __name__=='__main__':render()
