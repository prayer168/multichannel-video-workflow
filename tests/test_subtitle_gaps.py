"""字幕空白超過 3 秒要被點名，但不改寫字幕內容。"""
import importlib.util
import unittest
from pathlib import Path

MODULE = Path(__file__).resolve().parents[1] / 'scripts' / 'build' / 'subtitle_gaps.py'
spec = importlib.util.spec_from_file_location('subtitle_gaps', MODULE)
gaps = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gaps)


class SubtitleGapTests(unittest.TestCase):
    def test_flags_gap_over_three_seconds(self):
        cues = [(0.0, 1.0, '第一句'), (5.5, 6.0, '第二句'), (6.2, 7.0, '第三句')]
        found = gaps.subtitle_gaps(cues)
        self.assertEqual([(1.0, 5.5, 4.5)], found)

    def test_three_seconds_is_not_flagged(self):
        cues = [(0.0, 1.0, '甲'), (4.0, 5.0, '乙')]
        self.assertEqual([], gaps.subtitle_gaps(cues))


if __name__ == '__main__':
    unittest.main(verbosity=2)
