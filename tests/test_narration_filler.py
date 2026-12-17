import importlib.util, pathlib, pytest
pytest.importorskip('numpy'); pytest.importorskip('soundfile')
P = pathlib.Path(__file__).parents[1] / 'scripts/build/narration_repeat_check.py'
sp = importlib.util.spec_from_file_location('nrc', P); N = importlib.util.module_from_spec(sp); sp.loader.exec_module(N)


def test_filler_added_by_tts():
    assert N.filler('哦', '') == '哦'
    assert N.filler('以后呢', '以后') == '呢'


def test_script_particles_are_fine():
    assert N.filler('呢', '呢') == ''
    assert N.filler('一', '螢') == ''
