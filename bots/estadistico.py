"""Estadístico: mide cada día los canales, lleva los OBJETIVOS y el ÁNIMO de la máquina (Luis, 12-12-2026).

- Cifras públicas de cada canal con la API de YouTube (YOUTUBE_API_KEY): suscriptores, visitas totales y nº de vídeos.
- Objetivos en bots/config.json → «objetivos» (por defecto 1.000 suscriptores y 100.000 visitas por canal). Al cumplir
  uno, se celebra y el siguiente se multiplica (×«siguiente_x»), para que la máquina nunca se quede sin meta.
- Ánimo: sale del progreso hacia el objetivo y del crecimiento del día. Cuanto más cerca de la meta, más contenta.
- Días virales: con lo que guarda el Explorador, qué día de la semana se publicaron los Shorts que más vistas/hora hacen.
Escribe panel/objetivos.md y datos/estadisticas.jsonl (historial). Nunca publica ni toca nada de los canales.
"""
from __future__ import annotations

import json
import statistics
import urllib.parse
from datetime import datetime, timedelta

from comun import RAIZ, ahora, clave, config, ejecutar, escribir_informe, hoy, http_json

API = "https://www.googleapis.com/youtube/v3/channels"
API_VIDEOS = "https://www.googleapis.com/youtube/v3/videos"
DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
ANIMOS = [(0.0, "😐", "con hambre: aún lejos de la meta"), (0.10, "🙂", "arrancando"), (0.25, "😊", "contenta"),
          (0.50, "😄", "muy contenta"), (0.75, "🤩", "eufórica: la meta está cerca"), (1.0, "🏆", "¡objetivo cumplido!")]
HIST = RAIZ / "datos" / "estadisticas.jsonl"


def canal_stats(handle: str | None, key: str, video: str | None = None) -> dict:
    """Cifras del canal. Con «video» (un vídeo NUESTRO ya publicado) se saca de él el id del canal: no falla si el @ cambia
    ni mide por error el canal de otro (Claude, 15-12-2026)."""
    filtro = {"forHandle": (handle or "").lstrip("@")}
    if video:
        q = urllib.parse.urlencode({"part": "snippet", "id": video, "key": key})
        v = http_json(f"{API_VIDEOS}?{q}").get("items", [])
        if v:
            filtro = {"id": v[0]["snippet"]["channelId"]}
    if not any(filtro.values()):
        raise RuntimeError("No encuentro el canal: ni «handle» ni «video_referencia» válidos")
    q = urllib.parse.urlencode({"part": "statistics,snippet", **filtro, "key": key})
    items = http_json(f"{API}?{q}").get("items", [])
    if not items:
        raise RuntimeError(f"No encuentro el canal {handle or video}")
    s = items[0]["statistics"]
    return {"subs": int(s.get("subscriberCount", 0)), "visitas": int(s.get("viewCount", 0)), "videos": int(s.get("videoCount", 0)),
            "oculto": s.get("hiddenSubscriberCount", False)}


def animo(progreso: float) -> tuple[str, str]:
    emoji, texto = ANIMOS[0][1], ANIMOS[0][2]
    for umbral, e, t in ANIMOS:
        if progreso >= umbral:
            emoji, texto = e, t
    return emoji, texto


def barra(p: float, ancho: int = 20) -> str:
    n = max(0, min(ancho, round(p * ancho)))
    return "█" * n + "░" * (ancho - n) + f" {p * 100:.1f} %"


def historial() -> list[dict]:
    return [json.loads(l) for l in HIST.read_text(encoding="utf-8").splitlines() if l.strip()] if HIST.exists() else []


def dias_virales() -> dict[str, dict]:
    """Mediana de vistas/hora de los Shorts virales guardados, por día de publicación (hora de EE. UU. este ≈ UTC-5)."""
    por: dict[str, dict[str, list[int]]] = {}
    for a in sorted((RAIZ / "datos" / "virales").glob("*.json")):
        for canal, vids in json.loads(a.read_text(encoding="utf-8")).items():
            for v in vids:
                try:
                    d = datetime.fromisoformat(v["publicado"].replace("Z", "+00:00"))
                except (KeyError, ValueError):
                    continue
                dia = DIAS[(d - timedelta(hours=5)).weekday()]
                por.setdefault(canal, {}).setdefault(dia, []).append(int(v.get("vistas_por_hora", 0)))
    return {c: {d: {"n": len(x), "mediana_vph": int(statistics.median(x))} for d, x in sorted(dd.items(), key=lambda kv: -statistics.median(kv[1]))}
            for c, dd in por.items()}


def run() -> str:
    cfg = config()
    key = clave("YOUTUBE_API_KEY")
    obj_cfg = cfg.get("objetivos", {})
    hist = historial()
    ayer = hist[-1] if hist else {}
    registro = {"fecha": hoy(), "hora": ahora(), "canales": {}}
    lineas = [f"# Objetivos de la máquina · {hoy()}", "", f"_Actualizado: {ahora()} (Madrid) por el Estadístico_", ""]
    celebrar, problemas, progresos = [], [], []
    for nombre, c in cfg["canales"].items():
        handle = c.get("handle")
        video = c.get("video_referencia")
        if not handle and not video:
            problemas.append(f"- {nombre}: falta «handle» o «video_referencia» en bots/config.json"); continue
        try:
            st = canal_stats(handle, key, video)
        except Exception as e:  # noqa: BLE001
            problemas.append(f"- {nombre}: {e}"); continue
        o = obj_cfg.get(nombre, {"suscriptores": 1000, "visitas": 100000, "siguiente_x": 10})
        # meta cumplida → se celebra y se sube la siguiente (se guarda en config para que quede fija)
        for campo, dato in (("suscriptores", "subs"), ("visitas", "visitas")):
            if st[dato] >= o[campo]:
                celebrar.append(f"🏆 {nombre}: ¡{o[campo]:,} {campo} conseguidos!")
                o[campo] = o[campo] * o.get("siguiente_x", 10)
        obj_cfg[nombre] = o
        p_subs, p_vis = st["subs"] / o["suscriptores"], st["visitas"] / o["visitas"]
        prog = (p_subs + p_vis) / 2
        progresos.append(prog)
        prev = ayer.get("canales", {}).get(nombre, {})
        d_subs, d_vis = st["subs"] - prev.get("subs", st["subs"]), st["visitas"] - prev.get("visitas", st["visitas"])
        e, t = animo(prog)
        registro["canales"][nombre] = {**st, "progreso": round(prog, 4)}
        lineas += [f"## {nombre} {e}", f"Ánimo: **{t}**", "",
                   f"- Suscriptores: **{st['subs']:,}** / {o['suscriptores']:,}  `{barra(p_subs)}`  ({d_subs:+,} desde la última medida)",
                   f"- Visitas: **{st['visitas']:,}** / {o['visitas']:,}  `{barra(p_vis)}`  ({d_vis:+,})",
                   f"- Vídeos publicados: {st['videos']}", ""]
    if obj_cfg != cfg.get("objetivos"):
        cfg["objetivos"] = obj_cfg
        (RAIZ / "bots" / "config.json").write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    general = sum(progresos) / len(progresos) if progresos else 0
    e, t = animo(general)
    lineas[3:3] = [f"**Ánimo general: {e} {t}**  `{barra(general)}`", ""] + ([*celebrar, ""] if celebrar else [])
    dv = dias_virales()
    if dv:
        lineas += ["## Días virales (Shorts que guarda el Explorador, mediana de vistas/hora por día de publicación, hora de EE. UU.)", ""]
        for canal, dias in dv.items():
            lineas.append(f"- {canal}: " + " · ".join(f"{d} {x['mediana_vph']:,}/h (n={x['n']})" for d, x in list(dias.items())[:7]))
        lineas.append("")
    if problemas:
        lineas += ["## Problemas", *problemas, ""]
    (RAIZ / "panel" / "objetivos.md").write_text("\n".join(lineas), encoding="utf-8")
    HIST.parent.mkdir(parents=True, exist_ok=True)
    with HIST.open("a", encoding="utf-8") as f:
        f.write(json.dumps(registro, ensure_ascii=False) + "\n")
    escribir_informe("estadistico", {"Hecho": [f"- Medidos {len(registro['canales'])} canales. Ánimo general {e} {t}."],
                                     "Encontrado": celebrar or ["- Sin metas cumplidas hoy."], "Problemas": problemas})
    if not registro["canales"]:
        raise RuntimeError("No se pudo medir ningún canal: " + "; ".join(problemas))
    return f"ánimo {e} ({general * 100:.1f} %)"


if __name__ == "__main__":
    ejecutar("estadistico", run)
