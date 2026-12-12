"""Sala de guionistas de Earl: el validador real del motor decide, los escenarios nuevos se aceptan y los errores vuelven al guionista."""
import json
import os
import sys
from pathlib import Path

import pytest

MOTOR = Path(os.environ.get("MOTOR_DIR", Path(__file__).resolve().parents[1] / "motor"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "bots"))
pytestmark = pytest.mark.skipif(not (MOTOR / "cutaway").exists(), reason="sin el motor descargado en ./motor")


def _episodio_nuevo(gh):
    ep = gh.episodios_humor(1)[0]
    s = json.dumps(ep)
    nombres = sorted({b["bg"] for sc in ep["scenes"] for b in sc["visual"]["beats"] if b.get("bg", "").startswith("toon_")}, key=len, reverse=True)
    for i, n in enumerate(nombres):
        s = s.replace(f'"{n}"', f'"toon_zz{i}"')
    ep = json.loads(s)
    ep["episode_id"] = "2099-01-01-test-earl-01-en"
    return ep, [f"toon_zz{i}" for i in range(len(nombres))]


def test_escenarios_nuevos_se_aceptan_y_lo_demas_lo_juzga_el_motor(monkeypatch):
    monkeypatch.setenv("MOTOR_DIR", str(MOTOR))
    import guionista_humor as gh
    monkeypatch.setattr(gh, "comprobar_fuentes", lambda ep: [])
    ep, nuevos = _episodio_nuevo(gh)
    assert gh.validar(ep, nuevos) == []
    ep["scenes"][0]["narration"] = "Earl runs."          # sin «you» y demasiado corto
    errs = gh.validar(ep, nuevos)
    assert any("de tú" in e for e in errs) and any("palabras" in e for e in errs)


def test_el_guionista_corrige_con_los_errores_del_validador(monkeypatch):
    import guionista_humor as gh
    monkeypatch.setattr(gh, "comprobar_fuentes", lambda ep: [])
    monkeypatch.setattr(gh, "_pagina", lambda url: "")
    bueno, nuevos = _episodio_nuevo(gh)
    malo = json.loads(json.dumps(bueno)); malo["captions_style"] = "plain"; malo["scenes"][0]["narration"] = "Earl runs."
    prompts = []

    def falsa(texto, **kw):
        prompts.append(texto)
        ep = malo if len(prompts) == 1 else bueno
        return "```json\n" + json.dumps({"episode": ep, "sets_nuevos": [{"id": n, "descripcion": "x"} for n in nuevos]}) + "\n```", "groq/x", {}
    monkeypatch.setattr(gh.ia, "preguntar", falsa)
    r = gh.escribir({"title": "What if"}, {"estilo": "", "gustos": ""}, [], bueno)
    assert r["errores"] == [] and r["intentos"] == 2 and "de tú" in prompts[1] and "karaoke" not in prompts[1].split("FALLÓ")[1]


def test_los_campos_fijos_del_humor_se_arreglan_solos():
    import guionista_humor as gh
    ep = gh.arreglar({"music": "country", "captions_style": "plain", "promise": {"payoff": "s2"},
                      "scenes": [{"id": "s1", "visual": {"transition": "fade"}}, {"id": "s2"}]})
    assert ep["music"] == "pursuit" and ep["captions_style"] == "karaoke" and ep["scenes"][1]["reveal"] is True
    assert all(s["visual"]["transition"] == "cut" for s in ep["scenes"])


def test_reparar_fuentes_copia_la_frase_exacta_de_la_pagina(monkeypatch):
    import guionista_humor as gh
    pagina = "Intro text here. Nine out of 10 people surveyed reported feeling panic when their battery dropped under 20 percent. More text follows."
    monkeypatch.setattr(gh, "_pagina", lambda url: pagina)
    ep = {"sources": [{"id": "a", "url": "https://x"}],
          "claims": [{"id": "c1", "text": "nine out of ten people surveyed felt panic when their battery dropped under 20 percent", "source_ids": ["a"]}]}
    assert gh.reparar_fuentes(ep) == 1
    assert ep["claims"][0]["text"] == "Nine out of 10 people surveyed reported feeling panic when their battery dropped under 20 percent."
