#!/usr/bin/env python3
"""BlackBear V1.4 local project lifecycle: init, stage, revise, checkpoint, restore, export.

Stdlib-only. Never edits user-approved original/. No external networks or paid APIs.
Signed preproduction files can be re-signed with revise; silent edits stay blocked.
"""
import argparse, csv, hashlib, json, re, shutil, sys, zipfile
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

VERSION = '1.4.0'
PHASES = ['A', 'B', 'C1', 'C2', 'C2_5', 'C3', 'D', 'E']
PHASE_ARTIFACTS = {
 'A': ['research/brief.md', 'research/sources.csv', 'research/claims.csv'],
 'B': ['script/script.md'],
 'C1': ['visual/style_bible.md'],
 'C2': ['shots.csv'],
 'C2_5': ['research/fact_review.csv', 'assets/rights_decisions.csv'],
 'C3': ['README_Handoff.md', 'CLAUDE.md', 'AGENTS.md'],
 'D': ['production/final_render.mp4', 'reports/production_evidence.json'],
 'E': ['reports/release_evidence.json']}
SNAP_PREFIX = ('project_manifest.json', 'workflow_state.json', 'shots.csv', 'script/', 'research/', 'visual/', 'prompts/', 'assets/', 'README_Handoff.md', 'CLAUDE.md', 'AGENTS.md')
SKIP_SUFFIX = {'.mp4', '.mov', '.zip', '.exe', '.dll', '.pyc', '.woff', '.woff2', '.ttf', '.otf'}
REVISION_LOG = 'state/phase_revisions.jsonl'
TIMING_LOG = 'reports/timing_recalc.jsonl'
AUTO_RIGHTS_REVIEWER = '自動預審（分級規則 v1，使用者授權）'
OPTIONAL_SHOT_COLUMNS = ['speaker', 'beat_id', 'retention_device', 'sync_keyword', 'reality_label']
CHANNEL_BLACKBEAR = 'blackbear-science'

class WorkflowError(Exception):
    pass

def now():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()

def dump(p, v):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(v, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

def load(p):
    return json.loads(p.read_text(encoding='utf-8'))

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def safe_rel(s):
    p = PurePosixPath(str(s).replace('\\', '/'))
    if p.is_absolute() or not p.parts or any(x in ('.', '..') for x in p.parts):
        raise WorkflowError('Unsafe relative path: ' + str(s))
    return p.as_posix()

def within(p, root):
    root = root.resolve()
    v = p.resolve()
    return v == root or root in v.parents

def event(p, kind, details=None):
    path = p / 'state/workflow_events.jsonl'
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('a', encoding='utf-8') as f:
        f.write(json.dumps({'at': now(), 'type': kind, 'details': details or {}}, ensure_ascii=False) + '\n')

def read_jsonl(path):
    if not path.is_file():
        return []
    rows = []
    for line in path.read_text(encoding='utf-8').splitlines():
        if line.strip():
            rows.append(json.loads(line))
    return rows

def append_jsonl(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('a', encoding='utf-8') as f:
        f.write(json.dumps(record, ensure_ascii=False) + '\n')

def phase_artifact_hashes(project, stage):
    out = {}
    for rel in PHASE_ARTIFACTS[stage]:
        p = project / rel
        if p.is_file() and p.stat().st_size > 0:
            out[rel] = sha(p)
    return out

def humor_ratio_from_profile():
    candidates = [
        Path(__file__).resolve().parents[2] / 'profiles' / 'blackbear-science.md',
        Path(__file__).resolve().parents[1] / 'profiles' / 'blackbear-science.md']
    text = None
    for path in candidates:
        if path.is_file():
            text = path.read_text(encoding='utf-8')
            break
    if text is None:
        raise WorkflowError('找不到頻道設定檔 profiles/blackbear-science.md，無法讀取科學與幽默比例')
    match = re.search(r'科學與幽默比例：\s*(\d+\s*:\s*\d+)', text)
    if not match:
        raise WorkflowError('頻道設定檔缺少「科學與幽默比例」')
    return re.sub(r'\s+', '', match.group(1))

def default_state(slug):
    return {'workflow_version': VERSION, 'project_slug': slug, 'phase_status': {s: 'NOT_STARTED' for s in PHASES}, 'current_phase': 'A', 'handoff_verified': False, 'official_agent_e2e_verified': False, 'latest_checkpoint': None, 'history_notes': [], 'phase_revisions': []}

def longform_script():
    return '''# 影片腳本

長片先讀技能倉庫的 `references/longform-beat-sheet.md`、`profiles/blackbear-science.md`、`references/style-guide.md`。
以下是 16:30 節拍範本。字數是預算，不是已寫好的旁白。沒寫完以前不要簽核 B。

## B0 鉤子（0:04–0:40，約 130 字）
（待寫。第一句用「你」，不先說「哈囉，大家好，我是黑熊老師」。）

## B1 承諾與路線圖（0:40–1:25，約 180 字）
（待寫。三拍之後才放開場招呼。埋 2–3 個懸念並寫明兌現時間。）

## Ch1 現場與現象（1:25–4:00，約 660 字）

## Ch2 第一層機制（4:00–6:30，約 640 字）
（約第 5 分鐘標一次 [重啟點]。）

## Ch3 第二層機制／迷思破解（6:30–9:00，約 640 字）

## B-mid 重啟點（9:00–9:30，約 120 字）

## Ch4 台灣在地連結（9:30–12:00，約 640 字）

## Ch5 反轉與高潮（12:00–14:30，約 640 字）

## Ch6 限制與不確定性（14:30–15:30，約 255 字）
（引用機構評估時，保留信心等級與方向。）

## B-end 結尾（15:30–16:24，約 230 字）
（回扣開場。口說「黑熊觀察任務」，並寫進說明欄。保留固定結語。「考考你」可放可不放。）

## 自檢表結果
對照 `references/style-guide.md`。長片與 Shorts 的適用範圍以表上的欄位為準。未填完不能簽核。

## 字數預算
有效字數 ≈（影片秒數 − 片頭片尾 − 刻意留白）× 255 ÷ 60。16:30 約 4,100 字。
'''

def init_project(project, slug, title, duration_ms=20000, fps=30, channel=None):
    if not re.fullmatch(r'[a-z0-9][a-z0-9_\-]{1,70}', slug):
        raise WorkflowError('slug must be 2-71 ASCII lowercase, digits, _ or -')
    if duration_ms <= 0 or fps <= 0:
        raise WorkflowError('positive duration and fps required')
    if duration_ms % 1000 != 0:
        raise WorkflowError('demo default expects whole-second duration')
    if project.exists() and any(project.iterdir()):
        raise WorkflowError('Refuse to init nonempty project: ' + str(project))
    if channel not in (None, CHANNEL_BLACKBEAR):
        raise WorkflowError('未知頻道：' + str(channel))
    project.mkdir(parents=True, exist_ok=True)
    for d in ('state', 'original', 'research', 'script', 'visual', 'prompts', 'assets', 'reports', 'production', 'handoff', 'scripts'):
        (project / d).mkdir(exist_ok=True)
    if channel == CHANNEL_BLACKBEAR:
        ratio = humor_ratio_from_profile()
        width, height = 1920, 1080
        audience = ['國小高年級', '國中', '一般大眾']
    else:
        ratio = '70:30'
        width, height = 3840, 2160
        audience = ['國小高年級', '國中', '一般大眾']
    dump(project / 'project_manifest.json', {
        'project_slug': slug, 'title_zh': title, 'skill_version': VERSION, 'schema_version': '1.4',
        'project_kind': 'generic', 'channel': channel, 'created_on': now()[:10],
        'target_duration_ms': duration_ms, 'timing_source': 'planned',
        'video': {'width': width, 'height': height, 'fps': fps, 'color': 'Rec.709 SDR', 'aspect_ratio': '16:9'},
        'language': 'zh-TW', 'audience': audience, 'science_humor_ratio': ratio,
        'production_release_status': 'NOT_APPROVED'})
    dump(project / 'workflow_state.json', default_state(slug))
    (project / 'research/brief.md').write_text('# 科學研究與企劃\n\n待撰寫。核對資料來源後才能完成 A 階段。\n長片另填懸念與兌現表，見 references/longform-beat-sheet.md。\n', encoding='utf-8')
    if channel == CHANNEL_BLACKBEAR:
        (project / 'script/script.md').write_text(longform_script(), encoding='utf-8')
        (project / 'visual/style_bible.md').write_text(
            '# 視覺規格\n\n待撰寫。真實影像與示意圖需分開標示。\n'
            '長片對照 references/longform-beat-sheet.md、references/fixed-settings.md、references/subtitle-style.md。\n'
            '要求：沒有連續 6 秒資訊量低的畫面。\n', encoding='utf-8')
    else:
        (project / 'script/script.md').write_text('# 影片腳本\n\n待撰寫。勿將推測描述成事實。\n', encoding='utf-8')
        (project / 'visual/style_bible.md').write_text('# 視覺規格\n\n待撰寫。真實影像與示意圖需分開標示。\n', encoding='utf-8')
    tables = {
        'research/sources.csv': ['source_id', 'title', 'url', 'publisher', 'verification_status', 'checked_on'],
        'research/claims.csv': ['claim_id', 'claim_text', 'source_ids', 'evidence_level', 'review_status', 'reviewer', 'review_date', 'confidence_wording'],
        'research/fact_review.csv': ['shot_id', 'claim_ids', 'source_ids', 'status', 'reviewer', 'review_date', 'evidence_note'],
        'research/suspense.csv': ['suspense_id', 'question', 'opened_at', 'payoff_chapter', 'payoff_time', 'condition_to_state'],
        'assets/asset_register.csv': ['asset_id', 'local_path', 'media_type', 'rights_status', 'license_evidence', 'usage_scope'],
        'assets/rights_decisions.csv': ['asset_id', 'asset_file', 'sha256', 'origin', 'license_evidence', 'commercial_use', 'decision', 'reviewer', 'review_date', 'tier', 'attribution_required', 'modifications'],
        'shots.csv': ['shot_id', 'chapter', 'start_ms', 'end_ms', 'duration_ms', 'visual_type', 'visual_description', 'camera_movement', 'narration', 'onscreen_text', 'audio_sfx', 'claim_ids', 'source_ids', 'asset_ids', 'rights_status', 'prompt_zh', 'prompt_en', 'priority', 'status'] + OPTIONAL_SHOT_COLUMNS}
    for rel, fields in tables.items():
        with (project / rel).open('w', encoding='utf-8-sig', newline='') as f:
            csv.writer(f).writerow(fields)
    for template in ('CLAUDE.md', 'AGENTS.md', 'README_Handoff.md'):
        source = Path(__file__).resolve().parents[1] / 'templates' / template
        if source.is_file():
            shutil.copy2(source, project / template)
        else:
            (project / template).write_text('# ' + template + '\nSee scripts/audit_v13.py\n', encoding='utf-8')
    for script in ('workflow_v13.py', 'audit_v13.py', 'audit_v12.py', 'audit_v11.py', 'render_smoke_v13.py', 'validate_handoff.py'):
        shutil.copy2(Path(__file__).resolve().parent / script, project / 'scripts' / script)
    event(project, 'PROJECT_CREATED', {'slug': slug, 'target_duration_ms': duration_ms, 'channel': channel, 'skill_version': VERSION})
    return project

def check_locked(project):
    lock = project / 'reports/original_sha256.txt'
    result = []
    if not lock.exists():
        if any((project / 'original').rglob('*')) and any(x.is_file() for x in (project / 'original').rglob('*')):
            raise WorkflowError('Original source files found but hash lock absent')
        return result
    for row in lock.read_text(encoding='utf-8-sig').splitlines():
        if not row.strip():
            continue
        parts = row.split(maxsplit=1)
        if len(parts) != 2:
            raise WorkflowError('Malformed lock row')
        expect, rel = parts
        p = project / safe_rel(rel)
        if not within(p, project) or not p.is_file() or sha(p) != expect:
            raise WorkflowError('ORIGINAL_CHANGED_OR_MISSING: ' + rel)
        result.append(rel)
    return result

def assert_stage_gate(project, stage, ignore_drift_for=None):
    if stage in ('C2', 'C2_5', 'C3'):
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from audit_v13 import audit
        check = audit(project, 'handoff')
        blockers = check['blockers']
        if ignore_drift_for:
            # 正在重簽的階段，檔案本來就和舊雜湊不同。只略過這個階段的雜湊漂移，修訂鏈斷掉仍然擋下。
            blockers = [b for b in blockers if not (b['code'] == 'PHASE_EVIDENCE_DRIFT' and str(b.get('message', '')).startswith(ignore_drift_for + ':'))]
        if blockers:
            raise WorkflowError('有結構性阻擋，不能簽核：' + ','.join(x['code'] for x in blockers[:8]))
    if stage == 'D':
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from audit_v13 import audit
        if audit(project, 'production')['status'] == 'BLOCKED':
            raise WorkflowError('Production not approved; technical POC must stay separate from official D')
    if stage == 'E':
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from audit_v13 import audit
        if audit(project, 'release')['status'] == 'BLOCKED':
            raise WorkflowError('Release not approved')

def record_revision(project, state, record):
    append_jsonl(project / REVISION_LOG, record)
    state.setdefault('phase_revisions', []).append(record)

def stage_complete(project, stage, evidence):
    state = load(project / 'workflow_state.json')
    if stage not in PHASES:
        raise WorkflowError('Unknown stage: ' + stage)
    idx = PHASES.index(stage)
    for prev in PHASES[:idx]:
        if state['phase_status'].get(prev) != 'COMPLETE':
            raise WorkflowError('Previous phase not complete: ' + prev)
    if state['phase_status'].get(stage) in ('COMPLETE', 'NEEDS_RECHECK'):
        raise WorkflowError('此階段已簽核。若要修改前製檔，請用 revise 寫明修訂原因與審查者，不要另開新專案。')
    check_locked(project)
    rel = safe_rel(evidence)
    p = project / rel
    if not within(p, project) or not p.is_file() or p.stat().st_size < 20:
        raise WorkflowError('Evidence missing, too small or outside project: ' + rel)
    for r in PHASE_ARTIFACTS[stage]:
        q = project / r
        if not q.is_file() or q.stat().st_size == 0:
            raise WorkflowError('Missing required phase artifact: ' + r)
    assert_stage_gate(project, stage)
    artifacts = phase_artifact_hashes(project, stage)
    digest = sha(p)
    record = {
        'at': now(), 'stage': stage, 'revision': 1, 'action': 'initial', 'reason': '初始簽核', 'reviewer': '',
        'evidence_path': rel, 'hash_before': None, 'hash_after': digest,
        'artifact_hashes_before': None, 'artifact_hashes_after': artifacts, 'downstream_marked': []}
    state['phase_status'][stage] = 'COMPLETE'
    state['current_phase'] = PHASES[min(idx + 1, len(PHASES) - 1)]
    state.setdefault('phase_evidence', {})[stage] = {
        'path': rel, 'sha256': digest, 'at': record['at'], 'revision': 1, 'action': 'initial', 'artifact_hashes': artifacts}
    if stage == 'C3':
        state['handoff_verified'] = True
    record_revision(project, state, record)
    dump(project / 'workflow_state.json', state)
    event(project, 'PHASE_COMPLETED', {'stage': stage, 'evidence': rel, 'sha256': digest, 'revision': 1})
    return create_checkpoint(project, label='after_' + stage)

def files_to_snapshot(project):
    for p in sorted(project.rglob('*')):
        if not p.is_file() or p.is_symlink():
            continue
        rel = p.relative_to(project).as_posix()
        if rel.startswith(('state/', 'reports/', 'original/', 'production/', 'handoff/')):
            continue
        if not any(rel == x or (x.endswith('/') and rel.startswith(x)) for x in SNAP_PREFIX):
            continue
        if p.suffix.lower() in SKIP_SUFFIX or p.stat().st_size > 5_000_000:
            continue
        yield rel, p

def create_checkpoint(project, label='manual'):
    check_locked(project)
    base = project / 'state/checkpoints'
    base.mkdir(parents=True, exist_ok=True)
    nums = [int(p.name[3:]) for p in base.iterdir() if p.is_dir() and re.fullmatch(r'cp_\d{4}', p.name)]
    ident = f'cp_{max(nums, default=0) + 1:04d}'
    folder = base / ident
    folder.mkdir()
    data = {}
    for rel, p in files_to_snapshot(project):
        dest = folder / 'files' / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p, dest)
        data[rel] = sha(p)
    manifest = {'checkpoint_id': ident, 'at': now(), 'label': label, 'files': data, 'original_locked': check_locked(project)}
    dump(folder / 'checkpoint.json', manifest)
    s = load(project / 'workflow_state.json')
    s['latest_checkpoint'] = ident
    dump(project / 'workflow_state.json', s)
    event(project, 'CHECKPOINT_CREATED', {'id': ident, 'label': label, 'file_count': len(data)})
    return ident

def restore(project, ident=None, apply=False):
    state = load(project / 'workflow_state.json')
    ident = ident or state.get('latest_checkpoint')
    if not ident or not re.fullmatch(r'cp_\d{4}', ident):
        raise WorkflowError('Invalid checkpoint identifier')
    check_locked(project)
    checkpoint = project / 'state/checkpoints' / ident
    manifest = load(checkpoint / 'checkpoint.json')
    validated = []
    for rel, want in manifest['files'].items():
        safe_rel(rel)
        if rel.startswith(('state/', 'reports/', 'original/', 'production/', 'handoff/')):
            raise WorkflowError('Checkpoint contains forbidden path')
        src = checkpoint / 'files' / rel
        dest = project / rel
        if not within(src, checkpoint) or not within(dest, project) or not src.is_file() or sha(src) != want:
            raise WorkflowError('CHECKPOINT_CORRUPTED: ' + rel)
        validated.append((rel, src, dest))
    report = {'checkpoint': ident, 'mode': 'apply' if apply else 'dry_run', 'files': len(validated), 'modified': [rel for rel, _, dest in validated if not dest.exists() or sha(dest) != manifest['files'][rel]]}
    if not apply:
        return report
    backup = project / 'state/recovery_backups' / now().replace(':', '-')
    for rel, src, dest in validated:
        if dest.exists():
            old = backup / rel
            old.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(dest, old)
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)
    state_restored = load(project / 'workflow_state.json')
    state_restored['latest_checkpoint'] = ident
    dump(project / 'workflow_state.json', state_restored)
    event(project, 'RESTORED_CHECKPOINT', {'checkpoint': ident, 'modified': report['modified'], 'backup': str(backup.relative_to(project))})
    return report

def revise_stage(project, stage, evidence, reason, reviewer):
    """Re-sign one stage. Records reason, reviewer, and before/after hashes. Does not rewrite older log lines."""
    reason = (reason or '').strip()
    reviewer = (reviewer or '').strip()
    if len(reason) < 2:
        raise WorkflowError('修訂原因必填')
    if not reviewer:
        raise WorkflowError('審查者必填')
    if stage not in PHASES:
        raise WorkflowError('未知階段：' + stage)
    state = load(project / 'workflow_state.json')
    status = state['phase_status'].get(stage)
    if status not in ('COMPLETE', 'NEEDS_RECHECK'):
        raise WorkflowError('此階段尚未簽核，請用 complete，不能重簽')
    idx = PHASES.index(stage)
    for prev in PHASES[:idx]:
        if state['phase_status'].get(prev) != 'COMPLETE':
            raise WorkflowError('請先重簽上游階段：' + prev)
    check_locked(project)
    rel = safe_rel(evidence)
    p = project / rel
    if not within(p, project) or not p.is_file() or p.stat().st_size < 20:
        raise WorkflowError('證據檔不存在、太小或不在專案內：' + rel)
    old = state.get('phase_evidence', {}).get(stage, {})
    allowed = set(PHASE_ARTIFACTS[stage])
    if old.get('path'):
        allowed.add(old['path'])
    if rel not in allowed:
        raise WorkflowError('證據檔必須是該階段的產物，或原先簽核的同一個檔案')
    assert_stage_gate(project, stage, ignore_drift_for=stage)
    new_hash = sha(p)
    new_artifacts = phase_artifact_hashes(project, stage)
    old_hash = old.get('sha256')
    old_artifacts = old.get('artifact_hashes') or None
    changed = (old_hash != new_hash) or (bool(old_artifacts) and old_artifacts != new_artifacts)
    prev_rev = int(old.get('revision') or 0)
    revision = (prev_rev + 1) if prev_rev else (2 if old_hash else 1)
    downstream = []
    if changed:
        for later in PHASES[idx + 1:]:
            if state['phase_status'].get(later) in ('COMPLETE', 'NEEDS_RECHECK'):
                state['phase_status'][later] = 'NEEDS_RECHECK'
                downstream.append(later)
        state['handoff_verified'] = False
    state['phase_status'][stage] = 'COMPLETE'
    if stage == 'C3' and not any(state['phase_status'].get(s) == 'NEEDS_RECHECK' for s in PHASES[:idx]):
        state['handoff_verified'] = True
    stamped = now()
    state.setdefault('phase_evidence', {})[stage] = {
        'path': rel, 'sha256': new_hash, 'at': stamped, 'revision': revision, 'action': 'revise',
        'reviewer': reviewer, 'reason': reason, 'artifact_hashes': new_artifacts, 'hash_before': old_hash}
    record = {
        'at': stamped, 'stage': stage, 'revision': revision, 'action': 'revise', 'reason': reason, 'reviewer': reviewer,
        'evidence_path': rel, 'hash_before': old_hash, 'hash_after': new_hash,
        'artifact_hashes_before': old_artifacts, 'artifact_hashes_after': new_artifacts,
        'downstream_marked': downstream}
    record_revision(project, state, record)
    state['current_phase'] = stage
    dump(project / 'workflow_state.json', state)
    event(project, 'PHASE_REVISED', {'stage': stage, 'revision': revision, 'reviewer': reviewer, 'hash_before': old_hash, 'hash_after': new_hash, 'downstream_marked': downstream})
    checkpoint = create_checkpoint(project, label='revise_' + stage)
    return {'stage': stage, 'revision': revision, 'reviewer': reviewer, 'reason': reason, 'hash_before': old_hash, 'hash_after': new_hash, 'downstream_marked': downstream, 'checkpoint': checkpoint}

def recalc_timing(project, reason, reviewer):
    """Point the manifest at the current shot-duration sum after TTS. Does not edit original/ or shots.csv."""
    reason = (reason or '').strip()
    reviewer = (reviewer or '').strip()
    if len(reason) < 2 or not reviewer:
        raise WorkflowError('重算時間需要原因與審查者')
    locked_before = check_locked(project)
    manifest_path = project / 'project_manifest.json'
    manifest = load(manifest_path)
    shots_path = project / 'shots.csv'
    if not shots_path.is_file():
        raise WorkflowError('找不到 shots.csv')
    shots_bytes = shots_path.read_bytes()
    with shots_path.open(encoding='utf-8-sig', newline='') as handle:
        rows = list(csv.DictReader(handle))
    if not rows:
        raise WorkflowError('shots.csv 沒有鏡頭，不能重算時間')
    total = 0
    for row in rows:
        total += int(row['duration_ms'])
    planned = manifest.get('planned_duration_ms', manifest.get('target_duration_ms'))
    record = {
        'at': now(), 'reason': reason, 'reviewer': reviewer,
        'timing_source_before': manifest.get('timing_source'), 'timing_source_after': 'tts_actual',
        'planned_duration_ms': planned, 'previous_target_duration_ms': manifest.get('target_duration_ms'),
        'measured_duration_ms': total}
    append_jsonl(project / TIMING_LOG, record)
    manifest['planned_duration_ms'] = planned
    manifest['target_duration_ms'] = total
    manifest['timing_source'] = 'tts_actual'
    dump(manifest_path, manifest)
    if shots_path.read_bytes() != shots_bytes:
        raise WorkflowError('重算時間不應改寫 shots.csv')
    locked_after = check_locked(project)
    if locked_before != locked_after:
        raise WorkflowError('重算時間不應改動 original/ 雜湊鎖')
    event(project, 'TIMING_RECALCULATED', {'measured_duration_ms': total, 'reviewer': reviewer})
    return record

def import_v12(project):
    check_locked(project)
    if not (project / 'shots.csv').exists():
        raise WorkflowError('Missing shots.csv')
    if (project / 'workflow_state.json').exists():
        raise WorkflowError('Already initialized')
    slug = load(project / 'project_manifest.json')['project_slug']
    s = default_state(slug)
    for p in PHASES[:6]:
        s['phase_status'][p] = 'IMPORTED_UNVERIFIED'
    s['current_phase'] = 'C3'
    s['history_notes'] = ['V1.2 existing A-C3 files imported as non-validated phase completion. Mechanical Nemo v12 gates remain authoritative. Human signoffs are NOT implied.']
    dump(project / 'workflow_state.json', s)
    (project / 'scripts').mkdir(exist_ok=True)
    for script in ('workflow_v13.py', 'audit_v13.py', 'audit_v12.py', 'audit_v11.py', 'render_smoke_v13.py', 'validate_handoff.py'):
        shutil.copy2(Path(__file__).resolve().parent / script, project / 'scripts' / script)
    event(project, 'V12_IMPORTED', {'phase_status': 'IMPORTED_UNVERIFIED', 'rights_approved': False})
    return create_checkpoint(project, 'v12_import_baseline')

def needs_recheck(project):
    state = load(project / 'workflow_state.json')
    return [stage for stage in PHASES if state.get('phase_status', {}).get(stage) == 'NEEDS_RECHECK']

def pack(project, output, include_preview=False):
    pending = needs_recheck(project)
    if pending:
        raise WorkflowError('還有階段需要重檢，不能交接：' + ','.join(pending))
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from audit_v13 import audit
    result = audit(project, 'handoff')
    if result['status'] == 'BLOCKED':
        raise WorkflowError('Handoff blocked: ' + repr(result['blockers'][:4]))
    report = project / 'reports/v13_handoff'
    report.mkdir(parents=True, exist_ok=True)
    dump(report / 'audit_v13.json', result)
    data = []
    for p in sorted(project.rglob('*')):
        if not p.is_file() or p.is_symlink():
            continue
        rel = p.relative_to(project).as_posix()
        if rel.startswith(('state/recovery_backups/', 'handoff/')):
            continue
        if p.suffix.lower() in ('.pyc', '.zip'):
            continue
        if '/__pycache__/' in rel:
            continue
        if p.suffix.lower() in ('.mp4', '.mov') and not include_preview:
            continue
        data.append((rel, p))
    checks = {rel: sha(p) for rel, p in data}
    content = json.dumps({'skill_version': VERSION, 'project_slug': load(project / 'project_manifest.json').get('project_slug'), 'files': checks}, ensure_ascii=False, indent=2) + '\n'
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for rel, p in data:
            z.write(p, rel)
        z.writestr('HANDOFF_CHECKSUMS.json', content)
    with zipfile.ZipFile(output) as z:
        if z.testzip():
            raise WorkflowError('ZIP integrity failed')
        chk = json.loads(z.read('HANDOFF_CHECKSUMS.json'))
        for rel, h in chk['files'].items():
            if hashlib.sha256(z.read(rel)).hexdigest() != h:
                raise WorkflowError('ZIP content sha mismatch ' + rel)
    event(project, 'HANDOFF_EXPORTED', {'zip': str(output), 'files': len(data), 'status': result['status']})
    return {'file': str(output), 'files': len(data), 'size': output.stat().st_size, 'status': result['status']}

def main():
    ap = argparse.ArgumentParser(description='BlackBear V1.4 workflow manager')
    sp = ap.add_subparsers(dest='command', required=True)
    s = sp.add_parser('init')
    s.add_argument('project')
    s.add_argument('--slug', required=True)
    s.add_argument('--title', required=True)
    s.add_argument('--duration-ms', type=int, default=None)
    s.add_argument('--fps', type=int, default=30)
    s.add_argument('--channel', choices=[CHANNEL_BLACKBEAR])
    s = sp.add_parser('import-v12')
    s.add_argument('project')
    s = sp.add_parser('status')
    s.add_argument('project')
    s = sp.add_parser('complete')
    s.add_argument('project')
    s.add_argument('--stage', required=True, choices=PHASES)
    s.add_argument('--evidence', required=True)
    s = sp.add_parser('revise')
    s.add_argument('project')
    s.add_argument('--stage', required=True, choices=PHASES)
    s.add_argument('--evidence', required=True)
    s.add_argument('--reason', required=True)
    s.add_argument('--reviewer', required=True)
    s = sp.add_parser('recalc-timing')
    s.add_argument('project')
    s.add_argument('--reason', required=True)
    s.add_argument('--reviewer', required=True)
    s = sp.add_parser('checkpoint')
    s.add_argument('project')
    s.add_argument('--label', default='manual')
    s = sp.add_parser('restore')
    s.add_argument('project')
    s.add_argument('--checkpoint')
    s.add_argument('--apply', action='store_true')
    s = sp.add_parser('pack')
    s.add_argument('project')
    s.add_argument('--out', required=True)
    s.add_argument('--include-preview', action='store_true')
    args = ap.parse_args()
    p = Path(args.project).resolve()
    try:
        if args.command == 'init':
            duration = args.duration_ms
            if duration is None:
                duration = 990000 if args.channel == CHANNEL_BLACKBEAR else 20000
            value = {'project': str(init_project(p, args.slug, args.title, duration, args.fps, channel=args.channel))}
        elif args.command == 'import-v12':
            value = {'checkpoint': import_v12(p)}
        elif args.command == 'status':
            value = {'state': load(p / 'workflow_state.json'), 'original_files_checked': check_locked(p), 'needs_recheck': needs_recheck(p)}
        elif args.command == 'complete':
            value = {'checkpoint': stage_complete(p, args.stage, args.evidence), 'stage': args.stage}
        elif args.command == 'revise':
            value = revise_stage(p, args.stage, args.evidence, args.reason, args.reviewer)
        elif args.command == 'recalc-timing':
            value = recalc_timing(p, args.reason, args.reviewer)
        elif args.command == 'checkpoint':
            value = {'checkpoint': create_checkpoint(p, args.label)}
        elif args.command == 'restore':
            value = restore(p, args.checkpoint, args.apply)
        else:
            value = pack(p, args.out, args.include_preview)
        print(json.dumps(value, ensure_ascii=False, indent=2))
    except (WorkflowError, OSError, ValueError, KeyError, json.JSONDecodeError) as ex:
        print('WORKFLOW_ERROR: ' + str(ex), file=sys.stderr)
        return 2
    return 0

if __name__ == '__main__':
    sys.exit(main())
