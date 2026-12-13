"""Ideas de humor: no repiten vídeos ya hechos en el motor y leen los gustos de Luis (no necesita el motor real)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "bots"))


def test_motor_humor_lee_titulos_hechos_y_gustos(tmp_path, monkeypatch):
    import ideas_humor as ih
    (tmp_path / "motor" / "episodes").mkdir(parents=True)
    (tmp_path / "motor" / "cutaway").mkdir()
    (tmp_path / "motor" / "episodes" / "2026-12-10-a.json").write_text(json.dumps({"format": "humor", "title": "What if self-checkout called SWAT?"}))
    (tmp_path / "motor" / "episodes" / "2026-12-09-b.json").write_text(json.dumps({"format": "cutaway", "title": "Gimli"}))
    (tmp_path / "motor" / "cutaway" / "EPISODE_FORMAT.md").write_text("x\n### Qué ideas elige Luis\n- born in X\n### Humor con Mayday Mike\ny")
    monkeypatch.setattr(ih, "RAIZ", tmp_path)
    titulos, gustos = ih.motor_humor()
    assert titulos == ["What if self-checkout called SWAT?"]
    assert "born in X" in gustos and "Mayday Mike" not in gustos


def test_motor_humor_sin_motor_no_rompe(tmp_path, monkeypatch):
    import ideas_humor as ih
    monkeypatch.setattr(ih, "RAIZ", tmp_path)
    assert ih.motor_humor() == ([], "")
