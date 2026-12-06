#!/usr/bin/env python3
"""V1.4：選用欄位相容、警告不擋關、修訂重簽。不需要外部示範專案。"""
import csv, hashlib, json, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from workflow_v13 import init_project, stage_complete, revise_stage, retime_project, WorkflowError, load, sha
from audit_v13 import audit

def write_csv(path, fields, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding='utf-8-sig', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for row in rows:
            writer.writerow({key: row.get(key, '') for key in fields})

def build(root, duration=20000, narrations=None, durations=None, chapters=None, shot_extra=True, rights_extra=True, claim_column=True, claim_text='海水會流動', confidence='', tier='T0', reviewer='黑熊老師'):
    init_project(root, 'sample_video', '測試題', duration)
    asset = root / 'assets' / 'clip.bin'
    asset.write_bytes(b'asset-bytes-v14\n')
    digest = hashlib.sha256(asset.read_bytes()).hexdigest()
    if narrations is None:
        narrations = ['測' * 32, '測' * 32, '測' * 33]
    if durations is None:
        durations = [6000, 6000, 8000]
    if chapters is None:
        chapters = ['鉤子', '機制', '結尾']
    if sum(durations) != duration:
        raise AssertionError('鏡長總和必須等於目標時長')
    shots = []
    cursor = 0
    for index, (dur, narr, chapter) in enumerate(zip(durations, narrations, chapters), 1):
        row = {
            'shot_id': f'S{index:02d}', 'chapter': chapter, 'start_ms': str(cursor), 'end_ms': str(cursor + dur),
            'duration_ms': str(dur), 'visual_type': '實拍', 'visual_description': '真實海面與箭頭',
            'camera_movement': '固定', 'narration': narr, 'onscreen_text': '', 'audio_sfx': '',
            'claim_ids': 'C1', 'source_ids': 'SRC1', 'asset_ids': 'A1', 'rights_status': 'APPROVED',
            'prompt_zh': '繁體提示', 'prompt_en': 'english prompt', 'priority': 'P1', 'status': 'READY'}
        if shot_extra:
            row.update({'speaker': '老師', 'beat_id': 'B0', 'retention_device': '鉤子', 'sync_keyword': '海', 'footage_kind': '真實'})
        shots.append(row)
        cursor += dur
    shot_fields = ['shot_id', 'chapter', 'start_ms', 'end_ms', 'duration_ms', 'visual_type', 'visual_description', 'camera_movement', 'narration', 'onscreen_text', 'audio_sfx', 'claim_ids', 'source_ids', 'asset_ids', 'rights_status', 'prompt_zh', 'prompt_en', 'priority', 'status']
    if shot_extra:
        shot_fields += ['speaker', 'beat_id', 'retention_device', 'sync_keyword', 'footage_kind']
    write_csv(root / 'shots.csv', shot_fields, shots)
    write_csv(root / 'research' / 'sources.csv', ['source_id', 'title', 'url', 'publisher', 'verification_status', 'checked_on'], [{
        'source_id': 'SRC1', 'title': '示例來源', 'url': 'https://example.com/source', 'publisher': 'Example',
        'verification_status': 'VERIFIED', 'checked_on': '2026-12-06'}])
    claim = {'claim_id': 'C1', 'claim_text': claim_text, 'source_ids': 'SRC1', 'evidence_level': 'primary', 'review_status': 'VERIFIED', 'reviewer': '黑熊老師', 'review_date': '2026-12-06'}
    claim_fields = ['claim_id', 'claim_text', 'source_ids', 'evidence_level', 'review_status', 'reviewer', 'review_date']
    if claim_column:
        claim_fields.append('confidence_wording')
        claim['confidence_wording'] = confidence
    write_csv(root / 'research' / 'claims.csv', claim_fields, [claim])
    write_csv(root / 'research' / 'fact_review.csv', ['shot_id', 'claim_ids', 'source_ids', 'status', 'reviewer', 'review_date', 'evidence_note'], [
        {'shot_id': row['shot_id'], 'claim_ids': 'C1', 'source_ids': 'SRC1', 'status': 'APPROVED', 'reviewer': '黑熊老師', 'review_date': '2026-12-06', 'evidence_note': '對過來源'} for row in shots])
    write_csv(root / 'assets' / 'asset_register.csv', ['asset_id', 'local_path', 'media_type', 'rights_status', 'license_evidence', 'usage_scope'], [{
        'asset_id': 'A1', 'local_path': 'assets/clip.bin', 'media_type': 'image', 'rights_status': 'CLEARED', 'license_evidence': 'public-domain', 'usage_scope': 'video'}])
    rights = {'asset_id': 'A1', 'asset_file': 'assets/clip.bin', 'sha256': digest, 'origin': 'https://example.com/source', 'license_evidence': 'public-domain-note', 'commercial_use': 'YES', 'decision': 'APPROVED', 'reviewer': reviewer, 'review_date': '2026-12-06'}
    rights_fields = ['asset_id', 'asset_file', 'sha256', 'origin', 'license_evidence', 'commercial_use', 'decision', 'reviewer', 'review_date']
    if rights_extra:
        rights_fields += ['tier', 'attribution_required', 'modifications']
        rights.update({'tier': tier, 'attribution_required': 'NO', 'modifications': 'none'})
    write_csv(root / 'assets' / 'rights_decisions.csv', rights_fields, [rights])
    (root / 'research' / 'brief.md').write_text('# 研究\n\n這是足夠長的研究摘要，用來通過階段簽核的長度檢查。\n', encoding='utf-8')
    (root / 'script' / 'script.md').write_text('# 腳本\n\n節拍對照：B0 鉤子。自檢表已勾。字數預算照節拍表。\n' + ('測' * 40) + '\n', encoding='utf-8')
    (root / 'visual' / 'style_bible.md').write_text('# 風格\n\n真實底圖加動態箭頭，示意會標示。\n', encoding='utf-8')
    for name in ('README_Handoff.md', 'CLAUDE.md', 'AGENTS.md'):
        path = root / name
        text = path.read_text(encoding='utf-8') if path.is_file() else ''
        if len(text) < 20:
            path.write_text((text + '\n交接說明足夠長度，給製作端逐章使用。\n'), encoding='utf-8')
    return root

def complete_all(root):
    stage_complete(root, 'A', 'research/brief.md')
    stage_complete(root, 'B', 'script/script.md')
    stage_complete(root, 'C1', 'visual/style_bible.md')
    stage_complete(root, 'C2', 'shots.csv')
    stage_complete(root, 'C2_5', 'research/fact_review.csv')
    stage_complete(root, 'C3', 'README_Handoff.md')

def codes(report, level):
    return [item['code'] for item in report[level]]

class V14Tests(unittest.TestCase):
    def test_clean_project_passes_and_old_columns_pass(self):
        with self.subTest('new columns'):
            with tempfile.TemporaryDirectory() as tmp:
                root = build(Path(tmp) / 'new')
                complete_all(root)
                report = audit(root, 'handoff')
                self.assertEqual([], report['blockers'], report['blockers'])
                self.assertEqual('PASS', report['status'])
        with self.subTest('old columns'):
            with tempfile.TemporaryDirectory() as tmp:
                root = build(Path(tmp) / 'old', shot_extra=False, rights_extra=False, claim_column=False)
                complete_all(root)
                report = audit(root, 'handoff')
                self.assertEqual([], report['blockers'], report['blockers'])
                self.assertNotIn('RIGHTS_TIER_UNKNOWN', codes(report, 'warnings'))
                self.assertNotIn('CONFIDENCE_WORDING_MISSING', codes(report, 'warnings'))

    def test_legacy_state_without_revision_log_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = build(Path(tmp) / 'legacy', shot_extra=False, rights_extra=False, claim_column=False)
            manifest = load(root / 'project_manifest.json')
            manifest.pop('timing_source', None)
            manifest['schema_version'] = '1.3'
            (root / 'project_manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
            evidence = {
                'A': 'research/brief.md', 'B': 'script/script.md', 'C1': 'visual/style_bible.md',
                'C2': 'shots.csv', 'C2_5': 'research/fact_review.csv', 'C3': 'README_Handoff.md'}
            state = {
                'workflow_version': '1.3.0', 'project_slug': 'sample_video',
                'phase_status': {stage: ('COMPLETE' if stage in evidence else 'NOT_STARTED') for stage in ('A', 'B', 'C1', 'C2', 'C2_5', 'C3', 'D', 'E')},
                'current_phase': 'D', 'handoff_verified': True, 'official_agent_e2e_verified': False,
                'latest_checkpoint': None, 'history_notes': [],
                'phase_evidence': {stage: {'path': rel, 'sha256': sha(root / rel), 'at': '2026-11-23T00:00:00+00:00'} for stage, rel in evidence.items()}}
            (root / 'workflow_state.json').write_text(json.dumps(state, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
            report = audit(root, 'handoff')
            self.assertEqual([], report['blockers'], report['blockers'])
            self.assertEqual('PASS', report['status'])

    def test_new_checks_are_warnings_not_blockers(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = build(Path(tmp) / 'warn', duration=9000, narrations=[''], durations=[9000], chapters=[''])
            complete_all(root)
            report = audit(root, 'handoff')
            self.assertEqual('PASS_WITH_WARNINGS', report['status'])
            self.assertIn('NARRATION_BLANK', codes(report, 'warnings'))
            self.assertIn('SHOT_LONGER_THAN_8S', codes(report, 'warnings'))
            self.assertIn('CHAPTER_FIELD_INSUFFICIENT', codes(report, 'warnings'))
            for code in ('NARRATION_BLANK', 'SHOT_LONGER_THAN_8S', 'CHAPTER_FIELD_INSUFFICIENT', 'NARRATION_PACE', 'NARRATION_CHAR_DEVIATION'):
                self.assertNotIn(code, codes(report, 'blockers'))
        with tempfile.TemporaryDirectory() as tmp:
            root = build(Path(tmp) / 'pace', narrations=['測' * 10, '', ''], durations=[6000, 6000, 8000], chapters=['鉤子', '機制', '結尾'])
            complete_all(root)
            report = audit(root, 'handoff')
            self.assertIn('NARRATION_PACE', codes(report, 'warnings'))
            self.assertNotIn('NARRATION_PACE', codes(report, 'blockers'))
            self.assertNotEqual('BLOCKED', report['status'])

    def test_confidence_and_auto_reviewer_do_not_block(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = build(Path(tmp) / 'conf', claim_text='報告只說有重要不確定性', confidence='中等信心認為不會突然崩潰')
            complete_all(root)
            report = audit(root, 'handoff')
            self.assertIn('CONFIDENCE_DIRECTION_DROPPED', codes(report, 'warnings'))
            self.assertNotIn('CONFIDENCE_DIRECTION_DROPPED', codes(report, 'blockers'))
            self.assertNotEqual('BLOCKED', report['status'])
        with tempfile.TemporaryDirectory() as tmp:
            root = build(Path(tmp) / 'auto', reviewer='自動預審（分級規則 v1，使用者授權）', tier='T0')
            complete_all(root)
            report = audit(root, 'handoff')
            self.assertEqual([], report['blockers'], report['blockers'])
        with tempfile.TemporaryDirectory() as tmp:
            root = build(Path(tmp) / 't2', reviewer='自動預審（分級規則 v1，使用者授權）', tier='T2')
            complete_all(root)
            report = audit(root, 'handoff')
            self.assertIn('T2_AUTO_REVIEWER', codes(report, 'warnings'))
            self.assertNotIn('T2_AUTO_REVIEWER', codes(report, 'blockers'))

    def test_channel_preset_and_ratio_from_profile(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / 'channel'
            init_project(root, 'long_video', '長片', channel='blackbear-science')
            manifest = load(root / 'project_manifest.json')
            self.assertEqual(990000, manifest['target_duration_ms'])
            self.assertEqual(1920, manifest['video']['width'])
            self.assertEqual(1080, manifest['video']['height'])
            self.assertEqual('planned', manifest['timing_source'])
            self.assertIn('不固定 70:30', manifest['science_humor_ratio'])
            self.assertTrue((root / 'script' / 'chapter_outline.md').is_file())
            plain = Path(tmp) / 'plain'
            init_project(plain, 'short_video', '短測試')
            plain_manifest = load(plain / 'project_manifest.json')
            self.assertEqual(20000, plain_manifest['target_duration_ms'])
            self.assertEqual(3840, plain_manifest['video']['width'])
            self.assertFalse((plain / 'script' / 'chapter_outline.md').exists())

    def test_revise_one_stage_marks_later_stages_and_keeps_trail(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = build(Path(tmp) / 'revise')
            complete_all(root)
            script = root / 'script' / 'script.md'
            before = sha(script)
            script.write_text(script.read_text(encoding='utf-8') + '多一個數字 1。\n', encoding='utf-8')
            after = sha(script)
            self.assertNotEqual(before, after)
            drifted = audit(root, 'handoff')
            self.assertEqual('BLOCKED', drifted['status'])
            self.assertIn('PHASE_EVIDENCE_DRIFT', codes(drifted, 'blockers'))
            with self.assertRaises(WorkflowError):
                revise_stage(root, 'B', 'script/script.md', '短', '黑熊老師')
            with self.assertRaises(WorkflowError):
                revise_stage(root, 'B', 'script/script.md', '修正腳本裡的一個數字', '')
            with self.assertRaises(WorkflowError):
                stage_complete(root, 'B', 'script/script.md')
            revise_stage(root, 'B', 'script/script.md', '修正腳本裡的一個數字', '黑熊老師')
            state = load(root / 'workflow_state.json')
            self.assertEqual('COMPLETE', state['phase_status']['B'])
            for stage in ('C1', 'C2', 'C2_5', 'C3'):
                self.assertEqual('NEEDS_RECHECK', state['phase_status'][stage])
            self.assertFalse(state['handoff_verified'])
            record = [item for item in state['audit_log'] if item['type'] == 'revise'][-1]
            self.assertEqual(before, record['before_sha256'])
            self.assertEqual(after, record['after_sha256'])
            self.assertEqual('黑熊老師', record['reviewer'])
            self.assertIn('一個數字', record['reason'])
            disk = [json.loads(line) for line in (root / 'state' / 'revisions.jsonl').read_text(encoding='utf-8').splitlines() if line.strip()]
            self.assertEqual(record, disk[-1])
            blocked = audit(root, 'handoff')
            self.assertIn('STAGE_NEEDS_RECHECK', codes(blocked, 'blockers'))
            revise_stage(root, 'C1', 'visual/style_bible.md', '上游腳本修訂後重檢，風格未改', '黑熊老師')
            revise_stage(root, 'C2', 'shots.csv', '上游腳本修訂後重檢，分鏡未改', '黑熊老師')
            revise_stage(root, 'C2_5', 'research/fact_review.csv', '上游腳本修訂後重檢，審查未改', '黑熊老師')
            revise_stage(root, 'C3', 'README_Handoff.md', '上游腳本修訂後重檢，交接說明未改', '黑熊老師')
            restored = audit(root, 'handoff')
            self.assertEqual([], restored['blockers'], restored['blockers'])
            self.assertTrue(load(root / 'workflow_state.json')['handoff_verified'])

    def test_silent_hash_edit_is_blocked(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = build(Path(tmp) / 'silent')
            complete_all(root)
            source = root / 'research' / 'sources.csv'
            source.write_text(source.read_text(encoding='utf-8').replace('示例來源', '示例來源修'), encoding='utf-8')
            report = audit(root, 'handoff')
            self.assertIn('PHASE_EVIDENCE_DRIFT', codes(report, 'blockers'))
            state = load(root / 'workflow_state.json')
            state['phase_evidence']['A']['sha256'] = sha(root / 'research' / 'brief.md')
            state['phase_evidence']['A']['artifact_hashes']['research/sources.csv'] = sha(source)
            (root / 'workflow_state.json').write_text(json.dumps(state, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
            tampered = audit(root, 'handoff')
            self.assertEqual('BLOCKED', tampered['status'])
            self.assertTrue(set(codes(tampered, 'blockers')) & {'REVISION_CHAIN_BROKEN', 'REVISION_LOG_MISMATCH', 'REVISION_TRAIL_MISSING'})

    def test_retime_records_change_without_touching_original(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = build(Path(tmp) / 'time')
            original = root / 'original' / 'note.md'
            original.write_text('不要改這份原始檔。\n', encoding='utf-8')
            (root / 'reports' / 'original_sha256.txt').write_text(sha(original) + ' original/note.md\n', encoding='utf-8')
            locked = sha(original)
            complete_all(root)
            table = Path(tmp) / 'durations.csv'
            write_csv(table, ['shot_id', 'duration_ms'], [
                {'shot_id': 'S01', 'duration_ms': '5000'},
                {'shot_id': 'S02', 'duration_ms': '7000'},
                {'shot_id': 'S03', 'duration_ms': '8000'}])
            report = retime_project(root, table, note='配音後重算')
            self.assertEqual(20000, report['new_target_duration_ms'])
            self.assertEqual(locked, sha(original))
            self.assertTrue((root / 'reports' / 'timing_recalc.json').is_file())
            manifest = load(root / 'project_manifest.json')
            self.assertEqual('tts_actual', manifest['timing_source'])
            self.assertEqual(20000, manifest['target_duration_ms'])
            drifted = audit(root, 'handoff')
            self.assertIn('PHASE_EVIDENCE_DRIFT', codes(drifted, 'blockers'))
            revise_stage(root, 'C2', 'shots.csv', '配音後依實測重算鏡長', '黑熊老師')
            self.assertEqual(locked, sha(original))

if __name__ == '__main__':
    unittest.main(verbosity=2)
