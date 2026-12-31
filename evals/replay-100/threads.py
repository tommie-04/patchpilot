from answers import get
from pathlib import Path
import json,time
sources=json.loads(Path("sources.json").read_text())
for first in range(1,101,5):
    selected=[]
    query="query { "
    for n in range(first,first+5):
        p=json.loads(Path(f'raw/{n}.json').read_text())['pr']
        if not p['reviewThreads']['totalCount']:continue
        key='r'+str(n)
        a,b=p['url'].split('/')[3:5]
        selected.append(n)
        query+=key+':repository(owner:'+json.dumps(a)+',name:'+json.dumps(b)+'){pullRequest(number:'+str(p['number'])+'''){
         author{login} reviewThreads(first:30){totalCount nodes{comments(first:25){totalCount nodes{author{__typename}authorLogin:author{login} bodyText url authorAssociation}}}}
        }}'''
    if not selected:continue
    doc=query+'}'
    data=get('graphql','-f','query='+doc)['data']
    for n in selected:
        pr=data['r'+str(n)]['pullRequest']
        Path(f'raw/t{n}.json').write_text(json.dumps(pr))
    time.sleep(1.5)
