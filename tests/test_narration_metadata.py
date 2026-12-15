"""檔尾中繼資料爆音（2.54.1）：偵測、精準切除、人聲不動、產生端先拿掉。"""
import subprocess, sys
from pathlib import Path

import pytest

np = pytest.importorskip("numpy"); sf = pytest.importorskip("soundfile")
B = Path(__file__).resolve().parents[1] / "scripts" / "build"
sys.path.insert(0, str(B))
import narration_noise_check as nnc  # noqa: E402

SR = 24000


def voice():
    t = np.arange(SR * 2) / SR
    y = 0.25 * np.sin(2 * np.pi * 140 * t) * (0.6 + 0.4 * np.sin(2 * np.pi * 3 * t)) + 0.08 * np.sin(2 * np.pi * 700 * t)
    return (y * 32767).astype("<i2").tobytes()


def mark():
    body = np.random.default_rng(1).integers(0, 256, 7700, dtype=np.uint8).tobytes().replace(b"C2PA", b"C2PB")
    body = b"\x00\x00\x1e\x1cjumb" + body[8:]
    return b"C2PA" + len(body).to_bytes(4, "little") + body


def test_strip_is_exact_and_idempotent():
    v = voice()
    assert nnc.strip_metadata(v + mark()) == v
    assert nnc.strip_metadata(v) == v
    assert nnc.strip_metadata(v + mark() + v + mark()) == v + v


def test_make_narration_copy_matches():
    sys.argv = ["x"]
    src = (B / "make_narration.py").read_text(encoding="utf-8")
    ns = {}; a = src.index("def strip_metadata("); exec(src[a:src.index("\ndef main(", a)], ns)
    v = voice(); assert ns["strip_metadata"](v + mark()) == v


def test_fix_removes_burst_next_to_speech(tmp_path):
    v = voice(); raw = np.frombuffer(v + mark(), "<i2")
    p, q = tmp_path / "a.wav", tmp_path / "b.wav"; sf.write(p, raw, SR, subtype="PCM_16")
    run = lambda *a: subprocess.run([sys.executable, str(B / "narration_noise_check.py"), *map(str, a)], capture_output=True).returncode
    assert run(p, "--strict") == 2
    assert run(p, "--fix", q, "--strict") == 0
    y, _ = sf.read(q, dtype="int16"); n = len(v) // 2
    assert len(y) == len(raw) and not y[n:].any()
    keep = n - int(SR * 0.002) - 1
    assert (np.abs(y[:keep].astype(int) - raw[:keep]) <= 1).all()


def test_rescaled_burst_is_reported_not_muted():
    raw = np.frombuffer(voice() + mark() + voice(), "<i2").astype(float) / 32768 * 0.6
    ev, _ = nnc.analyse(raw, SR)
    assert any(e["kind"] == nnc.SUSPECT for e in ev) and nnc.SUSPECT not in nnc.FIXABLE
