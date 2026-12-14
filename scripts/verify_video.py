"""Run the sibling Verify Content package, with fresh QC for rendered media."""
import argparse,json,sys,subprocess
from pathlib import Path
from datetime import date

def run(plan,out,media=None,previous=None,science_project=None):
    root=Path(__file__).resolve().parents[1]
    verifier=root.parent/'verify-content/scripts/video_review.py'
    if not verifier.is_file():raise RuntimeError('Install verify-content 3.2+ beside multichannel-video-workflow')
    p=json.loads(plan.read_text(encoding='utf-8-sig'))
    channel=p['channel']
    if science_project and channel!='blackbear-science':raise ValueError('wrong channel')
    cmd=[sys.executable,str(verifier),'audit',str(plan),str(out)]
    if previous:cmd+=['--previous',str(previous)]
    if out.exists():raise FileExistsError(out)
    if media:
        qc=out.with_name(out.name+'-tech')
        qc.mkdir(parents=True)
        code=subprocess.call([sys.executable,str(root/'scripts/build/tech_qc.py'),str(media.resolve()),'--out-dir',str(qc),
              '--channel',channel if channel in ('ai-watch','blackbear-science') else 'ai-watch'])
        if code not in (0,1) or not (qc/'tech_qc_report.json').is_file():raise RuntimeError('QC unavailable')
        cmd+=['--media',str(media),'--qc',str(qc/'tech_qc_report.json')]
    code=subprocess.call(cmd)
    if code not in (0,2) or not (out/'summary.json').exists():raise RuntimeError('incomplete review')
    if science_project:
        if not (science_project/'workflow_state.json').is_file():raise ValueError('not an initialized science project')
        sys.path.insert(0,str(root/'blackbear-science-video/scripts'))
        from science_review import bind
        bind(science_project,out,media)
    return code

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('plan',type=Path)
    cli.add_argument('out',type=Path)
    for opt in ['media','previous','science-project']:cli.add_argument('--'+opt,type=Path)
    sys.exit(run(**vars(cli.parse_args())))
