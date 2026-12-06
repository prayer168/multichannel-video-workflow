#!/usr/bin/env python3
"""BlackBear V1.4 local project lifecycle: init, stage, revise, retime, checkpoint, safe restore, export.
Stdlib-only; never edits user-approved original/; no external networks or paid APIs.
"""
import argparse,csv,hashlib,json,re,shutil,sys,zipfile
from datetime import datetime,timezone
from pathlib import Path,PurePosixPath

VERSION='1.4.0'
AUTO_REVIEWER='自動預審（分級規則 v1，使用者授權）'
PHASES=['A','B','C1','C2','C2_5','C3','D','E']
PHASE_ARTIFACTS={
 'A':['research/brief.md','research/sources.csv','research/claims.csv'],
 'B':['script/script.md'],
 'C1':['visual/style_bible.md'],
 'C2':['shots.csv'],
 'C2_5':['research/fact_review.csv','assets/rights_decisions.csv'],
 'C3':['README_Handoff.md','CLAUDE.md','AGENTS.md'],
 'D':['production/final_render.mp4','reports/production_evidence.json'],
 'E':['reports/release_evidence.json']}
SNAP_PREFIX=('project_manifest.json','workflow_state.json','shots.csv','script/','research/','visual/','prompts/','assets/','README_Handoff.md','CLAUDE.md','AGENTS.md')
SKIP_SUFFIX={'.mp4','.mov','.zip','.exe','.dll','.pyc','.woff','.woff2','.ttf','.otf'}

class WorkflowError(Exception):pass

def now():return datetime.now(timezone.utc).replace(microsecond=0).isoformat()
def dump(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def load(p):return json.loads(p.read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def safe_rel(s):
 p=PurePosixPath(str(s).replace('\\','/'))
 if p.is_absolute() or not p.parts or any(x in ('.','..') for x in p.parts):raise WorkflowError('Unsafe relative path: '+str(s))
 return p.as_posix()
def within(p,root):
 root=root.resolve(); v=p.resolve();return v==root or root in v.parents

def event(p,kind,details=None):
 path=p/'state/workflow_events.jsonl';path.parent.mkdir(parents=True,exist_ok=True)
 with path.open('a',encoding='utf-8') as f:f.write(json.dumps({'at':now(),'type':kind,'details':details or {}},ensure_ascii=False)+'\n')

def default_state(slug):
 return {'workflow_version':VERSION,'project_slug':slug,'phase_status':{s:'NOT_STARTED' for s in PHASES},'current_phase':'A','handoff_verified':False,'official_agent_e2e_verified':False,'latest_checkpoint':None,'history_notes':[]}

def artifact_hashes(project,stage,evidence_rel):
 rels=list(PHASE_ARTIFACTS.get(stage,[]))
 if evidence_rel not in rels:rels.append(evidence_rel)
 out={}
 for rel in rels:
  p=project/rel
  if p.is_file() and not str(rel).startswith('original/'):out[rel]=sha(p)
 return out

def append_jsonl(project,record):
 path=project/'state'/'revisions.jsonl';path.parent.mkdir(parents=True,exist_ok=True)
 with path.open('a',encoding='utf-8') as f:f.write(json.dumps(record,ensure_ascii=False)+'\n')

def channel_science_humor_ratio(channel):
 profile=Path(__file__).resolve().parents[2]/'profiles'/f'{channel}.md'
 if not profile.is_file():raise WorkflowError('找不到頻道設定檔：'+channel)
 for line in profile.read_text(encoding='utf-8').splitlines():
  if 'science_humor_ratio:' in line:return line.split(':',1)[1].strip()
 raise WorkflowError('頻道設定檔沒有 science_humor_ratio：'+channel)

def require_revision_note(reason,reviewer):
 reason=(reason or '').strip();reviewer=(reviewer or '').strip()
 if len(reason)<4:raise WorkflowError('修訂原因至少要 4 個字，並說明改了什麼')
 if not reviewer or reviewer.casefold() in {'todo','tbd','n/a','na','none'} or reviewer in {'待填','自動'}:
  raise WorkflowError('重簽必須寫明審查者，不能空白或用佔位字')
 return reason,reviewer

CHAPTER_OUTLINE='''# 章節範本（自然教室長片）

本檔由 `init --channel blackbear-science` 產生，對照倉庫的 `references/longform-beat-sheet.md`。時間是 16:30 的規劃值，可在 15:00–18:00 伸縮。這裡沒有科學事實。

| 時間 | 段 | 長度 | 本集要寫的一句話 |
|---|---|---|---|
| 0:00–0:04 | 熊掌片頭 | 4 秒 | （無旁白） |
| 0:04–0:40 | B0 鉤子 | 36 秒 | 第一句用「你」，不先自我介紹 |
| 0:40–1:25 | B1 承諾與路線圖 | 45 秒 | 招呼放這裡，不放第一句 |
| 1:25–4:00 | Ch1 現場與現象 | 2:35 | |
| 4:00–6:30 | Ch2 第一層機制 | 2:30 | |
| 6:30–9:00 | Ch3 第二層機制／迷思破解 | 2:30 | |
| 9:00–9:30 | B-mid 重啟點 | 30 秒 | 約每 5 分鐘一次 |
| 9:30–12:00 | Ch4 台灣在地連結 | 2:30 | |
| 12:00–14:30 | Ch5 反轉與高潮 | 2:30 | |
| 14:30–15:30 | Ch6 限制與不確定性 | 60 秒 | 機構評估要保留信心方向 |
| 15:30–16:24 | B-end 結尾 | 54 秒 | 口說黑熊觀察任務；保留固定結語 |
| 16:24–16:30 | 熊掌片尾 | 6 秒 | （無旁白；YouTube 章節不另列片尾） |

懸念與兌現（至少 3 個；最長延後不超過 8 分鐘）：

| 懸念 | 埋下時間 | 兌現段落 | 兌現時間 |
|---|---|---|---|
| | | | |
| | | | |
| | | | |
'''

def init_project(project,slug,title,duration_ms=None,fps=30,channel=None):
 if channel not in (None,'blackbear-science'):raise WorkflowError('目前只內建頻道 blackbear-science')
 if duration_ms is None:duration_ms=990000 if channel=='blackbear-science' else 20000
 if not re.fullmatch(r'[a-z0-9][a-z0-9_\-]{1,70}',slug):raise WorkflowError('slug must be 2-71 ASCII lowercase, digits, _ or -')
 if duration_ms<=0 or fps<=0:raise WorkflowError('positive duration and fps required')
 if duration_ms % 1000 !=0:raise WorkflowError('demo default expects whole-second duration')
 if project.exists() and any(project.iterdir()):raise WorkflowError('Refuse to init nonempty project: '+str(project))
 project.mkdir(parents=True,exist_ok=True)
 for d in ('state','original','research','script','visual','prompts','assets','reports','production','handoff','scripts'):(project/d).mkdir(exist_ok=True)
 width,height=(1920,1080) if channel=='blackbear-science' else (3840,2160)
 ratio=channel_science_humor_ratio(channel) if channel else '未指定（依頻道設定檔；自然教室不固定 70:30）'
 manifest={'project_slug':slug,'title_zh':title,'skill_version':VERSION,'schema_version':'1.4','project_kind':'generic','created_on':now()[:10],'target_duration_ms':duration_ms,'timing_source':'planned','video':{'width':width,'height':height,'fps':fps,'color':'Rec.709 SDR','aspect_ratio':'16:9'},'language':'zh-TW','audience':['國小高年級','國中','一般大眾'],'science_humor_ratio':ratio,'production_release_status':'NOT_APPROVED'}
 if channel:manifest['channel']=channel
 dump(project/'project_manifest.json',manifest)
 dump(project/'workflow_state.json',default_state(slug))
 (project/'research/brief.md').write_text('# 科學研究與企劃\n\n待撰寫。核對資料來源後才能完成 A 階段。\n',encoding='utf-8')
 (project/'script/script.md').write_text('# 影片腳本\n\n待撰寫。勿將推測描述成事實。\n',encoding='utf-8')
 (project/'visual/style_bible.md').write_text('# 視覺規格\n\n待撰寫。真實影像與示意圖需分開標示。\n',encoding='utf-8')
 tables={
 'research/sources.csv':['source_id','title','url','publisher','verification_status','checked_on'],
 'research/claims.csv':['claim_id','claim_text','source_ids','evidence_level','review_status','reviewer','review_date','confidence_wording'],
 'research/fact_review.csv':['shot_id','claim_ids','source_ids','status','reviewer','review_date','evidence_note'],
 'assets/asset_register.csv':['asset_id','local_path','media_type','rights_status','license_evidence','usage_scope'],
 'assets/rights_decisions.csv':['asset_id','asset_file','sha256','origin','license_evidence','commercial_use','decision','reviewer','review_date','tier','attribution_required','modifications'],
 'shots.csv':['shot_id','chapter','start_ms','end_ms','duration_ms','visual_type','visual_description','camera_movement','narration','onscreen_text','audio_sfx','claim_ids','source_ids','asset_ids','rights_status','prompt_zh','prompt_en','priority','status','speaker','beat_id','retention_device','sync_keyword','footage_kind']}
 for rel,fields in tables.items():
  with (project/rel).open('w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerow(fields)
 for template in ('CLAUDE.md','AGENTS.md','README_Handoff.md'):
  source=Path(__file__).resolve().parents[1]/'templates'/template
  if source.is_file():shutil.copy2(source,project/template)
  else:(project/template).write_text('# '+template+'\nSee scripts/audit_v13.py\n',encoding='utf-8')
 for script in ('workflow_v13.py','audit_v13.py','audit_v12.py','audit_v11.py','render_smoke_v13.py','validate_handoff.py'):
  shutil.copy2(Path(__file__).resolve().parent/script,project/'scripts'/script)
 if channel=='blackbear-science':(project/'script'/'chapter_outline.md').write_text(CHAPTER_OUTLINE,encoding='utf-8')
 event(project,'PROJECT_CREATED',{'slug':slug,'target_duration_ms':duration_ms,'channel':channel,'timing_source':'planned'})
 return project

def check_locked(project):
 lock=project/'reports/original_sha256.txt'; result=[]
 if not lock.exists():
  if any((project/'original').rglob('*')) and any(x.is_file() for x in (project/'original').rglob('*')):
   raise WorkflowError('Original source files found but hash lock absent')
  return result
 for row in lock.read_text(encoding='utf-8-sig').splitlines():
  if not row.strip():continue
  parts=row.split(maxsplit=1)
  if len(parts)!=2:raise WorkflowError('Malformed lock row')
  expect,rel=parts;p=project/safe_rel(rel)
  if not within(p,project) or not p.is_file() or sha(p)!=expect:raise WorkflowError('ORIGINAL_CHANGED_OR_MISSING: '+rel)
  result.append(rel)
 return result

def stage_complete(project,stage,evidence):
 state=load(project/'workflow_state.json');
 if stage not in PHASES:raise WorkflowError('Unknown stage: '+stage)
 idx=PHASES.index(stage)
 for prev in PHASES[:idx]:
  if state['phase_status'].get(prev)!='COMPLETE':raise WorkflowError('Previous phase not complete: '+prev)
 if state['phase_status'].get(stage)=='COMPLETE':raise WorkflowError('階段已簽核。修改前製檔後請用 revise 帶版本註記重簽（原因、審查者、修改前後雜湊），不要另開專案重跑')
 if state['phase_status'].get(stage)=='NEEDS_RECHECK':raise WorkflowError('此階段已標成需要重檢。請用 revise 重簽，complete 不能蓋過簽核紀錄')
 check_locked(project)
 rel=safe_rel(evidence);p=project/rel
 if not within(p,project) or not p.is_file() or p.stat().st_size<20:raise WorkflowError('Evidence missing, too small or outside project: '+rel)
 for r in PHASE_ARTIFACTS[stage]:
  q=project/r
  if not q.is_file() or q.stat().st_size==0:raise WorkflowError('Missing required phase artifact: '+r)
 if stage in ('C2','C2_5','C3'):
  sys.path.insert(0,str(Path(__file__).resolve().parent))
  from audit_v13 import audit
  check=audit(project,'handoff')
  if check['status']=='BLOCKED':raise WorkflowError('Cannot approve phase with structural blockers: '+','.join(x['code'] for x in check['blockers'][:5]))
 if stage=='D':
  sys.path.insert(0,str(Path(__file__).resolve().parent))
  from audit_v13 import audit
  if audit(project,'production')['status']=='BLOCKED':raise WorkflowError('Production not approved; technical POC must stay separate from official D')
 if stage=='E':
  sys.path.insert(0,str(Path(__file__).resolve().parent))
  from audit_v13 import audit
  if audit(project,'release')['status']=='BLOCKED':raise WorkflowError('Release not approved')
 digest=sha(p);signed_at=now();hashes=artifact_hashes(project,stage,rel)
 state['phase_status'][stage]='COMPLETE';state['current_phase']=PHASES[min(idx+1,len(PHASES)-1)]
 state.setdefault('phase_evidence',{})[stage]={'path':rel,'sha256':digest,'initial_sha256':digest,'at':signed_at,'artifact_hashes':hashes}
 if stage=='C3':state['handoff_verified']=True
 record={'type':'sign','stage':stage,'evidence':rel,'sha256':digest,'at':signed_at,'artifact_hashes':hashes}
 state.setdefault('audit_log',[]).append(record)
 dump(project/'workflow_state.json',state);append_jsonl(project,record)
 event(project,'PHASE_COMPLETED',{'stage':stage,'evidence':rel,'sha256':digest})
 return create_checkpoint(project,label='after_'+stage)

def revise_stage(project,stage,evidence,reason,reviewer):
 reason,reviewer=require_revision_note(reason,reviewer)
 state=load(project/'workflow_state.json')
 if stage not in PHASES:raise WorkflowError('Unknown stage: '+stage)
 idx=PHASES.index(stage)
 status_now=state['phase_status'].get(stage)
 if status_now not in ('COMPLETE','NEEDS_RECHECK'):raise WorkflowError('只能重簽已完成或待重檢的階段，目前是 '+str(status_now))
 for prev in PHASES[:idx]:
  if state['phase_status'].get(prev)!='COMPLETE':raise WorkflowError('請先重簽上游階段：'+prev)
 check_locked(project)
 rel=safe_rel(evidence);p=project/rel
 if rel.startswith('original/'):raise WorkflowError('不能改 original/ 的雜湊鎖')
 if not within(p,project) or not p.is_file() or p.stat().st_size<20:raise WorkflowError('Evidence missing, too small or outside project: '+rel)
 if stage in ('C2','C2_5','C3','D','E'):
  sys.path.insert(0,str(Path(__file__).resolve().parent))
  from audit_v13 import audit
  gate='release' if stage=='E' else 'production' if stage=='D' else 'handoff'
  check=audit(project,gate)
  ignore={'PHASE_EVIDENCE_DRIFT','STAGE_NEEDS_RECHECK','REVISION_TRAIL_MISSING','REVISION_CHAIN_BROKEN','REVISION_LOG_MISMATCH'}
  bad=[b for b in check['blockers'] if b['code'] not in ignore]
  if bad:raise WorkflowError('結構問題尚未排除：'+','.join(x['code'] for x in bad[:5]))
 entry=state.get('phase_evidence',{}).get(stage) or {}
 before=entry.get('sha256')
 if not before:raise WorkflowError('沒有先前的簽核雜湊，不能重簽')
 before_artifacts=dict(entry.get('artifact_hashes') or {})
 after=sha(p);after_artifacts=artifact_hashes(project,stage,rel)
 marked=[]
 for later in PHASES[idx+1:]:
  if state['phase_status'].get(later) in ('COMPLETE','NEEDS_RECHECK'):marked.append(later)
 signed_at=now()
 record={'type':'revise','stage':stage,'evidence':rel,'reason':reason,'reviewer':reviewer,'before_sha256':before,'after_sha256':after,'artifacts_before':before_artifacts,'artifacts_after':after_artifacts,'subsequent_marked':marked,'at':signed_at}
 state.setdefault('audit_log',[]).append(record)
 initial=entry.get('initial_sha256') or before
 state.setdefault('phase_evidence',{})[stage]={'path':rel,'sha256':after,'initial_sha256':initial,'at':signed_at,'artifact_hashes':after_artifacts}
 state['phase_status'][stage]='COMPLETE'
 for later in marked:state['phase_status'][later]='NEEDS_RECHECK'
 state['handoff_verified']=all(state['phase_status'].get(s)=='COMPLETE' for s in ('A','B','C1','C2','C2_5','C3'))
 for item in PHASES:
  if state['phase_status'].get(item)=='NEEDS_RECHECK':
   state['current_phase']=item;break
 else:
  state['current_phase']=PHASES[min(idx+1,len(PHASES)-1)]
 dump(project/'workflow_state.json',state);append_jsonl(project,record)
 event(project,'PHASE_REVISED',{'stage':stage,'reason':reason,'reviewer':reviewer,'before_sha256':before,'after_sha256':after,'subsequent_marked':marked})
 return create_checkpoint(project,label='revise_'+stage)

def read_table(path):
 with path.open(encoding='utf-8-sig',newline='') as f:
  reader=csv.DictReader(f);return list(reader.fieldnames or []),list(reader)

def write_table(path,fields,rows):
 with path.open('w',encoding='utf-8-sig',newline='') as f:
  writer=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');writer.writeheader()
  for row in rows:writer.writerow({key:row.get(key,'') for key in fields})

def retime_project(project,csv_path,note='',source='tts_actual'):
 if source not in ('planned','tts_actual'):raise WorkflowError('timing_source 只能是 planned 或 tts_actual')
 check_locked(project)
 csv_path=Path(csv_path)
 if not csv_path.is_file():raise WorkflowError('找不到鏡長表：'+str(csv_path))
 fields,rows=read_table(project/'shots.csv')
 if not rows or 'shot_id' not in fields:raise WorkflowError('shots.csv 沒有鏡頭可重算')
 supplied_fields,supplied=read_table(csv_path)
 if 'shot_id' not in supplied_fields or 'duration_ms' not in supplied_fields:raise WorkflowError('鏡長表需要 shot_id 與 duration_ms')
 durations={}
 for item in supplied:
  sid=(item.get('shot_id') or '').strip()
  if not sid:continue
  try:dur=int(item['duration_ms'])
  except (TypeError,ValueError):raise WorkflowError('鏡長必須是整數毫秒：'+sid)
  if dur<=0:raise WorkflowError('鏡長必須是正整數：'+sid)
  durations[sid]=dur
 known={row.get('shot_id') for row in rows}
 unknown=sorted(set(durations)-known)
 if unknown:raise WorkflowError('未知鏡頭：'+','.join(unknown))
 cursor=0;changes=[]
 for row in rows:
  sid=row.get('shot_id')
  old=(row.get('start_ms'),row.get('end_ms'),row.get('duration_ms'))
  dur=durations.get(sid,int(row['duration_ms']))
  row['start_ms']=str(cursor);row['end_ms']=str(cursor+dur);row['duration_ms']=str(dur)
  changes.append({'shot_id':sid,'before_ms':old,'after_ms':dur});cursor+=dur
 for row in rows:
  rel=str(row.get('asset_file') or row.get('local_path') or '')
  if rel.replace('\\','/').startswith('original/'):raise WorkflowError('重算時間不能改到 original/')
 write_table(project/'shots.csv',fields,rows)
 manifest=load(project/'project_manifest.json')
 old_target=manifest.get('target_duration_ms')
 manifest['target_duration_ms']=cursor;manifest['timing_source']=source
 dump(project/'project_manifest.json',manifest)
 report={'at':now(),'timing_source':source,'note':note or '','old_target_duration_ms':old_target,'new_target_duration_ms':cursor,'shots':changes,'original_untouched':True}
 dump(project/'reports'/'timing_recalc.json',report)
 path=project/'state'/'timing_revisions.jsonl';path.parent.mkdir(parents=True,exist_ok=True)
 with path.open('a',encoding='utf-8') as f:f.write(json.dumps(report,ensure_ascii=False)+'\n')
 event(project,'TIMING_RECALCULATED',{'timing_source':source,'old_target_duration_ms':old_target,'new_target_duration_ms':cursor})
 return report

def files_to_snapshot(project):
 for p in sorted(project.rglob('*')):
  if not p.is_file() or p.is_symlink():continue
  rel=p.relative_to(project).as_posix()
  if rel.startswith(('state/','reports/','original/','production/','handoff/')):continue
  if not any(rel==x or (x.endswith('/') and rel.startswith(x)) for x in SNAP_PREFIX):continue
  if p.suffix.lower() in SKIP_SUFFIX or p.stat().st_size>5_000_000:continue
  yield rel,p

def create_checkpoint(project,label='manual'):
 check_locked(project)
 base=project/'state/checkpoints';base.mkdir(parents=True,exist_ok=True)
 nums=[int(p.name[3:]) for p in base.iterdir() if p.is_dir() and re.fullmatch(r'cp_\d{4}',p.name)]
 ident=f'cp_{max(nums,default=0)+1:04d}'; folder=base/ident; folder.mkdir()
 data={}
 for rel,p in files_to_snapshot(project):
  dest=folder/'files'/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,dest)
  data[rel]=sha(p)
 manifest={'checkpoint_id':ident,'at':now(),'label':label,'files':data,'original_locked':check_locked(project)}
 dump(folder/'checkpoint.json',manifest)
 s=load(project/'workflow_state.json');s['latest_checkpoint']=ident;dump(project/'workflow_state.json',s)
 event(project,'CHECKPOINT_CREATED',{'id':ident,'label':label,'file_count':len(data)})
 return ident

def restore(project,ident=None,apply=False):
 state=load(project/'workflow_state.json');ident=ident or state.get('latest_checkpoint')
 if not ident or not re.fullmatch(r'cp_\d{4}',ident):raise WorkflowError('Invalid checkpoint identifier')
 check_locked(project)
 checkpoint=project/'state/checkpoints'/ident
 manifest=load(checkpoint/'checkpoint.json')
 validated=[]
 for rel,want in manifest['files'].items():
  safe_rel(rel)
  if rel.startswith(('state/','reports/','original/','production/','handoff/')):raise WorkflowError('Checkpoint contains forbidden path')
  src=checkpoint/'files'/rel;dest=project/rel
  if not within(src,checkpoint) or not within(dest,project) or not src.is_file() or sha(src)!=want:raise WorkflowError('CHECKPOINT_CORRUPTED: '+rel)
  validated.append((rel,src,dest))
 report={'checkpoint':ident,'mode':'apply' if apply else 'dry_run','files':len(validated),'modified':[rel for rel,_,dest in validated if not dest.exists() or sha(dest)!=manifest['files'][rel]]}
 if not apply:return report
 backup=project/'state/recovery_backups'/now().replace(':','-')
 for rel,src,dest in validated:
  if dest.exists():
   old=backup/rel;old.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(dest,old)
  dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dest)
 state_restored=load(project/'workflow_state.json');state_restored['latest_checkpoint']=ident;dump(project/'workflow_state.json',state_restored)
 event(project,'RESTORED_CHECKPOINT',{'checkpoint':ident,'modified':report['modified'],'backup':str(backup.relative_to(project))})
 return report

def import_v12(project):
 check_locked(project)
 if not (project/'shots.csv').exists():raise WorkflowError('Missing shots.csv')
 if (project/'workflow_state.json').exists():raise WorkflowError('Already initialized')
 slug=load(project/'project_manifest.json')['project_slug']
 s=default_state(slug)
 for p in PHASES[:6]:s['phase_status'][p]='IMPORTED_UNVERIFIED'
 s['current_phase']='C3';s['history_notes']=['V1.2 existing A-C3 files imported as non-validated phase completion. Mechanical Nemo v12 gates remain authoritative. Human signoffs are NOT implied.']
 dump(project/'workflow_state.json',s)
 (project/'scripts').mkdir(exist_ok=True)
 for script in ('workflow_v13.py','audit_v13.py','audit_v12.py','audit_v11.py','render_smoke_v13.py','validate_handoff.py'):
  shutil.copy2(Path(__file__).resolve().parent/script,project/'scripts'/script)
 event(project,'V12_IMPORTED',{'phase_status':'IMPORTED_UNVERIFIED','rights_approved':False})
 return create_checkpoint(project,'v12_import_baseline')

def pack(project,output,include_preview=False):
 sys.path.insert(0,str(Path(__file__).resolve().parent));from audit_v13 import audit
 result=audit(project,'handoff');
 if result['status']=='BLOCKED':raise WorkflowError('Handoff blocked: '+repr(result['blockers'][:4]))
 report=project/'reports/v13_handoff';report.mkdir(parents=True,exist_ok=True)
 dump(report/'audit_v13.json',result)
 data=[]
 for p in sorted(project.rglob('*')):
  if not p.is_file() or p.is_symlink():continue
  rel=p.relative_to(project).as_posix()
  if rel.startswith(('state/recovery_backups/','handoff/')):continue
  if p.suffix.lower() in ('.pyc','.zip'):continue
  if '/__pycache__/' in rel:continue
  if p.suffix.lower() in ('.mp4','.mov') and not include_preview:continue
  data.append((rel,p))
 checks={rel:sha(p) for rel,p in data}
 content=json.dumps({'skill_version':VERSION,'project_slug':load(project/'project_manifest.json').get('project_slug'),'files':checks},ensure_ascii=False,indent=2)+'\n'
 output=Path(output);output.parent.mkdir(parents=True,exist_ok=True)
 with zipfile.ZipFile(output,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
  for rel,p in data:z.write(p,rel)
  z.writestr('HANDOFF_CHECKSUMS.json',content)
 with zipfile.ZipFile(output) as z:
  if z.testzip():raise WorkflowError('ZIP integrity failed')
  chk=json.loads(z.read('HANDOFF_CHECKSUMS.json'))
  for rel,h in chk['files'].items():
   if hashlib.sha256(z.read(rel)).hexdigest()!=h:raise WorkflowError('ZIP content sha mismatch '+rel)
 event(project,'HANDOFF_EXPORTED',{'zip':str(output),'files':len(data),'status':result['status']})
 return {'file':str(output),'files':len(data),'size':output.stat().st_size,'status':result['status']}

def main():
 ap=argparse.ArgumentParser(description='BlackBear V1.4 workflow manager');sp=ap.add_subparsers(dest='command',required=True)
 s=sp.add_parser('init');s.add_argument('project');s.add_argument('--slug',required=True);s.add_argument('--title',required=True);s.add_argument('--duration-ms',type=int,default=None);s.add_argument('--fps',type=int,default=30);s.add_argument('--channel',choices=['blackbear-science'])
 s=sp.add_parser('import-v12');s.add_argument('project')
 s=sp.add_parser('status');s.add_argument('project')
 s=sp.add_parser('complete');s.add_argument('project');s.add_argument('--stage',required=True,choices=PHASES);s.add_argument('--evidence',required=True)
 s=sp.add_parser('revise');s.add_argument('project');s.add_argument('--stage',required=True,choices=PHASES);s.add_argument('--evidence',required=True);s.add_argument('--reason',required=True);s.add_argument('--reviewer',required=True)
 s=sp.add_parser('retime');s.add_argument('project');s.add_argument('--csv',required=True);s.add_argument('--note',default='');s.add_argument('--source',default='tts_actual',choices=['planned','tts_actual'])
 s=sp.add_parser('checkpoint');s.add_argument('project');s.add_argument('--label',default='manual')
 s=sp.add_parser('restore');s.add_argument('project');s.add_argument('--checkpoint');s.add_argument('--apply',action='store_true')
 s=sp.add_parser('pack');s.add_argument('project');s.add_argument('--out',required=True);s.add_argument('--include-preview',action='store_true')
 args=ap.parse_args(); p=Path(args.project).resolve()
 try:
  if args.command=='init':value={'project':str(init_project(p,args.slug,args.title,args.duration_ms,args.fps,args.channel))}
  elif args.command=='import-v12':value={'checkpoint':import_v12(p)}
  elif args.command=='status':value={'state':load(p/'workflow_state.json'),'original_files_checked':check_locked(p)}
  elif args.command=='complete':value={'checkpoint':stage_complete(p,args.stage,args.evidence),'stage':args.stage}
  elif args.command=='revise':value={'checkpoint':revise_stage(p,args.stage,args.evidence,args.reason,args.reviewer),'stage':args.stage}
  elif args.command=='retime':value=retime_project(p,args.csv,args.note,args.source)
  elif args.command=='checkpoint':value={'checkpoint':create_checkpoint(p,args.label)}
  elif args.command=='restore':value=restore(p,args.checkpoint,args.apply)
  else:value=pack(p,args.out,args.include_preview)
  print(json.dumps(value,ensure_ascii=False,indent=2))
 except (WorkflowError,OSError,ValueError,KeyError,json.JSONDecodeError) as ex:
  print('WORKFLOW_ERROR: '+str(ex),file=sys.stderr);return 2
 return 0
if __name__=='__main__':sys.exit(main())
