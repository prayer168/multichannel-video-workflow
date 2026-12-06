#!/usr/bin/env python3
"""V1.4 checks: optional columns, warning-only narration gates, and versioned re-sign."""
import csv, hashlib, json, subprocess, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[0]
sys.path.insert(0, str(ROOT / 'scripts'))
sys.path.insert(0, str(REPO / 'scripts' / 'build'))
from workflow_v13 import (
    AUTO_RIGHTS_REVIEWER, CHANNEL_BLACKBEAR, REVISION_LOG, WorkflowError,
    init_project, load, recalc_timing, revise_stage, sha, stage_complete, pack)
from audit_v13 import audit
from subtitle_gap_check import gaps_over

NARRATION = '測' * 38  # 8 秒、38 字，約 285 字／分，落在 270–310


def write_csv(path, fields, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding='utf-8-sig', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def fill_passing(project, narration=NARRATION, duration=8000, chapter='Ch1', confidence=None, claims_fields=None):
    """最小可過 handoff 的舊格式內容。新欄位一律不寫，用來確認舊專案不會被擋。"""
    manifest = load(project / 'project_manifest.json')
    manifest['target_duration_ms'] = duration
    manifest.pop('timing_source', None)
    manifest.pop('channel', None)
    manifest['schema_version'] = '1.3'
    manifest['skill_version'] = '1.3.0'
    (project / 'project_manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    write_csv(project / 'research/sources.csv',
              ['source_id', 'title', 'url', 'publisher', 'verification_status', 'checked_on'],
              [{'source_id': 'S1', 'title': '示例來源', 'url': 'https://example.com/source', 'publisher': 'Example', 'verification_status': 'checked', 'checked_on': '2026-12-06'}])
    claim = {'claim_id': 'C1', 'claim_text': '這是一句已查過的示例主張。', 'source_ids': 'S1', 'evidence_level': 'primary', 'review_status': 'VERIFIED', 'reviewer': '審查者', 'review_date': '2026-12-06'}
    fields = ['claim_id', 'claim_text', 'source_ids', 'evidence_level', 'review_status', 'reviewer', 'review_date']
    if confidence is not None:
        fields.append('confidence_wording')
        claim['confidence_wording'] = confidence
    if claims_fields:
        fields = claims_fields
    write_csv(project / 'research/claims.csv', fields, [claim])
    write_csv(project / 'research/fact_review.csv',
              ['shot_id', 'claim_ids', 'source_ids', 'status', 'reviewer', 'review_date', 'evidence_note'],
              [{'shot_id': 'S01', 'claim_ids': 'C1', 'source_ids': 'S1', 'status': 'APPROVED', 'reviewer': '審查者', 'review_date': '2026-12-06', 'evidence_note': '示例已核對'}])
    write_csv(project / 'assets/asset_register.csv', ['asset_id', 'local_path', 'media_type', 'rights_status', 'license_evidence', 'usage_scope'], [])
    write_csv(project / 'assets/rights_decisions.csv',
              ['asset_id', 'asset_file', 'sha256', 'origin', 'license_evidence', 'commercial_use', 'decision', 'reviewer', 'review_date'], [])
    write_csv(project / 'shots.csv',
              ['shot_id', 'chapter', 'start_ms', 'end_ms', 'duration_ms', 'visual_type', 'visual_description', 'camera_movement', 'narration', 'onscreen_text', 'audio_sfx', 'claim_ids', 'source_ids', 'asset_ids', 'rights_status', 'prompt_zh', 'prompt_en', 'priority', 'status'],
              [{'shot_id': 'S01', 'chapter': chapter, 'start_ms': '0', 'end_ms': str(duration), 'duration_ms': str(duration),
                'visual_type': 'real', 'visual_description': '真實海面', 'camera_movement': 'hold', 'narration': narration,
                'onscreen_text': '', 'audio_sfx': '', 'claim_ids': 'C1', 'source_ids': 'S1', 'asset_ids': '',
                'rights_status': 'ORIGINAL', 'prompt_zh': '畫出真實海面', 'prompt_en': 'Show a real sea surface', 'priority': '1', 'status': 'ready'}])


def add_asset(project, tier, reviewer):
    payload = b'original-bytes'
    path = project / 'assets' / 'pic.txt'
    path.write_bytes(payload)
    digest = hashlib.sha256(payload).hexdigest()
    write_csv(project / 'assets/asset_register.csv',
              ['asset_id', 'local_path', 'media_type', 'rights_status', 'license_evidence', 'usage_scope'],
              [{'asset_id': 'A1', 'local_path': 'assets/pic.txt', 'media_type': 'text', 'rights_status': 'CLEARED', 'license_evidence': 'self', 'usage_scope': 'video'}])
    fields = ['asset_id', 'asset_file', 'sha256', 'origin', 'license_evidence', 'commercial_use', 'decision', 'reviewer', 'review_date']
    row = {'asset_id': 'A1', 'asset_file': 'assets/pic.txt', 'sha256': digest, 'origin': 'original', 'license_evidence': 'self-made',
           'commercial_use': 'YES', 'decision': 'APPROVED', 'reviewer': reviewer, 'review_date': '2026-12-06'}
    if tier is not None:
        fields += ['tier', 'attribution_required', 'modifications']
        row.update({'tier': tier, 'attribution_required': 'no', 'modifications': ''})
    write_csv(project / 'assets/rights_decisions.csv', fields, [row])
    shots = project / 'shots.csv'
    with shots.open(encoding='utf-8-sig', newline='') as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
        shot_fields = reader.fieldnames
    rows[0]['asset_ids'] = 'A1'
    write_csv(shots, shot_fields, rows)
    with (project / 'research/fact_review.csv').open(encoding='utf-8-sig', newline='') as handle:
        reader = csv.DictReader(handle)
        facts = list(reader)
        fact_fields = reader.fieldnames
    facts[0]['source_ids'] = 'S1'
    write_csv(project / 'research/fact_review.csv', fact_fields, facts)


class V14Tests(unittest.TestCase):
    def project(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        path = Path(folder.name) / 'video'
        init_project(path, 'video_demo', '測試題')
        return path

    def test_old_format_without_new_columns_passes(self):
        path = self.project()
        fill_passing(path)
        result = audit(path, 'handoff')
        self.assertEqual('PASS', result['status'], result['blockers'])
        self.assertNotIn('speaker', (path / 'shots.csv').read_text(encoding='utf-8-sig').splitlines()[0])

    def test_narration_and_shot_length_are_warnings(self):
        path = self.project()
        fill_passing(path, narration='', duration=9000, chapter='')
        result = audit(path, 'handoff')
        self.assertEqual('PASS_WITH_WARNINGS', result['status'])
        codes = {item['code'] for item in result['warnings']}
        self.assertIn('NARRATION_BLANK', codes)
        self.assertIn('SHOT_OVER_8S', codes)
        self.assertIn('CHAPTER_FIELD_SPARSE', codes)
        self.assertFalse(any(item['code'] in codes for item in result['blockers']))

    def test_pace_warning_does_not_block(self):
        path = self.project()
        fill_passing(path, narration='只有十個字而已啦真的', duration=8000)
        result = audit(path, 'handoff')
        self.assertNotEqual('BLOCKED', result['status'])
        codes = {item['code'] for item in result['warnings']}
        self.assertIn('NARRATION_PACE_OUT_OF_RANGE', codes)
        self.assertIn('WORDCOUNT_DURATION_DEVIATION', codes)

    def test_confidence_wording_is_optional(self):
        path = self.project()
        fill_passing(path)
        self.assertEqual('PASS', audit(path, 'handoff')['status'])
        fill_passing(path, confidence='中等信心認為不會突然崩潰')
        result = audit(path, 'handoff')
        self.assertEqual('PASS_WITH_WARNINGS', result['status'])
        self.assertIn('CONFIDENCE_DIRECTION_OMITTED', {item['code'] for item in result['warnings']})
        fill_passing(path, confidence='')
        kept = (path / 'research/claims.csv').read_text(encoding='utf-8-sig')
        self.assertIn('confidence_wording', kept.splitlines()[0])
        self.assertEqual('PASS', audit(path, 'handoff')['status'])

    def test_auto_reviewer_accepts_t0_and_blocks_t2(self):
        path = self.project()
        fill_passing(path)
        add_asset(path, None, AUTO_RIGHTS_REVIEWER)
        result = audit(path, 'handoff')
        self.assertNotIn('FALSE_RIGHTS_APPROVAL', {item['code'] for item in result['blockers']})
        add_asset(path, 'T0', AUTO_RIGHTS_REVIEWER)
        result = audit(path, 'handoff')
        self.assertNotIn('FALSE_RIGHTS_APPROVAL', {item['code'] for item in result['blockers']})
        add_asset(path, 'T2', AUTO_RIGHTS_REVIEWER)
        result = audit(path, 'handoff')
        self.assertEqual('BLOCKED', result['status'])
        self.assertIn('FALSE_RIGHTS_APPROVAL', {item['code'] for item in result['blockers']})

    def test_tts_recalc_is_logged_and_leaves_original_alone(self):
        path = self.project()
        fill_passing(path)
        (path / 'original').mkdir(exist_ok=True)
        original = path / 'original' / 'note.txt'
        original.write_text('鎖定的原稿\n', encoding='utf-8')
        (path / 'reports').mkdir(exist_ok=True)
        (path / 'reports/original_sha256.txt').write_text(sha(original) + '  original/note.txt\n', encoding='utf-8')
        before = original.read_bytes()
        shots_before = (path / 'shots.csv').read_bytes()
        manifest = load(path / 'project_manifest.json')
        manifest['target_duration_ms'] = 1000
        manifest['timing_source'] = 'planned'
        (path / 'project_manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        self.assertIn('TOTAL_DURATION_MISMATCH', {item['code'] for item in audit(path, 'handoff')['blockers']})
        record = recalc_timing(path, '配音完成後改用實際時長', '黑熊老師')
        self.assertEqual(8000, record['measured_duration_ms'])
        self.assertEqual('tts_actual', load(path / 'project_manifest.json')['timing_source'])
        self.assertEqual(before, original.read_bytes())
        self.assertEqual(shots_before, (path / 'shots.csv').read_bytes())
        result = audit(path, 'handoff')
        self.assertNotIn('TOTAL_DURATION_MISMATCH', {item['code'] for item in result['blockers']})
        self.assertNotIn('TIMING_RECALC_UNLOGGED', {item['code'] for item in result['blockers']})

    def test_channel_defaults_and_generic_defaults(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        script = ROOT / 'scripts' / 'workflow_v13.py'
        generic = Path(folder.name) / 'generic'
        channel = Path(folder.name) / 'channel'
        subprocess.run([sys.executable, str(script), 'init', str(generic), '--slug', 'generic_demo', '--title', '一般'], check=True)
        subprocess.run([sys.executable, str(script), 'init', str(channel), '--slug', 'channel_demo', '--title', '自然教室', '--channel', CHANNEL_BLACKBEAR], check=True)
        generic_manifest = load(generic / 'project_manifest.json')
        channel_manifest = load(channel / 'project_manifest.json')
        self.assertEqual(20000, generic_manifest['target_duration_ms'])
        self.assertEqual(3840, generic_manifest['video']['width'])
        self.assertEqual(990000, channel_manifest['target_duration_ms'])
        self.assertEqual(1920, channel_manifest['video']['width'])
        self.assertEqual(1080, channel_manifest['video']['height'])
        self.assertEqual('70:30', channel_manifest['science_humor_ratio'])
        self.assertEqual('planned', channel_manifest['timing_source'])
        script_text = (channel / 'script/script.md').read_text(encoding='utf-8')
        self.assertIn('B0 鉤子', script_text)
        header = (channel / 'shots.csv').read_text(encoding='utf-8-sig').splitlines()[0]
        for column in ('speaker', 'beat_id', 'retention_device', 'sync_keyword', 'reality_label'):
            self.assertIn(column, header)
        self.assertIn('confidence_wording', (channel / 'research/claims.csv').read_text(encoding='utf-8-sig').splitlines()[0])
        self.assertIn('tier', (channel / 'assets/rights_decisions.csv').read_text(encoding='utf-8-sig').splitlines()[0])

    def sign_all(self, path):
        stage_complete(path, 'A', 'research/brief.md')
        stage_complete(path, 'B', 'script/script.md')
        stage_complete(path, 'C1', 'visual/style_bible.md')
        stage_complete(path, 'C2', 'shots.csv')
        stage_complete(path, 'C2_5', 'research/fact_review.csv')
        stage_complete(path, 'C3', 'README_Handoff.md')

    def test_revise_records_trail_and_marks_downstream(self):
        path = self.project()
        fill_passing(path)
        self.sign_all(path)
        signed = load(path / 'workflow_state.json')
        before = signed['phase_evidence']['B']['sha256']
        log_before = (path / REVISION_LOG).read_text(encoding='utf-8')
        script = path / 'script/script.md'
        script.write_text(script.read_text(encoding='utf-8') + '\n修正一個數字：距離改為 2,700 公里。\n', encoding='utf-8')
        drifted = audit(path, 'handoff')
        self.assertEqual('BLOCKED', drifted['status'])
        self.assertIn('PHASE_EVIDENCE_DRIFT', {item['code'] for item in drifted['blockers']})
        with self.assertRaises(WorkflowError):
            stage_complete(path, 'B', 'script/script.md')
        with self.assertRaises(WorkflowError):
            revise_stage(path, 'B', 'script/script.md', ' ', '黑熊老師')
        with self.assertRaises(WorkflowError):
            revise_stage(path, 'B', 'script/script.md', '修正數字', ' ')
        done = revise_stage(path, 'B', 'script/script.md', '修正一個距離數字', '黑熊老師')
        self.assertEqual(before, done['hash_before'])
        self.assertNotEqual(before, done['hash_after'])
        self.assertIn('C1', done['downstream_marked'])
        self.assertIn('C3', done['downstream_marked'])
        self.assertTrue(log_before in (path / REVISION_LOG).read_text(encoding='utf-8'))
        state = load(path / 'workflow_state.json')
        self.assertEqual('COMPLETE', state['phase_status']['B'])
        self.assertEqual('NEEDS_RECHECK', state['phase_status']['C2'])
        self.assertFalse(state['handoff_verified'])
        reviewed = audit(path, 'handoff')
        self.assertNotIn('PHASE_EVIDENCE_DRIFT', {item['code'] for item in reviewed['blockers']})
        self.assertIn('PHASE_NEEDS_RECHECK', {item['code'] for item in reviewed['warnings']})
        with self.assertRaises(WorkflowError) as raised:
            pack(path, path.parent / 'out.zip')
        self.assertIn('需要重檢', str(raised.exception))
        with self.assertRaises(WorkflowError):
            revise_stage(path, 'C2', 'shots.csv', '還沒重看上游', '黑熊老師')
        revise_stage(path, 'C1', 'visual/style_bible.md', '下游重檢，內容未改', '黑熊老師')
        revise_stage(path, 'C2', 'shots.csv', '下游重檢，內容未改', '黑熊老師')
        revise_stage(path, 'C2_5', 'research/fact_review.csv', '下游重檢，內容未改', '黑熊老師')
        revise_stage(path, 'C3', 'README_Handoff.md', '下游重檢，內容未改', '黑熊老師')
        self.assertEqual([], [stage for stage, status in load(path / 'workflow_state.json')['phase_status'].items() if status == 'NEEDS_RECHECK'])
        packed = pack(path, path.parent / 'out.zip')
        self.assertIn(packed['status'], ('PASS', 'PASS_WITH_WARNINGS'))

    def test_silent_hash_edit_stays_blocked(self):
        path = self.project()
        fill_passing(path)
        stage_complete(path, 'A', 'research/brief.md')
        brief = path / 'research/brief.md'
        brief.write_text(brief.read_text(encoding='utf-8') + '\n悄悄改一個數字。\n', encoding='utf-8')
        state_path = path / 'workflow_state.json'
        state = load(state_path)
        state['phase_evidence']['A']['sha256'] = sha(brief)
        state['phase_evidence']['A']['artifact_hashes']['research/brief.md'] = sha(brief)
        state_path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        result = audit(path, 'handoff')
        self.assertEqual('BLOCKED', result['status'])
        self.assertIn('REVISION_LOG_MISMATCH', {item['code'] for item in result['blockers']})

    def test_v13_evidence_without_revision_log_still_passes(self):
        path = self.project()
        fill_passing(path)
        state = load(path / 'workflow_state.json')
        digest = sha(path / 'script/script.md')
        state['phase_evidence'] = {'B': {'path': 'script/script.md', 'sha256': digest, 'at': '2026-11-26T00:00:00+00:00'}}
        state.pop('phase_revisions', None)
        (path / 'workflow_state.json').write_text(json.dumps(state, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        result = audit(path, 'handoff')
        self.assertNotIn('PHASE_EVIDENCE_DRIFT', {item['code'] for item in result['blockers']})
        self.assertNotIn('REVISION_LOG_MISSING', {item['code'] for item in result['blockers']})

    def test_subtitle_gap_and_review_templates(self):
        quiet = '1\n00:00:00,000 --> 00:00:01,000\n你好\n\n2\n00:00:02,000 --> 00:00:03,000\n下一句\n'
        loud = '1\n00:00:00,000 --> 00:00:01,000\n你好\n\n2\n00:00:06,500 --> 00:00:07,000\n下一句\n'
        self.assertEqual([], gaps_over(quiet, 3))
        self.assertEqual(1, len(gaps_over(loud, 3)))
        for relative in ('references/02_成效與復盤.template.md', 'references/reviews/待辦-尼莫點-成效與復盤.md', 'references/reviews/待辦-如果洋流停止了-成效與復盤.md'):
            text = (REPO / relative).read_text(encoding='utf-8')
            self.assertNotIn('606', text)
            self.assertNotIn('382', text)
            self.assertIn('未取得', text)
        pending = (REPO / 'references/reviews/待辦-尼莫點-成效與復盤.md').read_text(encoding='utf-8')
        self.assertIn('待辦', pending)
        beat = (REPO / 'references/longform-beat-sheet.md').read_text(encoding='utf-8')
        self.assertIn('4,100', beat)
        self.assertIn('哈囉，大家好，我是黑熊老師', beat)
        self.assertIn('profiles/blackbear-science.md', beat)


if __name__ == '__main__':
    unittest.main(verbosity=2)
