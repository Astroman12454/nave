"""Sala de guionistas de Earl (Mayday Atlas, solo humor; Luis, 12-12-2026).

Tres papeles con IAs gratuitas (bots/ia.py), para que Claude solo revise y construya los escenarios nuevos:
  1. Juez: de las premisas del día (ideas_humor.py) elige las mejores según los gustos de Luis del manual del motor.
  2. Guionista: convierte cada premisa en un episodio completo en el formato del motor (disaster-autopilot).
  3. Revisor: otra IA distinta puntúa el humor; además el validador REAL del motor y la comprobación de fuentes
     (cada dato tiene que estar tal cual en su página) deciden si el borrador pasa. Con errores, el Guionista corrige.

Lee el motor en ./motor (el workflow lo descarga). Deja los borradores en
guiones/propuestos/mayday-atlas-humor/borradores/<fecha>/<slug>.json. Nunca renderiza ni publica.
"""
from __future__ import annotations

import html
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

import ia
from comun import RAIZ, config, ejecutar, escribir_informe, hoy

MOTOR = Path(os.environ.get("MOTOR_DIR", RAIZ / "motor"))
CARPETA = RAIZ / "guiones" / "propuestos" / "mayday-atlas-humor"
POSES = "tread panic point think cheer shrug facepalm talk run stand cross_arms wave sit look flex walk punch fall"
MOODS = "smug shock happy scared angry fear pain"
CAMS = "whip orbit spin track crane dutch vertigo (crash y push solo en beats con \"insert\")"
ESCRITORES = ["gemini", "groq", "openrouter", "nvidia"]      # Gemini primero: es el único que busca fuentes en Google
REVISORES = ["groq", "nvidia", "openrouter", "gemini"]      # otra IA distinta revisa


def _seccion(texto: str, desde: str, hasta: str) -> str:
    i = texto.find(desde)
    if i < 0:
        return ""
    j = texto.find(hasta, i + len(desde))
    return texto[i:j if j > 0 else i + 4000].strip()


def normas_motor() -> dict[str, str]:
    fmt = (MOTOR / "cutaway" / "EPISODE_FORMAT.md").read_text(encoding="utf-8")
    cla = (MOTOR / "CLAUDE.md").read_text(encoding="utf-8")
    return {"gustos": _seccion(fmt, "### Qué ideas elige Luis", "### Humor con Mayday Mike"),
            "estilo": _seccion(cla, "## Humor de Earl", "\n## ") or _seccion(fmt, "### Estilo del humor", "### Qué ideas")}


def episodios_humor(n: int = 3) -> list[dict]:
    out = []
    for f in sorted((MOTOR / "episodes").glob("20*.json"), reverse=True):
        try:
            ep = json.loads(f.read_text(encoding="utf-8"))
        except ValueError:
            continue
        if ep.get("format") == "humor":
            out.append(ep)
        if len(out) == n:
            break
    return out


def ejemplos_tono(n: int = 5) -> str:
    """Narración de los últimos vídeos de Earl que hizo Claude y aprobó Luis: el nivel de humor que se busca."""
    out = []
    for ep in episodios_humor(n):
        out.append(f"- {ep.get('title')}: " + " ".join(s.get("narration", "") for s in ep.get("scenes", [])))
    return "\n".join(out)


def _json(salida: str) -> dict:
    m = re.search(r"```json\s*(\{.*\})\s*```", salida, re.S) or re.search(r"(\{.*\})", salida, re.S)
    if not m:
        raise ValueError("la IA no devolvió JSON")
    return json.loads(m.group(1))


def _slug(t: str) -> str:
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", t.lower())).strip("-")[:40] or "earl"


PROMPT_JUEZ = """Eres el jefe de guion de «Mayday Atlas» (Shorts de humor en inglés con EARL, paleto estadounidense, formato «What if…»).
Estos son los gustos de Luis, el dueño del canal (lo que SÍ y lo que NO elige):
{gustos}

Premisas de hoy:
{ideas}

Elige las {n} mejores para hacerse virales EN NUESTRO ESTILO (no por parecerse a otro canal) y descarta las que caen en un «No».
Cada elegida con una mecánica de chiste distinta. Devuelve SOLO JSON:
```json
{{"elegidas": [{{"n": 1, "por_que": "una frase"}}], "descartadas": [{{"n": 2, "por_que": "una frase"}}]}}
```"""

PROMPT_GUION = """Eres el guionista de Earl en «Mayday Atlas». Escribe UN episodio completo en el formato JSON del motor de vídeo.

PREMISA ELEGIDA:
{idea}

NIVEL DE HUMOR QUE BUSCAMOS (narraciones de vídeos de Earl ya aprobados; iguala o supera este nivel, sin copiar sus chistes):
{tono}

ESTILO DEL HUMOR (normas del motor, obligatorias):
{estilo}

REGLAS QUE EL VALIDADOR COMPRUEBA (si fallas una, el guion se rechaza):
- "format": "humor", "pillar": "comedy", "style": "infographic", "captions_style": "karaoke", "loop": false, "part": 1, "parts": 1,
  "hook": {{"type": "ending_first"}}, "protagonist": {{"name": "Earl", "goal": "…"}}, "promise": {{"line": "pregunta que engancha", "payoff": "id de la última escena"}}.
- La PRIMERA frase de la escena 1 le habla al espectador de tú ("You…", "If you…", "Your…"). Total de narración: 55–100 palabras.
- Escena 1 = el momento más loco del final (ending_first) y comparte un claim con las últimas escenas; la última escena trae un claim nuevo.
- Todas las escenas con "transition": "cut". Cada escena tiene "claim_ids" (o "framing": true si no afirma ningún hecho).
- Datos REALES solo con fuente: cada claim es una frase COPIADA TAL CUAL de la página de su fuente (url real que se pueda abrir). Los chistes son inventados; los datos no.
- Escenarios: todos NUEVOS y de esta historia, con nombre "toon_<sitio>" (y variantes "toon_<sitio>_<algo>"). No uses ninguno de estos ya usados: {usados}.
  Describe cada escenario nuevo COMPLETO en 3D (las 4 paredes, techo y lo que se ve por las ventanas; exteriores en todas direcciones).
- LISTA EXACTA (cada punto lo mira el validador):
  1. Primera frase: ≤10 palabras, con «you/your», y ya es el momento más loco.
  2. «Earl» aparece en la narración de las escenas 1 y 2 y en la de las 2 últimas.
  3. promise.line aparece TAL CUAL dentro de la narración de la escena 1 o 2.
  4. El claim c1 va en la escena 1 y en las últimas; la escena del desenlace (promise.payoff) lleva "reveal": true y un claim NUEVO (c2) que no salió antes.
  5. Cada ≤11 palabras de narración cambia el titular (un beat nuevo); cada beat menos el primero lleva "on": la palabra de la narración donde empieza, en orden.
  6. La última frase del vídeo es una pregunta al espectador dicha en voz alta (p. ej. "Would you have done it too?"), nunca de dos opciones.
- Beats: "head" y "hi" en MAYÚSCULAS (≤14 caracteres cada uno), "graphic": {{"type": "mascot", "who": "earl", "pose": …, "mood": …, "x": 0.36}}, "bg", "cam".
  Poses: {poses}. Moods: {moods}. Cámaras (varía en cada beat): {cams}. Un plano nuevo cambia de escenario u objeto, no solo de cámara.

EJEMPLO REAL DE UN EPISODIO QUE PASÓ EL VALIDADOR (copia la estructura, NO el contenido):
{ejemplo}
{correcciones}
Devuelve SOLO JSON: {{"episode": {{…episodio completo, episode_id "{fecha}-<slug>-01-en"…}},
 "sets_nuevos": [{{"id": "toon_…", "descripcion": "escenario 3D completo"}}]}}"""

PROMPT_REVISOR = """Eres el revisor de humor de «Mayday Atlas» (EARL, paleto estadounidense, «What if…», estilo @elrizoloco, de tú al espectador).
Gustos de Luis:
{gustos}

Así suenan los vídeos de Earl ya aprobados (el listón):
{tono}

Narración del borrador (escena por escena):
{narracion}

Puntúa de 1 a 10 si es gracioso, si hay remate en cada frase, si la consecuencia crece hasta un final absurdo y físico, y si encaja
con los gustos de Luis. Devuelve SOLO JSON: {{"nota": 7, "problemas": ["…"], "arreglos": ["…"]}}"""


_PAGINAS: dict[str, str] = {}


def _pagina(url: str) -> str:
    if url not in _PAGINAS:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                crudo = r.read(3_000_000).decode("utf-8", "replace")
            crudo = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", crudo)
            plano = html.unescape(re.sub(r"<[^>]+>", " ", crudo))
            _PAGINAS[url] = re.sub(r"\s+", " ", plano).replace("’", "'").replace("“", '"').replace("”", '"')
        except Exception:   # noqa: BLE001
            _PAGINAS[url] = ""
    return _PAGINAS[url]


def reparar_fuentes(ep: dict) -> int:
    """Si un claim está casi igual en su fuente, se sustituye por la frase EXACTA de la página (el motor exige el texto tal cual)."""
    import difflib
    urls, arreglados = {s.get("id"): s.get("url", "") for s in ep.get("sources", [])}, 0
    for c in ep.get("claims", []):
        texto = re.sub(r"\s+", " ", c.get("text", "")).strip()
        for sid in c.get("source_ids", []):
            pag = _pagina(urls.get(sid, ""))
            if not pag or texto.lower() in pag.lower():
                continue
            frases = [f.strip() for f in re.split(r"(?<=[.!?])\s+", pag) if 30 <= len(f.strip()) <= 400]
            mejor = max(frases, key=lambda f: difflib.SequenceMatcher(None, f.lower(), texto.lower()).ratio(), default="")
            if mejor and difflib.SequenceMatcher(None, mejor.lower(), texto.lower()).ratio() >= 0.6:
                c["text"], arreglados = mejor, arreglados + 1
                break
    return arreglados


def comprobar_fuentes(ep: dict) -> list[str]:
    """Cada claim tiene que estar tal cual en la página de su fuente (como exige el motor)."""
    errs = []
    urls = {s.get("id"): s.get("url", "") for s in ep.get("sources", [])}
    for c in ep.get("claims", []):
        aguja = re.sub(r"\s+", " ", c.get("text", "")).strip().lower().replace("’", "'")
        if not aguja:
            errs.append(f"claim {c.get('id')}: sin texto")
        elif not any(aguja in _pagina(urls.get(sid, "")).lower() for sid in c.get("source_ids", [])):
            errs.append(f"claim {c.get('id')}: el texto no aparece tal cual en su fuente (o la fuente no abre)")
    return errs


def pistas_fuentes(ep: dict, n: int = 3) -> list[str]:
    """Para cada claim que no está tal cual en su fuente: las frases REALES más parecidas de esa página, para copiarlas
    en el siguiente intento (error repetido 12-12: 7 de 8 borradores con «falta fuente»)."""
    import difflib
    urls, pistas = {s.get("id"): s.get("url", "") for s in ep.get("sources", [])}, []
    for c in ep.get("claims", []):
        texto = re.sub(r"\s+", " ", c.get("text", "")).strip().lower()
        for sid in c.get("source_ids", [])[:1]:
            url = urls.get(sid, "")
            pag = _pagina(url)
            if not pag:
                pistas.append(f"- claim {c.get('id')}: la fuente {url or '(sin url)'} NO ABRE; usa otra url real (mejor Wikipedia)")
                continue
            if texto and texto in pag.lower():
                continue
            frases = [f.strip() for f in re.split(r"(?<=[.!?])\s+", pag) if 40 <= len(f.strip()) <= 220]
            mejores = sorted(frases, key=lambda f: difflib.SequenceMatcher(None, f.lower(), texto).ratio(), reverse=True)[:n]
            if mejores:
                pistas.append(f"- claim {c.get('id')}: copia LETRA A LETRA una de estas frases reales de {url}: "
                              + " | ".join(f"«{f}»" for f in mejores))
    return pistas


MUSICA = ["pursuit", "tension_v2", "mystery", "conspiracy", "dread", "cold_case"]


def arreglar(ep: dict) -> dict:
    """Campos fijos del humor que no dependen de la IA: se ponen bien siempre (menos errores tontos, menos reintentos)."""
    ep.update({"format": "humor", "pillar": "comedy", "style": "infographic", "captions_style": "karaoke", "loop": False,
               "part": 1, "parts": 1, "hook": {"type": "ending_first"}, "characters": [],
               "variety_exception": "Luis 12-12-2026: máquina en automático, solo humor con Earl (3 vídeos al día)"})
    if ep.get("music") not in MUSICA:
        ep["music"] = "pursuit"
    pago = (ep.get("promise") or {}).get("payoff")
    for i, sc in enumerate(ep.get("scenes", [])):
        sc.setdefault("visual", {})["transition"] = "cut"
        if sc.get("id") == pago:
            sc["reveal"] = True
    return ep


def validar(ep: dict, sets_nuevos: list[str]) -> list[str]:
    """Validador real del motor. Los escenarios nuevos aún no existen en el motor: ese aviso se acepta (los construye Claude)."""
    sys.path.insert(0, str(MOTOR))
    from cutaway.engine import validate as V   # noqa: E402
    nuevos = set(sets_nuevos)
    return [e for e in V.validate(ep)
            if not (" no existe" in e and any(f"'{s}'" in e for s in nuevos))] + comprobar_fuentes(ep)


def escribir(idea: dict, normas: dict, usados: list[str], ejemplo: dict, intentos: int = 2) -> dict:
    correcciones, ultimo = "", None
    for intento in range(1, intentos + 1):
        texto = PROMPT_GUION.format(idea=json.dumps(idea, ensure_ascii=False), estilo=normas["estilo"][:3500], usados=", ".join(usados) or "(ninguno)",
                                    poses=POSES, moods=MOODS, cams=CAMS, tono=ejemplos_tono(), ejemplo=json.dumps(ejemplo, ensure_ascii=False)[:9000],
                                    correcciones=correcciones, fecha=hoy())
        print(f"  guionista · intento {intento} · {idea.get('title')}", flush=True)
        try:
            salida, modelo, _ = ia.preguntar(texto, buscar=True, solo=ESCRITORES, timeout=150)
        except RuntimeError as e:
            ultimo = {"episode": None, "sets_nuevos": [], "errores": [f"IA: {str(e)[:300]}"], "modelo": "-", "intentos": intento}
            continue
        try:
            datos = _json(salida)
            ep, sets = arreglar(datos["episode"]), datos.get("sets_nuevos", [])
            reparar_fuentes(ep)
            errs = validar(ep, [s.get("id", "") for s in sets])
        except (ValueError, KeyError, TypeError) as e:
            ep, sets, errs = None, [], [f"formato: {e}"]
        ultimo = {"episode": ep, "sets_nuevos": sets, "errores": errs, "modelo": modelo, "intentos": intento}
        if not errs:
            return ultimo
        correcciones = "\nTU BORRADOR ANTERIOR FALLÓ ESTO EN EL VALIDADOR; corrígelo todo:\n" + "\n".join(f"- {e}" for e in errs[:15]) + "\n"
        if ep and any(e.startswith("claim ") for e in errs):
            correcciones += "FRASES REALES PARA LOS DATOS (el claim tiene que ser una de ellas, tal cual):\n" + "\n".join(pistas_fuentes(ep)) + "\n"
    return ultimo


def revisar(ep: dict, normas: dict) -> dict:
    narr = "\n".join(f"{s.get('id')}: {s.get('narration', '')}" for s in ep.get("scenes", []))
    try:
        salida, modelo, _ = ia.preguntar(PROMPT_REVISOR.format(gustos=normas["gustos"][:3000], tono=ejemplos_tono(3), narracion=narr), solo=REVISORES, timeout=120)
        r = _json(salida)
        r["modelo"] = modelo
        return r
    except Exception as e:   # noqa: BLE001
        return {"nota": None, "problemas": [f"revisor sin respuesta: {str(e)[:120]}"], "arreglos": []}


def run() -> str:
    cfg = config().get("guionista_humor", {"guiones_por_dia": 3, "nota_minima": 7})
    fichero = sorted(CARPETA.glob("20*.json"))[-1] if list(CARPETA.glob("20*.json")) else None
    if not fichero:
        return "sin premisas (falta ideas_humor)"
    ideas = json.loads(fichero.read_text(encoding="utf-8")).get("ideas", [])
    normas, previos = normas_motor(), episodios_humor()
    if not previos:
        raise RuntimeError("no encuentro episodios de humor del motor en ./motor/episodes")
    usados = sorted({b.get("bg") for ep in previos for s in ep.get("scenes", []) for b in s.get("visual", {}).get("beats", []) if str(b.get("bg", "")).startswith("toon_")})

    lista = "\n".join(f"{n}. {i.get('title')} — {i.get('premise', '')}" for n, i in enumerate(ideas, 1))
    print(f"juez · {len(ideas)} premisas", flush=True)
    salida, modelo_juez, _ = ia.preguntar(PROMPT_JUEZ.format(gustos=normas["gustos"], ideas=lista, n=cfg["guiones_por_dia"]), solo=REVISORES)
    juicio = _json(salida)
    elegidas = [e for e in juicio.get("elegidas", []) if 1 <= int(e.get("n", 0)) <= len(ideas)][: cfg["guiones_por_dia"]]

    destino = CARPETA / "borradores" / hoy()
    destino.mkdir(parents=True, exist_ok=True)
    filas, listos = [], 0
    for e in elegidas:
        idea = ideas[int(e["n"]) - 1]
        b = escribir(idea, normas, usados, previos[0])
        print(f"  revisor · {idea.get('title')} · {len(b['errores'])} errores", flush=True)
        rev = revisar(b["episode"], normas) if b["episode"] else {"nota": None, "problemas": ["sin episodio"], "arreglos": []}
        nota_ok = isinstance(rev.get("nota"), (int, float)) and rev["nota"] >= cfg["nota_minima"]
        solo_fuentes = bool(b["errores"]) and all(e.startswith("claim ") or "claim" in e and "fuente" in e for e in b["errores"])
        estado = ("listo para Claude" if nota_ok else "revisar humor") if not b["errores"] else ("falta fuente" if solo_fuentes else "con errores")
        listos += estado == "listo para Claude"
        b.update({"idea": idea, "por_que": e.get("por_que", ""), "revisor": rev, "estado": estado})
        (destino / f"{_slug(idea.get('title', 'earl'))}.json").write_text(json.dumps(b, ensure_ascii=False, indent=2), encoding="utf-8")
        usados += [s.get("id", "") for s in b["sets_nuevos"]]     # los siguientes borradores tampoco repiten
        filas.append(f"- **{idea.get('title')}** → {estado} · nota {rev.get('nota')} · {len(b['errores'])} errores · "
                     f"{len(b['sets_nuevos'])} escenarios nuevos · {b['modelo']} ({b['intentos']} intentos)")
    escribir_informe("guionista-humor", {
        "Hecho": [f"- Juez ({modelo_juez}) eligió {len(elegidas)} de {len(ideas)} premisas; guionista y revisor con IAs gratuitas distintas."],
        "Encontrado": filas or ["- Ninguna premisa elegida."],
        "Propongo": [f"- Claude revisa los borradores de `guiones/propuestos/mayday-atlas-humor/borradores/{hoy()}/`, construye los escenarios nuevos y produce."]})
    return f"{listos}/{len(elegidas)} borradores listos"


if __name__ == "__main__":
    ejecutar("guionista-humor", run)
