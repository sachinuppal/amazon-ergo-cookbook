"""Field-by-field comparison against independently reconciled expected values."""
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
want=json.loads((ROOT/'fixtures/ledger-expected.json').read_text())
checks=[]
try:
    got=json.loads(Path(sys.argv[1]).read_text())
except Exception as error:
    print(json.dumps({'passed':0,'total':1,'checks':[{'name':'valid JSON','passed':False,'detail':str(error)}]}))
    raise SystemExit()


def compare(a,b,path=''):
    if isinstance(b,dict):
        checks.append({'name':path+' object keys','passed':isinstance(a,dict) and set(a)==set(b)})
        for key,val in b.items():
            compare(a.get(key) if isinstance(a,dict) else None,val,path+'.'+key)
    else:
        passed=(a==b and (type(a) is int if type(b) is int else True))
        c={'name':path,'passed':passed}
        if not passed:c.update(expected=b,actual=a)
        checks.append(c)

compare(got,want)
print(json.dumps({'passed':sum(c['passed'] for c in checks),'total':len(checks),'checks':checks},indent=2))
