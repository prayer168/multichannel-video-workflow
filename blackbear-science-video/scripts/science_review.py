"""Bind review to source evidence. Does not grant science or rights approvals."""
import hashlib,json
from pathlib import Path
from datetime import datetime,timezone,timedelta

def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def sources(p):
    return {x.relative_to(p).as_posix():sha(x) for top in ('shots.csv','research','script','visual','prompts')
         for x in ([p/top] if (p/top).is_file() else (p/top).rglob('*')) if x.is_file()}

def bind(p,out,media):
    s=json.loads((out/'summary.json').read_text(encoding='utf8'))
    s.update(sources=sources(p),media=str(media.resolve()) if media else None,
             ledger=sha(out/'issues.json'),path=str(out.resolve()))
    dest=p/'verification/current.json'
    dest.parent.mkdir(exist_ok=True)
    dest.write_text(json.dumps(s,ensure_ascii=False,indent=2),encoding='utf8')

def check(p,gate):
    f=p/'verification/current.json'
    if not f.exists():return  # legacy projects
    s=json.loads(f.read_text(encoding='utf8'))
    if s['channel']!='blackbear-science' or s['sources']!=sources(p) or sha(Path(s['path'])/'issues.json')!=s['ledger']:
        raise ValueError('stale script, shots, sources or ledger')
    count=8 if gate=='release' else 4
    if s['removed'] or any(s['gates']['G'+str(i)]!='PASS' for i in range(1,count+1)):
        raise ValueError('missing or unresolved review gates')
    if gate=='release' and (not s.get('media') or sha(Path(s['media']))!=s['revision'] or
            s['day']!=str(datetime.now(timezone(timedelta(hours=8))).date())):
        raise ValueError('refresh release evidence and export')

