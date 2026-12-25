"""Ideas de humor: propone cada día premisas para los vídeos de Earl en Mayday Atlas (Luis, 12-12-2026: solo humor con Earl).

Mezcla tres fuentes: los Shorts virales que guardó el Explorador, el calendario de EE. UU. (fiestas y eventos de los
próximos días) y las normas del humor del motor. Deja las propuestas en guiones/propuestos/mayday-atlas-humor/<fecha>.json;
la producción (Claude) elige de ahí. Nunca renderiza ni publica.
"""
from __future__ import annotations

import datetime as dt
import json
import re

import ia
from comun import MADRID, RAIZ, config, ejecutar, escribir_informe, hoy, json_ia

# Fechas fijas de EE. UU. que dan para humor (las móviles se calculan abajo). Mes, día, nombre.
FIJAS = [(1, 1, "New Year's Day"), (2, 2, "Groundhog Day"), (2, 14, "Valentine's Day"), (3, 17, "St. Patrick's Day"),
         (4, 1, "April Fools' Day"), (4, 15, "Tax Day"), (7, 4, "Fourth of July"), (10, 31, "Halloween"),
         (12, 24, "Christmas Eve"), (12, 25, "Christmas"), (12, 31, "New Year's Eve")]


def _nth(year: int, month: int, weekday: int, n: int) -> dt.date:
    d = dt.date(year, month, 1)
    d += dt.timedelta(days=(weekday - d.weekday()) % 7)
    return d + dt.timedelta(weeks=n - 1)


def proximos_eventos(dias: int = 10) -> list[str]:
    hoy_d = dt.datetime.now(MADRID).date()
    out = []
    for y in (hoy_d.year, hoy_d.year + 1):
        ev = [(dt.date(y, m, d), n) for m, d, n in FIJAS]
        ev += [(_nth(y, 2, 6, 2), "Super Bowl Sunday"), (_nth(y, 5, 0, 5) if _nth(y, 5, 0, 5).month == 5 else _nth(y, 5, 0, 4), "Memorial Day"),
               (_nth(y, 9, 0, 1), "Labor Day"), (_nth(y, 11, 3, 4), "Thanksgiving"), (_nth(y, 11, 3, 4) + dt.timedelta(days=1), "Black Friday")]
        out += [f"{d.isoformat()} {n}" for d, n in ev if 0 <= (d - hoy_d).days <= dias]
    return sorted(set(out))


def ultimos_virales(n: int = 12) -> list[str]:
    archivos = sorted((RAIZ / "datos" / "virales").glob("*.json"))[-3:]
    vistos, out = set(), []
    for a in reversed(archivos):
        for canal, vids in json.loads(a.read_text(encoding="utf-8")).items():
            for v in vids:
                if v["id"] not in vistos:
                    vistos.add(v["id"]); out.append(f"- «{v['titulo']}» ({v['vistas']:,} vistas, {v.get('vistas_por_hora', 0):,}/h)")
    return out[:n]


def motor_humor(n: int = 40) -> tuple[list[str], str]:
    """Títulos de los vídeos de humor YA HECHOS en el motor y la sección «Qué ideas elige Luis» (si el motor está descargado).
    Error repetido 12-12: las ideas solo se comparaban con otras ideas y salió otra vez el self-checkout que ya estaba hecho."""
    motor = RAIZ / "motor"
    titulos = []
    for f in sorted((motor / "episodes").glob("20*.json"), reverse=True):
        try:
            ep = json.loads(f.read_text(encoding="utf-8"))
        except ValueError:
            continue
        if ep.get("format") == "humor" and ep.get("title"):
            titulos.append(ep["title"])
        if len(titulos) >= n:
            break
    gustos = ""
    fmt = motor / "cutaway" / "EPISODE_FORMAT.md"
    if fmt.exists():
        t = fmt.read_text(encoding="utf-8")
        i = t.find("### Qué ideas elige Luis")
        if i >= 0:
            j = t.find("\n### ", i + 5)
            gustos = t[i: j if j > 0 else None][:3000]
    return titulos, gustos


def foco_motor() -> str:
    """Tema y formato que Luis tiene fijados AHORA en el motor (channel.json → humor.focus_exp, explicados en experiments.json).
    Claude 15-12-2026: el 14-12 Luis fijó la sátira de EE. UU. y este bot seguía proponiendo otros temas, que nadie usa."""
    try:
        humor = json.loads((RAIZ / "motor" / "channel.json").read_text(encoding="utf-8")).get("humor", {})
        banco = json.loads((RAIZ / "motor" / "cutaway" / "experiments.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return ""
    banco = next((banco[k] for k in ("dims",) if isinstance(banco.get(k), dict)), banco)
    tema = (humor.get("focus_exp") or {}).get("topic")
    if not tema:
        return ""
    how = ((banco.get("topic") or {}).get("options", {}).get(tema) or {}).get("how", "")
    return f"{tema}: {how}"


PROMPT = """Eres el guionista de humor del canal de YouTube Shorts «Mayday Atlas» (en inglés, público de EE. UU.).
Protagonista fijo: EARL, caricatura de paleto estadounidense, narrador malhablado (sin insultos fuertes ni nada ofensivo
contra grupos), exagerado, que habla de tú al espectador con un remate en cada frase. Formato principal: «What if…»
(¿qué pasaría si…?) llevando una situación absurda al extremo, pero desde el 14-12-2026 Luis quiere PROBAR DE TODO para encontrar
lo que se hace viral: formatos distintos (tutorial falso, top 3, anuncio falso, diario de Earl por días, reglas absurdas de un sitio,
POV, historia en orden…), entradas distintas (el clímax primero, en mitad de la acción, una pregunta absurda, una afirmación imposible,
«POV: …»), finales distintos (giro, bucle que enlaza con el principio, corte seco, callback, pregunta), duración de 40 a 60 s (norma de Luis del 25-12-2026: premisa que le pasa a todo el mundo y el absurdo como consecuencia), con o sin
dato real. Voz rápida y cortes secos.

NORMAS FIJAS DE LUIS:
- IDEAS LOCAS que Luis quiere (14-12-2026, «para que la gente se quede»): al menos la mitad de las premisas de estos tipos:
  vida alternativa en otra época con ascenso o caída épica por saltos de tiempo (p. ej. «What if Earl was born a medieval peasant
  in 1442… and became king?»); ciencia ficción cotidiana (su pareja es de otro planeta, viaje en el tiempo, abducción); guerra con
  un vecino que le molesta, cada vez más grande; pareja o cita absurda. Nunca chistes con la esclavitud ni con víctimas reales.
- Las {n} premisas tienen que ser VARIADAS entre sí: cada una con un formato y una mecánica de chiste distintos (pon el formato en "format").
- Cada vídeo con escenarios PROPIOS de su historia (no repetir casa, Casa Blanca, salón… de vídeos anteriores).
- Gag que irrumpe cada pocos segundos cuando encaje. Temas de actualidad de EE. UU. bienvenidos.
- Nada de pregunta final de dos opciones.
- Como mucho DOS premisas atadas a la misma fecha o fiesta (Navidad, Nochevieja, Super Bowl…); el resto sirve cualquier día.
- Como mucho UNA premisa de «una máquina o aparato se vuelve contra Earl» (altavoz, sensor, termostato, autocorrector…):
  el 13-12 fueron 4 de 6 y es la mecánica del vídeo ya hecho del self-checkout.
- No metas la misma muletilla («buddy», «y'all»…) en todos los beats: como mucho en uno de cada tres.

TEMA FIJADO POR LUIS AHORA (si hay uno, TODAS las premisas van de este tema, variando formato y mecánica; manda sobre «ideas locas»):
{foco}

PRÓXIMAS FECHAS EN EE. UU.:
{eventos}

SHORTS VIRALES RECIENTES (para inspirarte en lo que engancha, no para copiarlos):
{virales}

QUÉ IDEAS ELIGE LUIS (manda sobre todo lo demás):
{gustos}

VÍDEOS DE EARL YA HECHOS O YA PROPUESTOS (no repetir premisa NI la mecánica del chiste, p. ej. «una máquina te detiene»):
{hechos}

Propón {n} premisas NUEVAS. Devuelve SOLO un JSON:
```json
{{"ideas": [{{"title": "What if… (≤70 caracteres)", "premise": "una frase", "format": "formato (what_if_escalation, fake_tutorial, top_list, fake_ad, diary, rules, story…)", "cold_open": "cómo empieza (primer fotograma y primera frase)",
  "beats": ["5–7 beats con el remate de cada uno"], "sets": ["2–5 escenarios 3D concretos que habría que construir"],
  "topical": "fecha o tema de actualidad, o vacío", "why_viral": "por qué engancharía"}}]}}
```"""


MULETILLAS = ("buddy", "y'all", "pal", "partner")


FIESTAS = {"Navidad": r"christmas|xmas|santa\b|12-2[45]", "Nochevieja": r"new year|12-31|01-01", "Super Bowl": r"super bowl",
           "Acción de Gracias": r"thanksgiving|black friday", "Halloween": r"halloween"}


# Temporada de cada fiesta (mes, día) inclusive. Control del 18-12-2026 (Claude): el bot propuso Acción de Gracias el 18-12.
TEMPORADA = {"Navidad": ((11, 15), (12, 27)), "Nochevieja": ((12, 15), (1, 3)), "Super Bowl": ((1, 15), (2, 15)),
             "Acción de Gracias": ((11, 1), (11, 30)), "Halloween": ((10, 1), (11, 2))}


def _en_temporada(nombre: str, dia: dt.date) -> bool:
    (m1, d1), (m2, d2) = TEMPORADA[nombre]
    a, b, x = (m1, d1), (m2, d2), (dia.month, dia.day)
    return a <= x <= b if a <= b else (x >= a or x <= b)


def fiesta_pasada(ideas: list[dict], dia: dt.date | None = None) -> list[str]:
    """Ideas de una fiesta fuera de su temporada (ya pasó o queda lejos): caducan antes de producirse."""
    dia = dia or dt.datetime.now(MADRID).date()
    out = []
    for i in ideas:
        t = f"{i.get('title', '')} {i.get('topical', '')} {i.get('premise', '')}".lower()
        for nombre, patron in FIESTAS.items():
            if re.search(patron, t) and not _en_temporada(nombre, dia):
                out.append(f"«{i.get('title', '')}» es de {nombre}, fuera de temporada: cámbiala de fecha o de tema.")
    return out


def misma_fiesta(ideas: list[dict]) -> list[str]:
    """Control del 16-12-2026 (Claude): el 15-12, 5 de las 6 ideas eran «Christmas Eve» y casi todas una cola; caducan el mismo día."""
    textos = [f"{i.get('title', '')} {i.get('topical', '')} {i.get('premise', '')}".lower() for i in ideas]
    out = []
    for nombre, patron in FIESTAS.items():
        n = sum(re.search(patron, t) is not None for t in textos)
        if n > 2:
            out.append(f"{n} de {len(ideas)} ideas son de {nombre}: como mucho 2.")
    return out


def variedad(ideas: list[dict]) -> list[str]:
    """Control del 14-12-2026 (Claude): el 13-12 las 6 ideas salieron con el mismo formato y «buddy» en cada beat.
    Devuelve los fallos: formato que falta, formatos repetidos (más de 2 iguales o menos de la mitad distintos) o muletilla
    en más de un tercio de los beats."""
    fallos = []
    if not ideas:
        return ["no hay ideas."]
    formatos = [str(i.get("format") or "").strip().lower() for i in ideas]
    if any(not f for f in formatos):
        fallos.append("cada idea debe llevar su «format».")
    cuenta = {f: formatos.count(f) for f in set(formatos) if f}
    if cuenta and (max(cuenta.values()) > 2 or len(cuenta) < (len(ideas) + 1) // 2):
        fallos.append(f"formatos poco variados ({', '.join(f'{k}×{v}' for k, v in sorted(cuenta.items()))}): como mucho 2 iguales.")
    beats = [b.lower() for i in ideas for b in i.get("beats", [])]
    for mu in MULETILLAS:
        n = sum(re.search(rf"\b{re.escape(mu)}\b", b) is not None for b in beats)
        if beats and n > len(beats) / 3:
            fallos.append(f"la muletilla «{mu}» sale en {n} de {len(beats)} beats.")
    return fallos + misma_fiesta(ideas) + fiesta_pasada(ideas)


ORDENES = (["groq", "openrouter", "nvidia", "gemini"],   # guarda la cuota de Gemini para el guionista (busca fuentes)
           ["openrouter", "nvidia", "groq", "gemini"],   # control 18-12-2026: si el JSON llega roto, otro modelo en el reintento
           ["gemini", "nvidia", "openrouter", "groq"])


def _pedir(texto: str) -> tuple[list[dict], str]:
    """Ideas en JSON; hasta 3 intentos, cada uno empezando por otro proveedor (el 18-12 el mismo modelo devolvió JSON roto dos veces)."""
    error: Exception | None = None
    for orden in ORDENES:
        extra = "" if error is None else f"\n\nTu respuesta anterior no era JSON válido ({error}). Devuelve SOLO JSON válido, con las comillas de dentro de los textos escapadas."
        salida, modelo, _ = ia.preguntar(texto + extra, solo=orden)
        try:
            return json_ia(salida)["ideas"], modelo
        except (ValueError, KeyError) as e:
            error = e
    raise ValueError(f"JSON roto en 3 intentos: {error}")


def run() -> str:
    cfg = config().get("ideas_humor", {"ideas_por_dia": 6})
    previas = []
    for p in sorted((RAIZ / "guiones" / "propuestos" / "mayday-atlas-humor").glob("*.json"))[-5:]:
        previas += [i.get("title", "") for i in json.loads(p.read_text(encoding="utf-8")).get("ideas", [])]
    hechos, gustos = motor_humor()
    texto = PROMPT.format(eventos="\n".join(proximos_eventos()) or "(ninguna en 10 días)", virales="\n".join(ultimos_virales()) or "(sin datos)",
                          hechos="\n".join(f"- {t}" for t in hechos + previas) or "(ninguno)", gustos=gustos or "(sin el motor)",
                          foco=foco_motor() or "(ninguno: tema libre)",
                          n=cfg["ideas_por_dia"])
    ideas, modelo = _pedir(texto)
    fallos = variedad(ideas)
    if fallos:   # control 14-12-2026: un reintento con el problema dicho
        try:
            ideas2, modelo2 = _pedir(texto + "\n\nTU PROPUESTA ANTERIOR NO VALE: " + " ".join(fallos) + " Corrígelo.")
            ideas, modelo, fallos = ideas2, modelo2, variedad(ideas2)
        except (ValueError, KeyError):   # 18-12-2026: si el reintento llega roto, se quedan las ideas de la primera vuelta
            pass
    vistos = {t.strip().lower() for t in hechos + previas}
    ideas = [i for i in ideas if i.get("title") and i["title"].strip().lower() not in vistos]
    carpeta = RAIZ / "guiones" / "propuestos" / "mayday-atlas-humor"
    carpeta.mkdir(parents=True, exist_ok=True)
    destino = carpeta / f"{hoy()}.json"
    datos = {"fecha": hoy(), "modelo": modelo, "ideas": ideas}
    if destino.exists():   # 2.ª ejecución del mismo día (relanzada): añade sin borrar las ideas ni las marcas de Claude (14-12-2026)
        datos = json.loads(destino.read_text(encoding="utf-8"))
        previas_hoy = {i.get("title", "").strip().lower() for i in datos.get("ideas", [])}
        datos.setdefault("ideas", []).extend(i for i in ideas if i["title"].strip().lower() not in previas_hoy)
    destino.write_text(json.dumps(datos, ensure_ascii=False, indent=2), encoding="utf-8")
    escribir_informe("ideas-humor", {"Hecho": [f"- {len(ideas)} premisas para Earl ({modelo})."],
                                     "Encontrado": [f"- [{i.get('format', '¿?')}] {i['title']} — {i.get('premise', '')}" for i in ideas],
                                     "Problemas": [f"- Variedad: {f}" for f in fallos] or ["Nada."]})
    return f"{len(ideas)} ideas ({modelo})"


if __name__ == "__main__":
    ejecutar("ideas-humor", run)
