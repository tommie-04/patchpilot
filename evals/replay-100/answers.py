"""Retrieve only after a proposal has been frozen. Keep raw returns outside Git."""
import subprocess,json,time,sys,hashlib
from pathlib import Path
def get(*args):
 for delay in (3,12,30):
    p=subprocess.run(['gh','api',*args],capture_output=True,timeout=90)
    if not p.returncode:return json.loads(p.stdout)
    if b'rate limit' in p.stderr.lower():
        time.sleep(90)
    else:time.sleep(delay)
 raise RuntimeError(p.stderr.decode()[:180])
def collect(start,end):
    repo_map=json.loads(Path('sources.json').read_text())
    target=Path('raw')
    target.mkdir(exist_ok=True)
    for offset in range(start,end+1,5):
        rows={}
        for n in range(offset,min(end+1,offset+5)):
            p=Path(f'blind/{n:03}.json')
            planned=json.loads(p.read_text())
            r=repo_map[planned['repo'].lower()]
            assert r['number']==planned['number']
            assert hashlib.sha256(p.read_bytes()).hexdigest()==json.load(open('seal.json'))[str(n)]
            rows[n]=r
        document='query {'
        for n,r in rows.items():
            a,b=r['repo'].split('/')
            document+=f'r{n}:repository(owner:{json.dumps(a)},name:{json.dumps(b)})'+'{pullRequest(number:'+str(r['pr'])+'''){
              number title url bodyText baseRefName mergedAt changedFiles additions deletions
              mergeCommit{oid messageHeadline} commits(first:30){totalCount nodes{commit{messageHeadline oid}}}
              reviews(first:20){totalCount nodes{author{__typename} state bodyText url}}
              reviewThreads(first:12){totalCount nodes{comments(first:1){nodes{author{__typename}bodyText url}}}}
            }}'''
        doc=document+'}'
        dest=target/f'batch{offset}.json'
        if not dest.exists():
            response=get('graphql','-f','query='+doc)
            assert not response.get('errors')
            dest.write_text(json.dumps(response['data']))
        batch=json.loads(dest.read_text())
        for n,r in rows.items():
            pr=batch['r'+str(n)]['pullRequest']
            assert pr['mergedAt']==r['merged']
            out=target/f'{n}.json'
            if out.exists():continue
            files=get(f"repos/{r['repo']}/pulls/{r['pr']}/files?per_page=100")
            out.write_text(json.dumps(dict(pr=pr,files=files)))
            time.sleep(.32)
        print('checked through',n,flush=True)
if __name__=='__main__':collect(int(sys.argv[1]),int(sys.argv[2]))
