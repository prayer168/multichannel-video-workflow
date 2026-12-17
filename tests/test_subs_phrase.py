import importlib.util, pathlib, pytest
pytest.importorskip('jieba'); pytest.importorskip('opencc')
P = pathlib.Path(__file__).parents[1] / 'scripts/build/subs_phrase.py'
sp = importlib.util.spec_from_file_location('subs_phrase', P); S = importlib.util.module_from_spec(sp); sp.loader.exec_module(S)


def test_words_and_numbers_stay_whole():
    L = S.lines('最後直衝海拔三千兩百七十五公尺的合歡山武嶺！你可以把它們想成暖暖包裡的「超級海綿」加上「通風走廊」。', 17)
    for w in ('三千兩百七十五公尺', '合歡山', '「超級海綿」', '「通風走廊」'): assert any(w in x for x in L), (w, L)
    assert all(S.wl(S.bare(x)) <= 17 for x in L)


def _srt(tmp_path, *rows):
    f = tmp_path / 'a.srt'; f.write_text('\n\n'.join(f'{i}\n{a} --> {b}\n{t}' for i, (a, b, t) in enumerate(rows, 1)), encoding='utf-8'); return str(f)


def test_check_flags_split_word(tmp_path):
    assert S.check(_srt(tmp_path, ('00:00:01,000', '00:00:03,000', '放進密封性好的夾'), ('00:00:03,020', '00:00:05,000', '鏈袋裡')), 17)


def test_check_passes_clean(tmp_path):
    assert not S.check(_srt(tmp_path, ('00:00:01,000', '00:00:03,000', '放進密封性好的夾鏈袋裡'), ('00:00:03,020', '00:00:05,000', '做法超級簡單')), 17)
