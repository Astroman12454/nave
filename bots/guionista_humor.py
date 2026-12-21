"""Sala de guionistas de Earl (Mayday Atlas, solo humor; Luis, 12-12-2026).

Tres papeles con IAs gratuitas (bots/ia.py), para que Claude solo revise y construya los escenarios nuevos:
  1. Juez: de las premisas del día (ideas_humor.py) elige las mejores según los gustos de Luis del manual del motor.
  2. Guionista: convierte cada premisa en un episodio completo en el formato del motor (disaster-autopilot).
  3. Revisor: otra IA distinta puntúa el humor; además el validador REAL del motor y la comprobación de fuentes
     (cada dato tiene que estar tal cual en su página) deciden si el borrador pasa. Con errores, el Guionista corrige.

El experimento (`exp`) lo decide el motor (`cutaway.engine.experiments.plan`), nunca la IA (15-12-2026).

Lee el motor en ./motor (el workflow lo descarga). Deja los borradores en
guiones/propuestos/mayday-atlas-humor/borradores/<fecha>/<slug>.json. Nunca renderiza ni publica.
"""
from __future__ import annotations

import html
import json
import os
import re
import sys
import time
import urllib.request
from pathlib import Path

import ia
from comun import RAIZ, config, ejecutar, escribir_informe, hoy, json_ia

MOTOR = Path(os.environ.get("MOTOR_DIR", RAIZ / "motor"))
CARPETA = RAIZ / "guiones" / "propuestos" / "mayday-atlas-humor"
POSES = "tread panic point think cheer shrug facepalm talk run stand cross_arms wave sit look flex walk punch fall"
MOODS = "smug shock happy scared angry fear pain"
CAMS = "whip orbit spin track crane dutch vertigo (crash y push solo en beats con \"insert\")"
ESCRITORES = ["gemini", "groq", "openrouter", "nvidia"]      # Gemini primero: es el único que busca fuentes en Google
REVISORES = ["groq", "nvidia", "openrouter", "gemini"]      # otra IA distinta revisa

# Claude 16-12-2026: el Diario cortó la sala a los 35 min (2 de 3 ideas a medias, sin informe). Presupuesto propio, por debajo del corte:
PRESUPUESTO_S = 29 * 60     # no se empieza nada que no quepa; el informe y los borradores hechos se guardan siempre
INTENTO_S = 6 * 60          # lo que ha llegado a tardar un intento (≈5 min el 16-12)
_inicio = time.monotonic()


def queda_tiempo(necesario: float = INTENTO_S) -> bool:
    return time.monotonic() - _inicio + necesario <= PRESUPUESTO_S


# Gags ya gastados: la IA los copia de los ejemplos (16-12-2026: el órgano que se muda al hombro salió en 4 guiones en 3 días).
GASTADOS = {
    "el órgano que se muda de sitio (hígado al hombro)":
        r"\b(liver|stomach|kidneys?|organs?|spleen)\b[^.!?]*\b(shoulders?|brooklyn|elbows?|knees?|neck)\b",
}


def chistes_gastados(ep: dict) -> list[str]:
    texto = " ".join(s.get("narration") or "" for s in ep.get("scenes") or []).lower()
    return [f"chiste gastado: {n}; ya salió en vídeos recientes, cámbialo por uno propio de esta historia" for n, p in GASTADOS.items() if re.search(p, texto)]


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
        if ep.get("format") == "humor" and ep.get("lane") != "test":   # las pruebas llevan piezas que un vídeo de verdad no puede usar
            out.append(ep)
        if len(out) == n:
            break
    return out


def plan_motor(idea: dict) -> dict:
    """Combinación del experimento que pide el motor (Luis, 14-12-2026) → {exp, how}. La decide el motor, no la IA
    (15-12-2026: 0 de 3 borradores válidos; copiaban el exp del ejemplo y el prompt aún pedía las normas anteriores).
    «fact» va a none: las fuentes inventadas eran el otro fallo repetido; si el vídeo lleva dato, lo añade la producción."""
    sys.path.insert(0, str(MOTOR))
    from cutaway.engine import experiments as X   # noqa: E402
    p = X.plan(seed=f"{hoy()}-{idea.get('title', '')}")
    exp = {**p["exp"], "fact": "none"}
    banco = X.bank()
    how = {d: banco[d]["options"][o].get("how", "") for d, o in exp.items()}
    lo, hi = banco["length"]["options"][exp["length"]]["words"]
    return {"exp": exp, "how": how, "palabras": (lo, hi)}


def ejemplos_tono(n: int = 5) -> str:
    """Narración de los últimos vídeos de Earl que hizo Claude y aprobó Luis: el nivel de humor que se busca."""
    out = []
    for ep in episodios_humor(n):
        out.append(f"- {ep.get('title')}: " + " ".join(s.get("narration", "") for s in ep.get("scenes", [])))
    return "\n".join(out)


def _json(salida: str) -> dict:
    return json_ia(salida, reparar=True)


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

PLAN DEL EXPERIMENTO (obligatorio; si el estilo, la idea o el ejemplo dicen otra cosa, manda el plan):
{plan}

REGLAS QUE EL VALIDADOR COMPRUEBA (si fallas una, el guion se rechaza):
- "format": "humor", "pillar": "comedy", "style": "infographic", "part": 1, "parts": 1, "protagonist": {{"name": "Earl", "goal": "…"}},
  "promise": {{"line": "…", "payoff": "id de la última escena"}}, "experiment": 8–140 caracteres con lo que prueba este vídeo.
- Total de narración: entre {pal_min} y {pal_max} palabras (cuéntalas). Primera frase ≤10 palabras, con la entrada y el narrador del plan.
- Solo acaba en pregunta la primera frase si opening es absurd_question, y la última si ending es question o cliffhanger. Si opening y format se contradicen en la primera frase, manda opening. Nunca una pregunta de dos opciones.
- Sin datos reales: "sources": [], "claims": [], y cada escena con "framing": true y sin "claim_ids".
- Todas las escenas con "transition": "cut". La escena del desenlace (promise.payoff) lleva "reveal": true.
- Escenarios: todos NUEVOS y de esta historia, con nombre "toon_<sitio>" (y variantes "toon_<sitio>_<algo>"). No uses ninguno de estos ya usados: {usados}.
  Describe cada escenario nuevo COMPLETO en 3D (las 4 paredes, techo y lo que se ve por las ventanas; exteriores en todas direcciones).
- Chistes propios de ESTA historia: no copies gags de los ejemplos ni de las normas. Prohibidos por repetidos: {gastados}.
- Si habla alguien que sale en plano (cajera, policía, jefe, familia…), NUNCA lo cuentes («the cashier asks…», «mom says that…»): su frase va
  en estilo directo dentro de la narración de la escena, que lleva "says": [{{"who": "<cashier|cop|boss|…>", "text": "<su frase exacta>"}}] (trozo EXACTO de narration; tiene que salir en esa escena con su mascota "who"; mascotas nunca).
- "cam" solo de esta lista o nada (cámara quieta en la mitad de los beats): {cams}. Nada de «shake», «zoom», «pan» ni «glide».
- Cada ≤11 palabras de narración cambia el titular (un beat nuevo); cada beat menos el primero lleva "on": la palabra de la narración donde empieza, en orden.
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

Final pedido por el experimento (no lo critiques, juzga si está bien hecho): {final}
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


HORAS = {"sunset": "sunset", "evening": "sunset", "dusk": "sunset", "golden_hour": "sunset", "sundown": "sunset",
         "night": "night", "midnight": "night", "late_night": "night", "nighttime": "night"}
CLIMAS = {"rain": "rain", "rainy": "rain", "raining": "rain", "snow": "snow", "snowy": "snow", "snowing": "snow",
          "storm": "storm", "stormy": "storm", "thunderstorm": "storm", "wind": "wind", "windy": "wind"}


def limpiar_atmos(b: dict) -> None:
    """time_of_day solo sunset|night y weather solo rain|snow|storm|wind (motor 18-12-2026). La IA escribe «day», «evening»,
    «sunny»…: se traducen a lo que existe o se quitan (de día y sin clima es lo normal). 19-12-2026: 7 errores de esto en un borrador."""
    for campo, tabla in (("time_of_day", HORAS), ("weather", CLIMAS)):
        if campo in b:
            v = tabla.get(str(b[campo]).strip().lower().replace(" ", "_").replace("-", "_"))
            if v:
                b[campo] = v
            else:
                b.pop(campo)


DROPS = {"balls", "boxes", "cans", "money", "pizza", "presents"}


def limpiar_drop(b: dict) -> None:
    """drop solo balls|boxes|cans|money|pizza|presents (motor 18-12-2026). La IA inventa «yogurt», «lox»…: plural/sinónimo
    al que existe o fuera (19-12-2026, borrador de la secta de los snacks)."""
    if "drop" not in b:
        return
    v = str(b["drop"]).strip().lower()
    v = {"ball": "balls", "box": "boxes", "can": "cans", "beer": "cans", "beers": "cans", "cash": "money", "dollars": "money",
         "bills": "money", "gift": "presents", "gifts": "presents", "present": "presents", "pizzas": "pizza"}.get(v, v)
    if v in DROPS:
        b["drop"] = v
    else:
        b.pop("drop")


WHO_ALIAS = {"gary": "secondary", "neighbor": "secondary", "neighbour": "secondary"}


def limpiar_rotulos(b: dict) -> None:
    """21-12-2026: 6 de los 22 errores de la sala eran `stamp` de frases largas («DO NOT READ RULE 6») y fotos sin url ni
    licencia (el humor no lleva fotos reales). El sello solo vale con 2–14 letras; lo demás se quita sin gastar intento."""
    st = b.get("stamp")
    if st is not None and not (isinstance(st, str) and 2 <= len(st.strip()) <= 14):
        b.pop("stamp")
    g = b.get("graphic")
    for m in (g if isinstance(g, list) else [g]):   # 21-12-2026: el motor rechaza who «gary» (saldría un muñeco plano)
        if isinstance(m, dict) and m.get("type") == "mascot" and str(m.get("who", "")).lower() in WHO_ALIAS:
            m["who"] = WHO_ALIAS[str(m["who"]).lower()]
    if isinstance(g, list):
        g[:] = [x for x in g if not (isinstance(x, dict) and x.get("type") == "photo" and not x.get("url"))]
        if not g:
            b.pop("graphic")


CAMS = {"orbit", "vertigo", "crane", "dutch", "whip", "crash", "push", "spin", "track", "face"}
CAM_ALIAS = {"pan": "track", "glide": "track", "slide": "track", "dolly": "track", "follow": "track", "tracking": "track",
             "whip_pan": "whip", "whippan": "whip", "swish": "whip", "rotate": "orbit", "circle": "orbit", "arc": "orbit",
             "tilt": "dutch", "jib": "crane", "rise": "crane", "boom": "crane", "dolly_zoom": "vertigo", "zoom": "push",
             "zoom_in": "push", "push_in": "push", "zoom_punch": "crash", "punch": "crash", "punch_in": "crash"}


def limpiar_cam(b: dict) -> None:
    """21-12-2026: en las pruebas de Earl de las 14:00 la IA escribió `cam` «shake», «zoom punch», «glide right» en 5 de 7
    intentos (el motor solo tiene orbit, vertigo, crane, dutch, whip, crash, push, spin, track, face). Se traduce al que existe
    o se quita (cámara quieta: el motor la quiere quieta en la mitad de los beats); crash/push solo con `insert`.
    `extras` solo vale en escenarios 3D (toon_*)."""
    if "cam" in b:
        v = re.sub(r"[\s-]+", "_", str(b["cam"]).strip().lower())
        v = v if v in CAMS else CAM_ALIAS.get(v) or CAM_ALIAS.get(re.sub(r"_(left|right|up|down|in|out)$", "", v))
        if v in ("crash", "push") and not b.get("insert"):
            v = None
        if v:
            b["cam"] = v
        else:
            b.pop("cam")
    if "extras" in b and not str(b.get("bg", "")).startswith("toon_"):
        b.pop("extras")


def limpiar_narracion(t: str) -> str:
    """Guiones y símbolos sueltos («—», «-», «&») son tokens sin letras para el validador: pasan a coma o a «and»."""
    t = re.sub(r"\s+&\s+", " and ", t)
    t = re.sub(r"\s*[—–]\s*|\s+-\s+", ", ", t)
    return re.sub(r",\s*([,.!?])", r"\1", t).strip()


def arreglar(ep: dict, exp: dict | None = None) -> dict:
    """Campos fijos del humor que no dependen de la IA: se ponen bien siempre (menos errores tontos, menos reintentos).
    Con `exp` (plan del motor) también los que dicta el experimento y no tocan el guion."""
    exp = exp or {}
    ep.update({"format": "humor", "pillar": "comedy", "style": "infographic", "captions_style": exp.get("captions") or "karaoke",
               "loop": exp.get("ending") == "loop", "part": 1, "parts": 1, "characters": [],
               "variety_exception": "Luis 12-12-2026: máquina en automático, solo humor con Earl (3 vídeos al día)"})
    if not exp or exp.get("opening") == "climax_first":
        ep["hook"] = {"type": "ending_first"}
    else:
        ep.pop("hook", None)
    if exp:
        ep["exp"] = dict(exp)
        ep["music"] = exp.get("music") or ep.get("music")
        ep["upgrades"] = [] if exp.get("upgrade") in (None, "none") else [exp["upgrade"]]
        ep.pop("frame", None)
    elif ep.get("music") not in MUSICA:
        ep["music"] = "pursuit"
    pago = (ep.get("promise") or {}).get("payoff")
    escenas = ep.get("scenes") or []
    for i, sc in enumerate(escenas):
        sc.setdefault("visual", {})["transition"] = "cut"
        if sc.get("id") == pago:
            sc["reveal"] = True
        if exp.get("pace") == "fast" or (exp.get("pace") == "build" and i >= len(escenas) // 2):
            sc["pace"] = "fast"
        elif exp.get("pace") == "build":
            sc.pop("pace", None)
        if exp.get("fact") == "none":
            sc.pop("claim_ids", None)
            sc["framing"] = True
    for sc in escenas:
        if isinstance(sc.get("narration"), str):
            sc["narration"] = limpiar_narracion(sc["narration"])
        for b in ((sc.get("visual") or {}).get("beats") or []):
            limpiar_atmos(b)
            limpiar_drop(b)
            limpiar_rotulos(b)
            limpiar_cam(b)
    ep.pop("viral_ref", None)   # la sala no recrea virales: la IA copia el viral_ref del ejemplo (21-12-2026: 2 de 3 borradores)
    if not isinstance(ep.get("experiment"), str) or not 8 <= len(ep["experiment"]) <= 140:
        partes = [f"{k} {v}" for k, v in exp.items() if k in ("opening", "format", "ending", "changed") and v]
        ep["experiment"] = ("Plan del motor: " + ", ".join(partes))[:140] if partes else "Humor: espiral de giros absurdos"
    if exp.get("fact") == "none":
        ep["sources"], ep["claims"] = [], []
    if exp.get("pace") == "beat_pause" and escenas:
        escenas[-1]["reveal"] = True
    if exp.get("opening") == "silent_title" and escenas:
        escenas[0]["pause_before"] = max(0.5, escenas[0].get("pause_before") or 0)
    return ep


STAGE_ERR = re.compile(r'escena (s\d+): la narración dice «([^»]+)» y no se ve: pon "stage": "(\w+)"')


def poner_stages(ep: dict, errs: list[str]) -> int:
    """El validador del motor dice qué `stage` falta y en qué escena (acción narrada que no se ve, 19-12-2026). Es mecánico:
    se pone en el beat cuyo titular tiene la palabra (o en el último sin `stage`), sin gastar otro intento de IA.
    20-12-2026: 6 de los 15 errores de la sala de guionistas eran esto."""
    hechos = 0
    escenas = {sc.get("id"): sc for sc in ep.get("scenes") or []}
    for e in errs:
        m = STAGE_ERR.search(e)
        if not m or m.group(1) not in escenas:
            continue
        beats = (escenas[m.group(1)].get("visual") or {}).get("beats") or []
        libres = [b for b in beats if isinstance(b, dict) and "stage" not in b]
        if not libres:
            continue
        palabra = m.group(2).upper()

        def anda(b: dict) -> bool:
            g = b.get("graphic") if isinstance(b.get("graphic"), dict) else {}
            return g.get("pose") in ("walk", "run") or "path" in g
        quietos = [b for b in libres if not anda(b)] or libres
        b = next((b for b in quietos if palabra in f"{b.get('head', '')} {b.get('hi', '')}".upper()), quietos[-1])
        b["stage"] = m.group(3)
        for k in ("insert", "pov"):
            b.pop(k, None)
        g = b.get("graphic")
        if isinstance(g, dict):   # con stage el protagonista está quieto en la acción (validador del motor)
            g.pop("pov", None)
            g.pop("path", None)
            if g.get("pose") in ("walk", "run"):
                g["pose"] = "stand"
        hechos += 1
    return hechos


def validar(ep: dict, sets_nuevos: list[str]) -> list[str]:
    """Validador real del motor. Los escenarios nuevos aún no existen en el motor: ese aviso se acepta (los construye Claude)."""
    sys.path.insert(0, str(MOTOR))
    from cutaway.engine import validate as V   # noqa: E402
    nuevos = set(sets_nuevos)
    return [e for e in V.validate(ep)
            if not (" no existe" in e and any(f"'{s}'" in e for s in nuevos))] + comprobar_fuentes(ep) + chistes_gastados(ep)


def escribir(idea: dict, normas: dict, usados: list[str], ejemplo: dict, intentos: int = 2, correcciones: str = "") -> dict:
    ultimo = None
    plan = plan_motor(idea)
    plan_txt = "\n".join(f"- {d}: {o} — {plan['how'][d]}" for d, o in plan["exp"].items())
    for intento in range(1, intentos + 1):
        if ultimo and not queda_tiempo():
            print("  guionista · sin tiempo para otro intento", flush=True)
            break
        texto = PROMPT_GUION.format(idea=json.dumps(idea, ensure_ascii=False), estilo=normas["estilo"][:3500], usados=", ".join(usados) or "(ninguno)",
                                    poses=POSES, moods=MOODS, cams=CAMS, tono=ejemplos_tono(), ejemplo=json.dumps(ejemplo, ensure_ascii=False)[:9000],
                                    plan=plan_txt, pal_min=plan["palabras"][0], pal_max=plan["palabras"][1],
                                    correcciones=correcciones, fecha=hoy(), gastados="; ".join(GASTADOS))
        print(f"  guionista · intento {intento} · {idea.get('title')}", flush=True)
        try:
            salida, modelo, _ = ia.preguntar(texto, buscar=True, solo=ESCRITORES, timeout=150)
        except RuntimeError as e:
            ultimo = {"episode": None, "sets_nuevos": [], "errores": [f"IA: {str(e)[:300]}"], "modelo": "-", "intentos": intento}
            continue
        try:
            datos = _json(salida)
            ep, sets = arreglar(datos["episode"], plan["exp"]), datos.get("sets_nuevos", [])
            reparar_fuentes(ep)
            errs = validar(ep, [s.get("id", "") for s in sets])
            if ep and poner_stages(ep, errs):
                errs = validar(ep, [s.get("id", "") for s in sets])
        except (ValueError, KeyError, TypeError) as e:
            ep, sets, errs = None, [], [f"formato: {e}"]
            print("  guionista · JSON roto, final de la salida:\n" + salida[-1500:], flush=True)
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
        salida, modelo, _ = ia.preguntar(PROMPT_REVISOR.format(gustos=normas["gustos"][:3000], tono=ejemplos_tono(3), narracion=narr,
                                        final=(ep.get("exp") or {}).get("ending", "libre")), solo=REVISORES, timeout=120)
        r = _json(salida)
        r["modelo"] = modelo
        return r
    except Exception as e:   # noqa: BLE001
        return {"nota": None, "problemas": [f"revisor sin respuesta: {str(e)[:120]}"], "arreglos": []}


def mejorar_humor(b: dict, rev: dict, idea: dict, normas: dict, usados: list[str], ejemplo: dict, minima: float) -> tuple[dict, dict]:
    """Un borrador válido pero flojo se reescribe UNA vez con los arreglos del revisor; se queda el mejor de los dos.
    Claude 16-12-2026: los 3 borradores del 15-12 pasaron el validador con notas 5, 4 y 3 y nadie aplicaba los arreglos."""
    nota = rev.get("nota")
    if b["errores"] or not isinstance(nota, (int, float)) or nota >= minima:
        return b, rev
    if not queda_tiempo():
        print("  guionista · sin tiempo para reescribir el borrador flojo", flush=True)
        return b, rev
    narr = "\n".join(f"{s.get('id')}: {s.get('narration', '')}" for s in b["episode"].get("scenes", []))
    aviso = ("\nTU BORRADOR ANTERIOR ERA VÁLIDO PERO POCO GRACIOSO (nota " + f"{nota}/10). Narración anterior:\n{narr}\n"
             "Reescríbelo entero aplicando esto, con una escalada absurda y física:\n"
             + "\n".join(f"- {x}" for x in [*rev.get("problemas", []), *rev.get("arreglos", [])][:10]) + "\n")
    b2 = escribir(idea, normas, usados, ejemplo, correcciones=aviso)
    if b2["errores"] or not b2["episode"]:
        return b, rev
    rev2 = revisar(b2["episode"], normas)
    mejor = isinstance(rev2.get("nota"), (int, float)) and rev2["nota"] > nota
    return (b2, rev2) if mejor else (b, rev)


def _guardar(destino: Path, b: dict, rev: dict, idea: dict, por_que: str, minima: float) -> str:
    nota_ok = isinstance(rev.get("nota"), (int, float)) and rev["nota"] >= minima
    solo_fuentes = bool(b["errores"]) and all(e.startswith("claim ") or "claim" in e and "fuente" in e for e in b["errores"])
    estado = ("listo para Claude" if nota_ok else "revisar humor") if not b["errores"] else ("falta fuente" if solo_fuentes else "con errores")
    b.update({"idea": idea, "por_que": por_que, "revisor": rev, "estado": estado})
    (destino / f"{_slug(idea.get('title', 'earl'))}.json").write_text(json.dumps(b, ensure_ascii=False, indent=2), encoding="utf-8")
    return estado


def run() -> str:
    global _inicio
    _inicio = time.monotonic()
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
    filas, listos, hechos, aplazadas = [], 0, 0, []
    for e in elegidas:
        idea = ideas[int(e["n"]) - 1]
        if hechos and not queda_tiempo():
            aplazadas.append(idea.get("title"))
            continue
        b = escribir(idea, normas, usados, previos[0])
        hechos += 1
        print(f"  revisor · {idea.get('title')} · {len(b['errores'])} errores", flush=True)
        rev = revisar(b["episode"], normas) if b["episode"] else {"nota": None, "problemas": ["sin episodio"], "arreglos": []}
        _guardar(destino, b, rev, idea, e.get("por_que", ""), cfg["nota_minima"])   # antes de reescribir: si algo corta el bot, no se pierde
        b, rev = mejorar_humor(b, rev, idea, normas, usados, previos[0], cfg["nota_minima"])
        estado = _guardar(destino, b, rev, idea, e.get("por_que", ""), cfg["nota_minima"])
        listos += estado == "listo para Claude"
        usados += [s.get("id", "") for s in b["sets_nuevos"]]     # los siguientes borradores tampoco repiten
        filas.append(f"- **{idea.get('title')}** → {estado} · nota {rev.get('nota')} · {len(b['errores'])} errores · "
                     f"{len(b['sets_nuevos'])} escenarios nuevos · {b['modelo']} ({b['intentos']} intentos)")
    escribir_informe("guionista-humor", {
        "Hecho": [f"- Juez ({modelo_juez}) eligió {len(elegidas)} de {len(ideas)} premisas; guionista y revisor con IAs gratuitas distintas."],
        "Encontrado": filas or ["- Ninguna premisa elegida."],
        "Propongo": [f"- Claude revisa los borradores de `guiones/propuestos/mayday-atlas-humor/borradores/{hoy()}/`, construye los escenarios nuevos y produce."],
        "Problemas": [f"- Sin tiempo para: {t}" for t in aplazadas] or ["Nada."]})
    return f"{listos}/{len(elegidas)} borradores listos" + (f" ({len(aplazadas)} sin tiempo)" if aplazadas else "")


if __name__ == "__main__":
    ejecutar("guionista-humor", run)
