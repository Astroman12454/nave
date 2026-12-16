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


def test_variedad_detecta_formato_unico_y_muletilla():
    import ideas_humor as ih
    malas = [{"title": f"What if {k}?", "format": "what_if_escalation", "beats": ["You do X, buddy - Y."] * 3} for k in range(6)]
    fallos = ih.variedad(malas)
    assert any("formatos" in f for f in fallos) and any("buddy" in f for f in fallos)
    buenas = [{"title": str(k), "format": f, "beats": ["a", "b", "c buddy"]}
              for k, f in enumerate(["what_if_escalation", "fake_tutorial", "top_list", "fake_ad", "diary", "rules"])]
    assert ih.variedad(buenas) == []
    assert ih.variedad([{"title": "x", "beats": []}]) == ["cada idea debe llevar su «format»."]


def test_foco_motor_lee_el_tema_fijado(tmp_path, monkeypatch):
    import ideas_humor as ih
    monkeypatch.setattr(ih, "RAIZ", tmp_path)
    assert ih.foco_motor() == ""   # sin motor no rompe
    (tmp_path / "motor" / "cutaway").mkdir(parents=True)
    (tmp_path / "motor" / "channel.json").write_text(json.dumps({"humor": {"focus_exp": {"topic": "us_satire"}}}))
    (tmp_path / "motor" / "cutaway" / "experiments.json").write_text(
        json.dumps({"dims": {"topic": {"options": {"us_satire": {"how": "Earl hace el ridículo"}}}}}))
    assert ih.foco_motor() == "us_satire: Earl hace el ridículo"


def test_estadistico_usa_el_canal_del_video_de_referencia(monkeypatch):
    import estadistico as es
    urls = []

    def falso(url):
        urls.append(url)
        if "/videos?" in url:
            return {"items": [{"snippet": {"channelId": "UCpropio"}}]}
        return {"items": [{"statistics": {"subscriberCount": "3", "viewCount": "9", "videoCount": "1"}}]}
    monkeypatch.setattr(es, "http_json", falso)
    assert es.canal_stats("@otro", "k", "vid")["subs"] == 3
    assert "id=UCpropio" in urls[-1] and "forHandle" not in urls[-1]
    es.canal_stats("@otro", "k")
    assert "forHandle=otro" in urls[-1]


def test_variedad_detecta_demasiadas_ideas_de_la_misma_fiesta():
    import ideas_humor as ih
    formatos = ["pov", "fake_ad", "rules", "diary"]
    navidad = [{"title": f"Christmas Eve {f}", "format": f, "beats": ["a"]} for f in formatos]
    assert any("Navidad" in x for x in ih.variedad(navidad))
    mezcla = navidad[:2] + [{"title": f"Parking {f}", "format": f, "beats": ["a"]} for f in formatos[2:]]
    assert ih.variedad(mezcla) == []
