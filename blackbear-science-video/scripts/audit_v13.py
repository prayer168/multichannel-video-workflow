#!/usr/bin/env python3
"""V1.4 scope-explicit gate audit: generalized projects + Nemo V1.2 legacy adapter.
Structural checks are not expert signoff or proof of external Claude/Codex execution.
"""
from pathlib import Path
import argparse,csv,json,sys,shutil,hashlib,re
from workflow_v13 import VERSION,PHASES,check_locked,WorkflowError,load,dump,sha,safe_rel,within

def read_csv(p):
 if not p.is_file():return None
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def ids(s):return [x.strip() for x in (s or '').split(';') if x.strip()]
def spoken_chars(text):
 n=0
 for ch in text or '':
  o=ord(ch)
  if 0x4E00<=o<=0x9FFF or ch.isalnum():n+=1
 return n
def load_jsonl(path):
 if not path.is_file():return None
 rows=[]
 for line in path.read_text(encoding='utf-8').splitlines():
  if line.strip():rows.append(json.loads(line))
 return rows
def audit(project,gate='handoff'):
 project=Path(project);blocks=[];warns=[];stats={};
 def issue(level,code,detail,shot_id=''):(blocks if level=='BLOCKER' else warns).append({'code':code,'message':detail,'shot_id':shot_id})
 try:locked=check_locked(project)
 except WorkflowError as ex:locked=[];issue('BLOCKER','ORIGINAL_LOCK_MISMATCH',str(ex))
 try:m=load(project/'project_manifest.json')
 except (OSError,ValueError) as ex:m={};issue('BLOCKER','MANIFEST_INVALID',str(ex))
 kind=m.get('project_kind','legacy_nemo' if (project/'original/shot_list_108.csv').exists() else 'generic')
 try:state=load(project/'workflow_state.json')
 except (OSError,ValueError) as ex:state={};issue('BLOCKER','WORKFLOW_STATE_INVALID',str(ex))
 for stage in PHASES:
  if stage not in state.get('phase_status',{}):issue('BLOCKER','STAGE_STATUS_MISSING',stage)
 for stage,entry in state.get('phase_evidence',{}).items():
  rel=entry.get('path','')
  try:
   p=project/rel
   if not rel or not p.is_file() or sha(p)!=entry.get('sha256'):
    issue('BLOCKER','PHASE_EVIDENCE_DRIFT',f'{stage}: {rel} differs from approved checkpoint')
   for arel,want in (entry.get('artifact_hashes') or {}).items():
    if arel==rel:continue
    ap=project/arel
    if not ap.is_file() or sha(ap)!=want:
     issue('BLOCKER','PHASE_EVIDENCE_DRIFT',f'{stage}: {arel} differs from approved checkpoint')
  except (OSError,ValueError):issue('BLOCKER','PHASE_EVIDENCE_INVALID',f'{stage}: {rel}')
 log=state.get('audit_log')
 disk=None
 try:disk=load_jsonl(project/'state'/'revisions.jsonl')
 except (OSError,ValueError,json.JSONDecodeError):issue('BLOCKER','REVISION_LOG_MISMATCH','state/revisions.jsonl 無法解析')
 if log is not None or disk:
  def norm(rows):return [json.dumps(r,ensure_ascii=False,sort_keys=True) for r in (rows or [])]
  if norm(log)!=norm(disk):issue('BLOCKER','REVISION_LOG_MISMATCH','workflow_state 的 audit_log 與 state/revisions.jsonl 不一致')
  grouped={}
  for rec in log or []:grouped.setdefault(rec.get('stage'),[]).append(rec)
  for stage,recs in grouped.items():
   entry=(state.get('phase_evidence') or {}).get(stage) or {}
   prev=None
   latest_artifacts=None
   for rec in recs:
    kind=rec.get('type')
    if kind=='sign':
     if not rec.get('sha256'):
      issue('BLOCKER','REVISION_TRAIL_MISSING',stage);break
     if entry.get('initial_sha256') and entry.get('initial_sha256')!=rec.get('sha256'):
      issue('BLOCKER','REVISION_CHAIN_BROKEN',stage+' 初始雜湊與簽核紀錄不符');break
     prev=rec.get('sha256')
     if 'artifact_hashes' in rec:latest_artifacts=rec.get('artifact_hashes') or {}
    elif kind=='revise':
     if not str(rec.get('reason') or '').strip() or not str(rec.get('reviewer') or '').strip() or not rec.get('before_sha256') or not rec.get('after_sha256'):
      issue('BLOCKER','REVISION_TRAIL_MISSING',stage+' 修訂紀錄缺少原因、審查者或雜湊');break
     if prev is None:
      if entry.get('initial_sha256') and entry.get('initial_sha256')!=rec.get('before_sha256'):
       issue('BLOCKER','REVISION_CHAIN_BROKEN',stage);break
      prev=rec.get('before_sha256')
     if rec.get('before_sha256')!=prev:
      issue('BLOCKER','REVISION_CHAIN_BROKEN',stage+' 修訂前後雜湊接不起來');break
     prev=rec.get('after_sha256')
     if 'artifacts_after' in rec:latest_artifacts=rec.get('artifacts_after') or {}
    else:
     issue('BLOCKER','REVISION_LOG_MISMATCH',stage+' 未知的稽核紀錄類型');break
   if prev is not None and entry.get('sha256') and entry.get('sha256')!=prev:
    issue('BLOCKER','REVISION_CHAIN_BROKEN',stage+' 目前簽核雜湊與稽核紀錄不符')
   if latest_artifacts is not None and (entry.get('artifact_hashes') or {})!=latest_artifacts:
    issue('BLOCKER','REVISION_CHAIN_BROKEN',stage+' 檔案雜湊與稽核紀錄不符')
 for stage,st in state.get('phase_status',{}).items():
  if st=='NEEDS_RECHECK':issue('BLOCKER','STAGE_NEEDS_RECHECK',stage+' 上游修訂後需要重檢')
 ts=m.get('timing_source') if isinstance(m,dict) else None
 if ts not in (None,'planned','tts_actual'):issue('WARNING','TIMING_SOURCE_UNKNOWN',str(ts))
 if ts=='tts_actual' and not (project/'reports'/'timing_recalc.json').is_file():
  issue('WARNING','TIMING_RECORD_MISSING','timing_source 為 tts_actual，但沒有 reports/timing_recalc.json')
 if state.get('official_agent_e2e_verified') is True and not (project/'reports/agent_execution_evidence.json').exists():
  issue('BLOCKER','AGENT_VERIFIED_WITHOUT_PROOF','Do not claim external agent executed without logs')
 if not isinstance(m.get('target_duration_ms'),int) or m.get('target_duration_ms',0)<=0:issue('BLOCKER','DURATION_INVALID','target_duration_ms positive integer')
 if not re.fullmatch('[a-z0-9][a-z0-9_-]+',m.get('project_slug','')):issue('BLOCKER','SLUG_INVALID','ASCII project slug')
 if kind=='legacy_nemo':
  sys.path.insert(0,str(Path(__file__).resolve().parent))
  from audit_v12 import audit as legacy
  gate1='poc' if gate=='poc' else gate
  prev=legacy(project,gate1)
  blocks.extend(prev['blockers']);warns.extend(prev['warnings']);stats.update(prev['counts'])
  stats['mode']='NEMO_V12_ADAPTER'
  if state.get('phase_status',{}).get('C3')=='COMPLETE' and not state.get('handoff_verified'):
   issue('BLOCKER','COMPLETION_FLAG_INCONSISTENT','C3 marked complete but no handoff flag')
 else:
  needed=['research/sources.csv','research/claims.csv','research/fact_review.csv','assets/asset_register.csv','assets/rights_decisions.csv','shots.csv']
  for p in needed:
   if not (project/p).is_file():issue('BLOCKER','REQUIRED_FILE_MISSING',p)
  sources=read_csv(project/'research/sources.csv') or []
  claims=read_csv(project/'research/claims.csv') or []
  facts=read_csv(project/'research/fact_review.csv') or []
  assets=read_csv(project/'assets/asset_register.csv') or []
  rights=read_csv(project/'assets/rights_decisions.csv') or []
  shots=read_csv(project/'shots.csv') or []
  source_by={r.get('source_id'):r for r in sources}
  claim_by={r.get('claim_id'):r for r in claims}
  assets_by={r.get('asset_id'):r for r in assets}
  fact_by={r.get('shot_id'):r for r in facts}
  rights_by={r.get('asset_id'):r for r in rights}
  for label,collection,key in [('sources',sources,'source_id'),('claims',claims,'claim_id'),('shots',shots,'shot_id'),('assets',assets,'asset_id'),('fact_review',facts,'shot_id'),('rights_decisions',rights,'asset_id')]:
   vs=[x.get(key) for x in collection]
   if any(not x for x in vs) or len(set(vs))!=len(vs):issue('BLOCKER','DUPLICATE_OR_EMPTY_ID',label)
  if not shots:issue('BLOCKER','SHOTS_MISSING','At least one shot required for handoff')
  if not sources:issue('BLOCKER','SOURCE_REGISTER_EMPTY','No scientific sources')
  if shots and 'chapter' not in shots[0]:issue('WARNING','CHAPTER_FIELD_INSUFFICIENT','shots.csv 沒有 chapter 欄')
  prev_end=0;missing_prompt=missing_asset=claims_pending=rights_pending=0;bad_evidence=0
  for r in shots:
   shotid=r.get('shot_id','')
   try:
    start,end,dur=map(int,[r.get('start_ms'),r.get('end_ms'),r.get('duration_ms')])
    if start!=prev_end or end<=start or dur!=end-start:issue('BLOCKER','SHOT_TIME_INVALID','Timeline has gap/overlap or wrong duration',shotid)
    prev_end=end
   except (ValueError,TypeError):issue('BLOCKER','SHOT_TIME_NOT_INTEGER','Expected milliseconds',shotid)
   if not r.get('visual_description','').strip() or not r.get('visual_type','').strip():issue('BLOCKER','SHOT_VISUAL_BLANK','No visual',shotid)
   if 'narration' in r and not str(r.get('narration') or '').strip():issue('WARNING','NARRATION_BLANK','旁白是空白',shotid)
   if 'chapter' in r and not str(r.get('chapter') or '').strip():issue('WARNING','CHAPTER_FIELD_INSUFFICIENT','chapter 空白',shotid)
   try:
    if int(r.get('duration_ms'))>8000:issue('WARNING','SHOT_LONGER_THAN_8S','單鏡超過 8 秒',shotid)
   except (TypeError,ValueError):pass
   if not r.get('prompt_zh','').strip() or not r.get('prompt_en','').strip():missing_prompt+=1
   claim_refs=ids(r.get('claim_ids',''));source_refs=ids(r.get('source_ids',''));asset_refs=ids(r.get('asset_ids',''))
   for cid in claim_refs:
    if cid not in claim_by:issue('BLOCKER','CLAIM_REF_MISSING',cid,shotid)
    elif claim_by[cid].get('review_status') not in ('VERIFIED','APPROVED','已驗證'):claims_pending+=1
   for sourceid in source_refs:
    if sourceid not in source_by:issue('BLOCKER','SOURCE_REF_MISSING',sourceid,shotid)
    elif not source_by[sourceid].get('url','').startswith(('http://','https://')):issue('BLOCKER','SOURCE_URL_INVALID',sourceid,shotid)
   for aid in asset_refs:
    if aid not in assets_by:issue('BLOCKER','ASSET_REF_MISSING',aid,shotid);continue
    a=assets_by[aid];rel=a.get('local_path','')
    assetp=None;safe_asset=False
    if rel:
     try: assetp=project/safe_rel(rel);safe_asset=within(assetp,project)
     except WorkflowError: safe_asset=False
     if not safe_asset:issue('BLOCKER','ASSET_PATH_UNSAFE',str(rel),shotid)
    if not safe_asset or not assetp.is_file():missing_asset+=1
    right=rights_by.get(aid)
    if not right:issue('BLOCKER','RIGHTS_ROW_MISSING',aid,shotid)
    elif right.get('decision')!='APPROVED':rights_pending+=1
    elif not all([right.get('asset_file'),right.get('sha256'),right.get('license_evidence'),right.get('reviewer'),right.get('review_date'),right.get('commercial_use')=='YES']):
     bad_evidence+=1;issue('BLOCKER','FALSE_RIGHTS_APPROVAL',aid,shotid)
    else:
     try:
      f=project/safe_rel(right['asset_file'])
      if not within(f,project):raise WorkflowError('outside project')
      if not f.is_file() or sha(f)!=right['sha256']:issue('BLOCKER','RIGHTS_FILE_HASH_INVALID',aid,shotid)
     except WorkflowError:issue('BLOCKER','RIGHTS_PATH_UNSAFE',aid,shotid)
   f=fact_by.get(shotid)
   if not f:issue('BLOCKER','FACT_ROW_MISSING',shotid)
   elif f.get('claim_ids','')!=r.get('claim_ids','') or f.get('source_ids','')!=r.get('source_ids',''):
    issue('BLOCKER','FACT_MAPPING_DRIFT',shotid)
   elif f.get('status') not in ('APPROVED','VERIFIED'):claims_pending+=1
   elif not f.get('reviewer') or not f.get('review_date') or not f.get('evidence_note'):
    issue('BLOCKER','FALSE_SCIENCE_APPROVAL','Claim signed without reviewer/evidence',shotid)
  chars=sum(spoken_chars(r.get('narration')) for r in shots if 'narration' in r)
  if chars and prev_end>0:
   minutes=prev_end/60000
   pace=chars/minutes
   if pace<270 or pace>310:issue('WARNING','NARRATION_PACE','旁白語速 '+str(round(pace))+' 字／分，超出 270–310')
   expected=minutes*290
   if expected and abs(chars-expected)/expected>0.10:issue('WARNING','NARRATION_CHAR_DEVIATION','總字數與以 290 字／分估算的時長偏差超過 10%（'+str(chars)+' 字）')
  if shots and isinstance(m.get('target_duration_ms'),int) and m.get('target_duration_ms')>=900000 and 'chapter' in shots[0]:
   distinct={str(r.get('chapter') or '').strip() for r in shots if str(r.get('chapter') or '').strip()}
   if len(distinct)<3:issue('WARNING','CHAPTER_FIELD_INSUFFICIENT','15 分鐘以上的長片，有填內容的 chapter 少於 3 個')
  auto_reviewer='自動預審（分級規則 v1，使用者授權）'
  for right in rights:
   tier=str(right.get('tier') or '').strip() if 'tier' in right else ''
   reviewer=str(right.get('reviewer') or '').strip()
   if 'tier' in right and tier and tier not in ('T0','T1','T2'):issue('WARNING','RIGHTS_TIER_UNKNOWN',tier)
   if reviewer==auto_reviewer and tier=='T2':issue('WARNING','T2_AUTO_REVIEWER',right.get('asset_id',''))
  hints=('IPCC','中等信心','高信心','低信心','非常可能','信心等級')
  if claims and 'confidence_wording' in claims[0]:
   for claim in claims:
    wording=str(claim.get('confidence_wording') or '').strip()
    text=str(claim.get('claim_text') or '')
    if any(hint in text for hint in hints) and not wording:issue('WARNING','CONFIDENCE_WORDING_MISSING',claim.get('claim_id',''))
    if wording and wording not in text:issue('WARNING','CONFIDENCE_DIRECTION_DROPPED',claim.get('claim_id',''))
  if shots and prev_end!=m.get('target_duration_ms'):issue('BLOCKER','TOTAL_DURATION_MISMATCH',f'{prev_end}!={m.get("target_duration_ms")}')
  if missing_prompt:issue('BLOCKER','PROMPTS_MISSING',f'{missing_prompt} shots missing bilingual prompt')
  if claims_pending:issue('WARNING','SCIENCE_PENDING',f'{claims_pending} review links are not approved')
  if missing_asset:issue('WARNING','MEDIA_PENDING',f'{missing_asset} shot assets not created')
  if rights_pending:issue('WARNING','RIGHTS_PENDING',f'{rights_pending} license links pending')
  if gate in ('production','release'):
   if claims_pending:issue('BLOCKER','SCIENCE_GATE_BLOCKED','Human scientific review pending')
   if missing_asset:issue('BLOCKER','MEDIA_GATE_BLOCKED','Production asset missing')
   if rights_pending:issue('BLOCKER','RIGHTS_GATE_BLOCKED','Unapproved asset rights')
   if bad_evidence:issue('BLOCKER','LICENSE_EVIDENCE_INVALID','Missing proof of rights')
  if gate=='release':
   evidence=project/'reports/release_evidence.json'
   if not evidence.is_file():issue('BLOCKER','RELEASE_EVIDENCE_MISSING','Expert / copyright / render / subtitle approval missing')
   else:
    try:
     ev=load(evidence)
     for key in ('science_editor_approved','media_rights_approved','audio_timing_verified','render_output_verified','subtitle_verified'):
      if ev.get(key) is not True:issue('BLOCKER','RELEASE_SIGNOFF_MISSING',key)
    except Exception:issue('BLOCKER','RELEASE_EVIDENCE_INVALID','Unreadable release evidence')
  stats.update({'mode':'GENERIC_V13','shots':len(shots),'sources':len(sources),'claims':len(claims),'missing_prompts':missing_prompt,'science_pending_links':claims_pending,'missing_assets':missing_asset,'rights_pending':rights_pending})
 stats['original_files_locked']=len(locked)
 status='BLOCKED' if blocks else 'PASS_WITH_WARNINGS' if warns else 'PASS'
 return {'skill_version':VERSION,'project_slug':m.get('project_slug'),'project_kind':kind,'gate':gate,'status':status,'metrics':stats,'blockers':blocks,'warnings':warns,'state':{'current_phase':state.get('current_phase'),'phase_status':state.get('phase_status'),'official_agent_e2e_verified':state.get('official_agent_e2e_verified',False)},'limitations':['Handoff PASS does not imply science accuracy or commercial use rights','Technical smoke render is not actual Claude Code/Codex integration test','Release remains BLOCKED without independent signoff']}

def main():
 ap=argparse.ArgumentParser();ap.add_argument('project');ap.add_argument('--gate',choices=['handoff','poc','production','release'],default='handoff');ap.add_argument('--out');args=ap.parse_args()
 r=audit(Path(args.project),args.gate)
 output=Path(args.out) if args.out else Path(args.project)/('reports/v13_'+args.gate)
 output.mkdir(parents=True,exist_ok=True);dump(output/'audit_v13.json',r)
 lines=['# BlackBear V1.3 '+args.gate+' 品質閘門','',f"**{r['status']}**",'','## 數據']+[f'- {k}: {v}' for k,v in r['metrics'].items()]+['','## 阻擋']+[f"- {a['code']}: {a['message']} ({a['shot_id']})" for a in r['blockers']]+['','## 注意']+[f"- {a['code']}: {a['message']}" for a in r['warnings']]+['','此處的技術通過不等於科學及清權正式批准。']
 (output/'audit_v13.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
 print(f"{r['status']} | {args.gate} | {r['metrics']}")
 return 2 if r['blockers'] else 0
if __name__=='__main__':sys.exit(main())
