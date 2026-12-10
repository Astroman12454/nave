"""Guionista Mayday Atlas: escribe cada día borradores de guion para el canal.

- Elige casos pendientes del banco del motor (disaster-autopilot/episodes/_backlog.json),
  sin repetir lo ya producido y rotando pilares (survival, air, sea, land, coldwar).
- Gemini investiga el caso con búsqueda de Google y escribe el guion con fuentes y afirmaciones.
- El resultado es la CAPA NARRATIVA del episodio (gancho, protagonista, promesa, fuentes,
  afirmaciones, escenas con narración y plano). Claude revisa los datos y completa el plano a plano
  del motor antes de cualquier producción. Este bot nunca renderiza ni publica.
"""
import json
import re
import time
import urllib.error
import urllib.request

from comun import RAIZ, clave, config, ejecutar, escribir_informe, hoy, http_json

API = "https://generativelanguage.googleapis.com/v1beta/models"
MOTOR = "https://raw.githubusercontent.com/disaster-shorts-lab/disaster-autopilot/main/episodes"

PROMPT = """Eres el guionista del canal de YouTube Shorts «Mayday Atlas» (en inglés, público de EE. UU.).

MANUAL DEL CANAL:
---
{manual}
---
CONTROLES QUE EL GUION DEBE PASAR:
---
{controles}
---
LO QUE FUNCIONA AHORA EN SHORTS VIRALES (informe del Analista, puede estar vacío):
---
{analisis}
---
CASO A ESCRIBIR: {caso} ({anio}). Pilar: {pilar}. Ángulo propuesto: {angulo}. Fuente oficial orientativa: {fuente}.

Investiga el caso con la búsqueda. Cada URL de "sources" tiene que ser exactamente la de una página que hayas
abierto (sin espacios, sin inventar rutas): el revisor la abre y, si no carga, el guion no pasa. Usa SOLO datos que aparezcan en fuentes que hayas encontrado; si no puedes
comprobar un dato, no lo uses. Nada de audio de torre o cabina inventado.

Escribe UN guion de 40 a 60 segundos (unas 3 palabras por segundo, 120-180 palabras de narración en total):
- Escena 1: algo está pasando y hay riesgo, ya en la primera frase.
- Un protagonista con nombre real y una meta.
- La respuesta o el desenlace se guarda para las últimas escenas.
- 10 a 15 escenas; cada una con una frase corta de narración y un plano visual concreto (qué se ve, dónde, quién).
- Termina con una pregunta de opinión o dilema para los comentarios, dicha en voz alta en la última escena.
- La primera frase es el desastre ocurriendo, como mucho 10 palabras, nunca una pregunta.
- «Gancho fijo arriba»: hook.header (blanco) + hook.header_hi (rojo), cada uno ≤24 caracteres, en mayúsculas,
  con el suceso físico que se VE y las personas (p. ej. «A WAVE OF MOLASSES» + «HITS BOSTON»). Sin preguntas.
  Cualquier cifra del titular tiene que estar en una afirmación.
- Cada cifra que se dice (horas, grados, distancias, número de personas) tiene que estar escrita en una afirmación.
  No redondees al alza ni pongas horas o ángulos que no estén en la fuente. Nada de adjetivos sin fuente («icy»).
- Cada escena que nombra al protagonista (lo que hace, ordena, piensa o siente) lleva claim_ids con una afirmación
  de la fuente. Nunca atribuyas a una persona lo que hizo otra ni le pongas pensamientos que la fuente no cuenta.
- Ningún plano pide una foto real de una persona: siempre recreación.
- El desenlace dice lo que pasó de verdad según la fuente (muertos, fusión, rescate tarde): nunca lo maquilles.
  Nada de detalles populares que la fuente no recoge.

Devuelve SOLO un bloque ```json con esta forma exacta:
{{
  "case": "...", "title": "...", "pillar": "{pilar}",
  "hook": {{"type": "ending_first | contradiction | stakes", "line": "...", "header": "<=24 caracteres", "header_hi": "<=24 caracteres"}},
  "protagonist": {{"name": "...", "goal": "..."}},
  "promise": {{"line": "...", "payoff": "s<n>"}},
  "sources": [{{"id": "s_a", "title": "...", "url": "https://..."}}],
  "claims": [{{"id": "c1", "text": "...", "source_ids": ["s_a"]}}],
  "scenes": [{{"id": "s1", "narration": "...", "claim_ids": ["c1"], "pace": "fast | normal | slow", "plano": "..."}}],
  "metadata": {{"youtube_title": "...", "question": "..."}}
}}
"""


SIN_BUSQUEDA = """
(Hoy no tienes búsqueda web. Usa solo datos que conozcas con seguridad y cita como fuentes los informes
oficiales o artículos de referencia reales del caso. Claude comprobará cada dato antes de aprobarlo.
No inventes detalles: ni cifras (distancias, pesos, viento, minutos) ni lo que hizo o sintió el protagonista
si no lo sabes con seguridad. Si no conoces un testimonio documentado de un pasajero, elige como protagonista
a alguien cuyas decisiones estén en el informe oficial (capitán, piloto, oficial de guardia).)
"""


def leer_motor(nombre: str) -> dict:
    with urllib.request.urlopen(f"{MOTOR}/{nombre}", timeout=60) as r:
        return json.loads(r.read().decode())


def elegir_casos(n: int) -> list[dict]:
    backlog = leer_motor("_backlog.json")["cases"]
    producidos = leer_motor("_produced.json")
    hechos = {e.get("case", "").lower() for e in producidos.get("episodes", [])}
    rotacion = producidos.get("pillar_rotation", ["survival", "air", "sea", "land", "coldwar"])
    ultimo = (producidos.get("episodes") or [{}])[-1].get("pillar")
    inicio = (rotacion.index(ultimo) + 1) % len(rotacion) if ultimo in rotacion else 0
    orden = rotacion[inicio:] + rotacion[:inicio]

    ya_propuestos = {p.stem for p in (RAIZ / "guiones").rglob("*.json")}
    libres = [c for c in backlog
              if c.get("status") == "pending"
              and c["case"].lower() not in hechos
              and _slug(c["case"]) not in {s.split("_", 1)[-1] for s in ya_propuestos}]
    elegidos = []
    for pilar in orden * 2:
        if len(elegidos) == n:
            break
        caso = next((c for c in libres if c["pillar"] == pilar and c not in elegidos), None)
        if caso:
            elegidos.append(caso)
    return elegidos


def _slug(texto: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", texto.lower()).strip("-")[:50]


def _ultimo_analisis() -> str:
    informes = sorted((RAIZ / "informes").glob("*/analista.md"))
    return informes[-1].read_text(encoding="utf-8")[:8000] if informes else ""


def escribir(caso: dict, modelos: list[str], key: str, cfg: dict) -> tuple[dict, str]:
    texto = PROMPT.format(
        manual=(RAIZ / cfg["canales"]["mayday-atlas"]["manual"]).read_text(encoding="utf-8"),
        controles=(RAIZ / "controles" / "reglas.yaml").read_text(encoding="utf-8"),
        analisis=_ultimo_analisis(),
        caso=caso["case"], anio=caso.get("year", "?"), pilar=caso["pillar"],
        angulo=caso.get("angle", ""), fuente=caso.get("official_source", ""),
    )
    con_busqueda = {"contents": [{"parts": [{"text": texto}]}], "tools": [{"google_search": {}}]}
    sin_busqueda = {"contents": [{"parts": [{"text": texto + SIN_BUSQUEDA}]}]}
    errores = []
    # Primero con búsqueda de Google; si el plan gratuito la agota (429), sin búsqueda: Claude verifica los datos.
    for modelo, cuerpo in [(m, c) for c in (con_busqueda, sin_busqueda) for m in modelos]:
        try:
            r = http_json(f"{API}/{modelo}:generateContent?key={key}", cuerpo, timeout=300)
            salida = "".join(p.get("text", "") for p in r["candidates"][0]["content"]["parts"])
            m = re.search(r"```json\s*(\{.*\})\s*```", salida, re.S) or re.search(r"(\{.*\})", salida, re.S)
            guion = json.loads(m.group(1))
            web = r["candidates"][0].get("groundingMetadata", {}).get("groundingChunks", [])
            guion["_busquedas"] = [c["web"].get("title", "") for c in web if "web" in c][:15]
            guion["_con_busqueda"] = "tools" in cuerpo
            if not guion["_con_busqueda"]:
                # Por qué falló la búsqueda (sin la URL: http_json nunca la muestra porque lleva la clave).
                guion["_errores_busqueda"] = errores[: len(modelos)]
            return guion, modelo
        except Exception as exc:  # siguiente modelo
            errores.append(f"{modelo}: {str(exc)[:150]}")
    raise RuntimeError("Ningún modelo devolvió un guion válido — " + " | ".join(errores))


def comprobar_fuentes(g: dict) -> None:
    """Abre cada URL de fuente y anota el código HTTP en _http (control fuente-abre)."""
    for s in g.get("sources", []):
        url = s.get("url", "")
        if not re.fullmatch(r"https?://\S+", url):
            continue
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (nave guionista)"})
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                s["_http"] = r.status
        except urllib.error.HTTPError as exc:
            s["_http"] = exc.code
        except Exception:
            s["_http"] = 0


_UNIDADES = {w: i for i, w in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen "
    "sixteen seventeen eighteen nineteen".split())}
_DECENAS = {w: 10 * i for i, w in enumerate(
    "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()) if w != "_"}
_ESCALAS = {"hundred": 100, "thousand": 1000, "million": 1000000}


def cifras(texto: str) -> set[str]:
    """Cifras de un texto, en dígitos o en palabras inglesas («forty-one thousand» → 41000).
    Ignora one/two… sueltos (≤ 10) porque suelen ser palabras normales («one engine»)."""
    t = texto.lower().replace(",", "")
    nums = {n.rstrip(".") for n in re.findall(r"\d+(?:\.\d+)?", t)}
    for h, _m in re.findall(r"\b(\d{1,2}):(\d{2})\s*p\.?m\b", t):
        nums.discard(h); nums.add(str(int(h) % 12 + 12))
    total = actual = 0
    visto = False

    def cerrar():
        nonlocal total, actual, visto
        n = total + actual
        if visto and n > 10:
            nums.add(str(n))
        total = actual = 0
        visto = False

    for w in re.findall(r"[a-z]+", t.replace("-", " ")):
        if w in _UNIDADES:
            if visto and (actual % 10 or 10 <= actual % 100 < 20):
                cerrar()  # «one two» son dos cifras, no 3
            actual += _UNIDADES[w]; visto = True
        elif w in _DECENAS:
            if visto and actual % 100:
                cerrar()  # «fifty-fifty» son dos 50, no 100
            actual += _DECENAS[w]; visto = True
        elif w in _ESCALAS and visto:
            if w == "hundred":
                actual *= 100
            else:
                total += actual * _ESCALAS[w]; actual = 0
        elif w == "and" and visto:
            continue
        else:
            cerrar()
    cerrar()
    return nums


def _cifra_respaldada(n: str, respaldo: set[str]) -> bool:
    """La cifra está en alguna afirmación; las ≥ 1000 se aceptan redondeadas (±6 %: «over 4,000» ↔ 4,229)."""
    if n in respaldo:
        return True
    try:
        v = float(n)
    except ValueError:
        return False
    if v < 1000:
        return False
    return any(abs(float(r) - v) <= 0.06 * float(r) for r in respaldo if r.replace(".", "", 1).isdigit())


def revisar(g: dict) -> list[str]:
    """Revisor de calidad (texto). Devuelve la lista de fallos; vacía = pasa."""
    fallos = []
    escenas = g.get("scenes", [])
    palabras = sum(len(s.get("narration", "").split()) for s in escenas)
    segundos = palabras / 3
    if not 35 <= segundos <= 65:
        fallos.append(f"duración estimada {segundos:.0f} s ({palabras} palabras); objetivo 40-60 s")
    if escenas and len(escenas[0].get("narration", "").split()) > 15:
        fallos.append("escena 1 demasiado larga para enganchar en 5 s")
    nombre = (g.get("protagonist") or {}).get("name", "").strip()
    if not nombre:
        fallos.append("sin protagonista con nombre")
    elif not any(nombre.split()[0].lower() in s.get("narration", "").lower() for s in escenas):
        fallos.append(f"el protagonista ({nombre}) no aparece en la narración")
    payoff = (g.get("promise") or {}).get("payoff", "")
    ids = [s.get("id") for s in escenas]
    if payoff not in ids:
        fallos.append("la promesa no apunta a ninguna escena")
    elif ids.index(payoff) < len(ids) * 0.66:
        fallos.append("la respuesta llega demasiado pronto (antes del último tercio)")
    fuentes = {s.get("id") for s in g.get("sources", [])}
    for s in g.get("sources", []):  # control fuente-abre (reglas.yaml)
        url = s.get("url", "")
        if not re.fullmatch(r"https?://\S+", url):
            fallos.append(f"fuente {s.get('id')}: URL mal formada ({url[:60]!r})")
        elif s.get("_http") not in (None, 200, 403, 429):  # 403/429: la web bloquea bots, lo mira Claude
            fallos.append(f"fuente {s.get('id')}: la URL no abre (HTTP {s.get('_http')})")
    if not fuentes:
        fallos.append("sin fuentes")
    for c in g.get("claims", []):
        if not set(c.get("source_ids", [])) & fuentes:
            fallos.append(f"afirmación {c.get('id')} sin fuente válida")
    afirmaciones = {c.get("id") for c in g.get("claims", [])}
    respaldo = cifras(" ".join([g.get("case", ""), g.get("title", "")] + [c.get("text", "") for c in g.get("claims", [])]))
    respaldo |= {str(x) for x in (g.get("_nave") or {}).get("cifras_comprobadas", [])}
    for s in escenas:
        if not s.get("plano"):
            fallos.append(f"{s.get('id')} sin plano visual")
        if s.get("claim_ids") and not set(s["claim_ids"]) <= afirmaciones:
            fallos.append(f"{s.get('id')} cita afirmaciones que no existen")
        # control cifra-con-fuente (reglas.yaml)
        sobran = {n for n in cifras(s.get("narration", "")) if not _cifra_respaldada(n, respaldo)}
        if sobran:
            fallos.append(f"{s.get('id')}: la cifra {', '.join(sorted(sobran))} no está en ninguna afirmación")
    # control accion-con-fuente (reglas.yaml): lo que hace el protagonista va con afirmación (salvo la pregunta final)
    partes = [p.lower() for p in nombre.split() if len(p) > 2]
    for s in escenas[:-1]:
        if partes and not s.get("claim_ids") and any(p in s.get("narration", "").lower() for p in partes):
            fallos.append(f"{s.get('id')}: nombra a {nombre} sin afirmación con fuente")
    if not (g.get("metadata") or {}).get("question"):
        fallos.append("sin pregunta final para los comentarios")
    if escenas and len(escenas[0].get("narration", "").split()) > 10:
        fallos.append("la primera frase pasa de 10 palabras (el desastre tiene que oírse en 1-2 s)")
    if escenas and escenas[0].get("narration", "").rstrip().endswith("?"):
        fallos.append("la primera frase es una pregunta")
    hook = g.get("hook") or {}
    textos = " ".join(c.get("text", "") for c in g.get("claims", []))
    for k in ("header", "header_hi"):
        t = hook.get(k) or ""
        if k == "header" and not t:
            fallos.append("sin gancho fijo arriba (hook.header)")
        if len(t) > 24:
            fallos.append(f"hook.{k} pasa de 24 caracteres")
        if t.rstrip().endswith("?"):
            fallos.append(f"hook.{k} es una pregunta")
        for num in re.findall(r"\d[\d,.]*", t):
            if num.replace(",", "") not in textos.replace(",", ""):
                fallos.append(f"hook.{k}: la cifra {num} no está en ninguna afirmación")
    if g.get("_con_busqueda") is False:  # control fuentes-comprobadas (reglas.yaml)
        fallos.append("escrito sin búsqueda web: datos y fuentes sin comprobar")
    return fallos


def run() -> str:
    cfg = config()
    gcfg = cfg["guionista"]
    key = clave("GEMINI_API_KEY")
    casos = elegir_casos(gcfg["guiones_por_dia"])
    if not casos:
        raise RuntimeError("No quedan casos pendientes en el banco del motor")

    destino = RAIZ / "guiones" / "propuestos" / "mayday-atlas"
    destino.mkdir(parents=True, exist_ok=True)
    encontrado, problemas, ok = [], [], 0
    for n, caso in enumerate(casos):
        if n:
            time.sleep(40)  # margen para el límite por minuto del plan gratuito
        try:
            guion, modelo = escribir(caso, gcfg["modelos"], key, cfg)
        except RuntimeError as exc:
            problemas.append(f"- {caso['case']}: {exc}")
            continue
        comprobar_fuentes(guion)
        fallos = revisar(guion)
        guion["_nave"] = {"fecha": hoy(), "modelo": modelo, "caso_banco": caso,
                          "revisor": {"pasa": not fallos, "fallos": fallos}, "estado": "propuesto"}
        if guion.get("_errores_busqueda"):
            problemas.append(f"- {caso['case']}: búsqueda web fallida → " + " | ".join(guion["_errores_busqueda"])[:450])
        archivo = destino / f"{hoy()}_{_slug(caso['case'])}.json"
        archivo.write_text(json.dumps(guion, indent=2, ensure_ascii=False), encoding="utf-8")
        ok += 1
        palabras = sum(len(s.get("narration", "").split()) for s in guion.get("scenes", []))
        encontrado += [
            f"### {guion.get('title', caso['case'])} ({caso['pillar']})",
            f"- Archivo: `{archivo.relative_to(RAIZ)}` · modelo {modelo} · {len(guion.get('scenes', []))} escenas · "
            f"~{palabras / 3:.0f} s · {'con' if guion.get('_con_busqueda') else 'SIN'} búsqueda web",
            f"- Gancho: {guion.get('scenes', [{}])[0].get('narration', '')}",
            f"- Protagonista: {(guion.get('protagonist') or {}).get('name', '—')}",
            f"- Revisor de calidad: {'PASA' if not fallos else 'NO PASA — ' + '; '.join(fallos)}",
            "",
        ]

    if ok == 0:
        raise RuntimeError("Ningún guion escrito: " + "; ".join(problemas)[:400])
    escribir_informe("guionista-mayday-atlas", {
        "Hecho": [f"- {ok} borradores de guion escritos "
                  f"({sum(1 for l in encontrado if 'con búsqueda web' in l)} con búsqueda web)."],
        "Encontrado": encontrado,
        "Propongo": ["- Claude comprueba los datos contra las fuentes y completa el plano a plano del motor."],
        "Problemas": problemas,
    })
    return f"{ok} guiones propuestos"


if __name__ == "__main__":
    ejecutar("guionista-mayday-atlas", run)
