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
    for cand in gh.episodios_humor(8):   # 21-12-2026: el motor endurece normas (diálogo contado → `says`); vale el 1.º que aún pasa
        ep, nuevos = _preparar(gh, cand)
        if gh.validar(ep, nuevos) == []:
            return ep, nuevos
    return ep, nuevos


def _preparar(gh, ep):
    s = json.dumps(ep)
    nombres = sorted({b["bg"] for sc in ep["scenes"] for b in sc["visual"]["beats"] if b.get("bg", "").startswith("toon_")}, key=len, reverse=True)
    for i, n in enumerate(nombres):
        s = s.replace(f'"{n}"', f'"toon_zz{i}"')
    ep = json.loads(s)
    ep["episode_id"] = "2099-01-01-test-earl-01-en"
    ep["exp"] = {"camera": "normal", "frame": "none", "hud": "none", "captions": "karaoke", **ep["exp"]}   # piezas posteriores al episodio
    nuevos = [f"toon_zz{i}" for i in range(len(nombres))]
    for sc in ep["scenes"]:   # ejemplos anteriores al 21-12 con who «gary»: lo arregla el bot como a la IA
        for b in sc["visual"]["beats"]:
            gh.limpiar_rotulos(b)
            if ep["exp"].get("cast") == "solo" and isinstance(b.get("graphic"), list):
                b["graphic"] = [g for g in b["graphic"] if not (isinstance(g, dict) and g.get("who") == "secondary")]
    gh.poner_stages(ep, gh.validar(ep, nuevos))   # escenario renombrado: la acción narrada ya no la «enseña» el sitio (motor 19-12)
    return ep, nuevos


def test_escenarios_nuevos_se_aceptan_y_lo_demas_lo_juzga_el_motor(monkeypatch):
    monkeypatch.setenv("MOTOR_DIR", str(MOTOR))
    import guionista_humor as gh
    monkeypatch.setattr(gh, "comprobar_fuentes", lambda ep: [])
    ep, nuevos = _episodio_nuevo(gh)
    assert gh.validar(ep, nuevos) == []
    ep["scenes"] = [dict(s, narration="Runs.") for s in ep["scenes"]]          # demasiado corto
    errs = gh.validar(ep, nuevos)
    assert any("palabras" in e for e in errs)


def test_el_guionista_corrige_con_los_errores_del_validador(monkeypatch):
    import guionista_humor as gh
    monkeypatch.setattr(gh, "comprobar_fuentes", lambda ep: [])
    monkeypatch.setattr(gh, "_pagina", lambda url: "")
    bueno, nuevos = _episodio_nuevo(gh)
    exp = dict(bueno["exp"])
    monkeypatch.setattr(gh, "plan_motor", lambda idea: {"exp": exp, "how": {d: "" for d in exp}, "palabras": (1, 200)})
    malo = json.loads(json.dumps(bueno)); malo["captions_style"] = "plain"; malo["scenes"] = [dict(s, narration="Runs.") for s in malo["scenes"]]
    prompts = []

    def falsa(texto, **kw):
        prompts.append(texto)
        ep = malo if len(prompts) == 1 else bueno
        return "```json\n" + json.dumps({"episode": ep, "sets_nuevos": [{"id": n, "descripcion": "x"} for n in nuevos]}) + "\n```", "groq/x", {}
    monkeypatch.setattr(gh.ia, "preguntar", falsa)
    r = gh.escribir({"title": "What if"}, {"estilo": "", "gustos": ""}, [], bueno)
    assert r["errores"] == [] and r["intentos"] == 2 and "palabras" in prompts[1].split("FALLÓ")[1] and "karaoke" not in prompts[1].split("FALLÓ")[1]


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


def test_el_exp_lo_pone_el_plan_del_motor_y_no_la_ia():
    """15-12-2026: 0 de 3 borradores listos; faltaban piezas nuevas (camera, frame, hud, captions) o la IA inventaba opciones."""
    import guionista_humor as gh
    from cutaway.engine import experiments as X
    plan = gh.plan_motor({"title": "What if"})
    assert set(plan["exp"]) == set(X.bank()) and plan["exp"]["fact"] == "none"
    ep = gh.arreglar({"exp": {"format": "pov_escalation"}, "scenes": [{"id": "s1", "claim_ids": ["c1"]}, {"id": "s2"}]}, plan["exp"])
    assert ep["exp"] == plan["exp"] and not any("claim_ids" in sc for sc in ep["scenes"])
    errs = X.check(ep)
    assert not any("no existe" in e or "exp.pace" in e or "exp.music" in e or "exp.captions" in e or "exp.fact" in e for e in errs)


def test_los_episodios_de_prueba_no_sirven_de_ejemplo():
    import guionista_humor as gh
    assert all(ep.get("lane") != "test" for ep in gh.episodios_humor(5))


def test_mejorar_humor_reescribe_una_vez_y_se_queda_el_mejor(monkeypatch):
    import guionista_humor as g
    flojo = {"episode": {"scenes": [{"id": "s1", "narration": "meh"}]}, "errores": []}
    bueno = {"episode": {"scenes": [{"id": "s1", "narration": "ja"}]}, "errores": []}
    avisos = []
    monkeypatch.setattr(g, "escribir", lambda *a, correcciones="", **k: avisos.append(correcciones) or bueno)
    monkeypatch.setattr(g, "revisar", lambda ep, n: {"nota": 8})
    rev = {"nota": 4, "arreglos": ["más absurdo"]}
    assert g.mejorar_humor(flojo, rev, {}, {}, [], {}, 7) == (bueno, {"nota": 8})
    assert "más absurdo" in avisos[0] and len(avisos) == 1
    monkeypatch.setattr(g, "revisar", lambda ep, n: {"nota": 3})
    assert g.mejorar_humor(flojo, rev, {}, {}, [], {}, 7) == (flojo, rev)      # peor: se queda el primero
    assert g.mejorar_humor(flojo, {"nota": 9}, {}, {}, [], {}, 7)[0] is flojo and len(avisos) == 2   # bueno: no se toca


def test_el_gag_del_organo_en_el_hombro_esta_gastado():
    import guionista_humor as gh
    ep = {"scenes": [{"narration": "Friday, the candle smoke relocates your liver to your shoulder."}]}
    assert gh.chistes_gastados(ep)
    assert not gh.chistes_gastados({"scenes": [{"narration": "You shrug one shoulder. Then Gary brings liver."}]})


def test_sin_tiempo_guarda_lo_hecho_y_deja_informe(monkeypatch, tmp_path):
    """Claude 16-12-2026: el Diario cortó la sala a los 35 min y no quedó ni informe."""
    import guionista_humor as gh
    (tmp_path / "2099-01-01.json").write_text(json.dumps({"ideas": [{"title": "Uno"}, {"title": "Dos"}]}), encoding="utf-8")
    monkeypatch.setattr(gh, "CARPETA", tmp_path)
    monkeypatch.setattr(gh, "normas_motor", lambda: {"gustos": "", "estilo": ""})
    monkeypatch.setattr(gh, "episodios_humor", lambda n=3: [{"scenes": []}])
    monkeypatch.setattr(gh.ia, "preguntar", lambda *a, **k: ('{"elegidas": [{"n": 1}, {"n": 2}]}', "x/y", {}))
    monkeypatch.setattr(gh, "escribir", lambda *a, **k: {"episode": {"scenes": []}, "sets_nuevos": [], "errores": [], "modelo": "m", "intentos": 1})
    monkeypatch.setattr(gh, "revisar", lambda *a: {"nota": 4, "problemas": [], "arreglos": []})
    monkeypatch.setattr(gh, "queda_tiempo", lambda *a: False)
    informe = {}
    monkeypatch.setattr(gh, "escribir_informe", lambda bot, d: informe.update(d))
    assert gh.run() == "0/2 borradores listos (1 sin tiempo)"
    assert [f.name for f in (tmp_path / "borradores").glob("*/*.json")] == ["uno.json"] and "Dos" in informe["Problemas"][0]


def test_atmos_y_experiment_se_normalizan():
    import guionista_humor as G
    ep = {"scenes": [{"id": "s1", "visual": {"bg": "toon_x", "beats": [
        {"time_of_day": "day", "weather": "sunny"}, {"time_of_day": "evening", "weather": "Rainy"}, {"time_of_day": "night"}]}}]}
    G.arreglar(ep, {"opening": "absurd_question", "format": "spiral"})
    b = ep["scenes"][0]["visual"]["beats"]
    assert "time_of_day" not in b[0] and "weather" not in b[0]
    assert b[1] == {"time_of_day": "sunset", "weather": "rain"} and b[2] == {"time_of_day": "night"}
    assert 8 <= len(ep["experiment"]) <= 140


def test_drop_inventado_y_guiones_sueltos_se_arreglan():
    """19-12-2026: «drop: yogurt/lox» y «—» suelto tumbaron el borrador de la secta de los snacks."""
    import guionista_humor as G
    ep = {"scenes": [{"id": "s1", "narration": "Fake death — Rabbi winks & leaves.",
                      "visual": {"beats": [{"drop": "yogurt"}, {"drop": "Gifts"}, {"drop": "cans"}]}}]}
    G.arreglar(ep)
    sc = ep["scenes"][0]
    assert sc["narration"] == "Fake death, Rabbi winks and leaves."
    assert [b.get("drop") for b in sc["visual"]["beats"]] == [None, "presents", "cans"]


def test_poner_stages_desde_el_validador():
    import guionista_humor as G
    ep = {"scenes": [{"id": "s5", "visual": {"beats": [{"head": "FUDGE", "hi": "SWEAR"}, {"head": "X-RAY SHOWS", "hi": "TONGUE", "insert": "x"}, {"head": "END"}]}}]}
    errs = ['escena s5: la narración dice «x-ray» y no se ve: pon "stage": "doctor" en el beat de esa frase (médico…)', "otro error"]
    assert G.poner_stages(ep, errs) == 1
    b = ep["scenes"][0]["visual"]["beats"][1]
    assert b["stage"] == "doctor" and "insert" not in b


def test_json_con_coma_que_falta_dentro_de_una_linea():
    from comun import json_ia
    roto = '{"episode": {"scenes": [{"id": "s1" "narration": "hi"}]}, "sets_nuevos": []}'
    assert json_ia(roto, reparar=True)["episode"]["scenes"][0]["id"] == "s1"


def test_arreglar_quita_sello_largo_foto_sin_url_y_viral_ref_inexistente():
    import guionista_humor as G
    ep = {"viral_ref": "ideas/virales/no-existe-nunca.md",
          "scenes": [{"id": "s1", "narration": "Hi.", "visual": {"beats": [
              {"stamp": "DO NOT READ RULE 6", "graphic": [{"type": "photo", "x": 0.5}]},
              {"stamp": "DENIED", "graphic": [{"type": "mascot"}, {"type": "photo"}]}]}}]}
    G.arreglar(ep)
    b0, b1 = ep["scenes"][0]["visual"]["beats"]
    assert "stamp" not in b0 and "graphic" not in b0
    assert b1["stamp"] == "DENIED" and b1["graphic"] == [{"type": "mascot"}]
    assert "viral_ref" not in ep


def test_cam_inventada_y_extras_fuera_del_3d_se_arreglan():
    import guionista_humor as gh
    bs = [{"bg": "toon_gym", "cam": "shake"}, {"bg": "toon_gym", "cam": "glide right"}, {"bg": "toon_gym", "cam": "zoom punch"},
          {"bg": "toon_gym", "cam": "zoom punch", "insert": {"x": 1}}, {"bg": "toon_gym", "cam": "Orbit", "extras": ["a"]},
          {"bg": "office", "extras": ["a"]}]
    for b in bs:
        gh.limpiar_cam(b)
    assert "cam" not in bs[0] and bs[1]["cam"] == "track" and "cam" not in bs[2] and bs[3]["cam"] == "crash"
    assert bs[4]["cam"] == "orbit" and bs[4]["extras"] == ["a"] and "extras" not in bs[5]
