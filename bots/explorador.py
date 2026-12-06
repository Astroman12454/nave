"""Explorador: busca los Shorts más virales de los últimos días en el nicho de cada canal.

Usa solo la API oficial de YouTube (YOUTUBE_API_KEY). Cuota: ~100 unidades por búsqueda,
así que con la configuración actual gasta ~1.000 de las 10.000 diarias gratuitas.
"""
import datetime as dt
import json
import re
import urllib.parse

from comun import RAIZ, clave, config, ejecutar, escribir_informe, hoy, http_json

API = "https://www.googleapis.com/youtube/v3"


def _duracion_s(iso: str) -> int:
    m = re.fullmatch(r"P(?:\d+D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    if not m:
        return 0
    h, mi, s = (int(x or 0) for x in m.groups())
    return h * 3600 + mi * 60 + s


def buscar(q: str, region: str, idioma: str, desde: str, n: int, key: str) -> list[str]:
    params = {
        "part": "id", "type": "video", "q": q, "videoDuration": "short",
        "order": "viewCount", "publishedAfter": desde, "regionCode": region,
        "relevanceLanguage": idioma, "maxResults": n, "key": key,
    }
    datos = http_json(f"{API}/search?{urllib.parse.urlencode(params)}")
    return [i["id"]["videoId"] for i in datos.get("items", []) if i.get("id", {}).get("videoId")]


def detalles(ids: list[str], key: str) -> list[dict]:
    salida = []
    for i in range(0, len(ids), 50):
        params = {"part": "snippet,statistics,contentDetails", "id": ",".join(ids[i:i + 50]), "key": key}
        salida += http_json(f"{API}/videos?{urllib.parse.urlencode(params)}").get("items", [])
    return salida


def _idioma_ok(sn: dict, idioma: str) -> bool:
    """Descarta vídeos en otro idioma (p. ej. hindi o tamil) aunque la búsqueda sea en inglés."""
    declarado = (sn.get("defaultAudioLanguage") or sn.get("defaultLanguage") or "").lower()
    if declarado and not declarado.startswith(idioma):
        return False
    letras = [ch for ch in sn.get("title", "") if ch.isalpha()]
    no_latinas = [ch for ch in letras if ord(ch) > 0x24F]
    return not letras or len(no_latinas) / len(letras) < 0.2


def _tema_ok(sn: dict, debe: list[str], excluir: list[str]) -> bool:
    """Control tema-del-canal (reglas.yaml): el título, la descripción o las etiquetas deben ser del nicho.
    Evita «virales» de manualidades o clips de películas que solo comparten una palabra con la búsqueda."""
    texto = " ".join([sn.get("title", ""), sn.get("description", ""), " ".join(sn.get("tags", []))]).lower()
    if any(x in texto for x in excluir):
        return False
    titulo = sn.get("title", "").lower()
    return not debe or any(x in titulo for x in debe)


def motivo_descarte(v: dict, idioma: str, dur_min: int,
                    debe: list[str] | None = None, excluir: list[str] | None = None) -> str | None:
    """Por qué se descarta un vídeo (None = pasa). Sirve para el diagnóstico del informe."""
    sn = v.get("snippet", {})
    dur = _duracion_s(v.get("contentDetails", {}).get("duration"))
    if dur < dur_min or dur > 180:  # solo Shorts con historia, no memes de 6 s
        return "duración"
    if not _idioma_ok(sn, idioma):
        return "idioma"
    if not _tema_ok(sn, debe or [], excluir or []):
        return "tema"
    return None


def puntuar(v: dict, ahora: dt.datetime, idioma: str, dur_min: int,
            debe: list[str] | None = None, excluir: list[str] | None = None) -> dict | None:
    est, sn = v.get("statistics", {}), v.get("snippet", {})
    dur = _duracion_s(v.get("contentDetails", {}).get("duration"))
    if motivo_descarte(v, idioma, dur_min, debe, excluir):
        return None
    vistas = int(est.get("viewCount", 0))
    likes = int(est.get("likeCount", 0))
    publicado = dt.datetime.fromisoformat(sn["publishedAt"].replace("Z", "+00:00"))
    horas = max((ahora - publicado).total_seconds() / 3600, 1)
    return {
        "id": v["id"],
        "url": f"https://www.youtube.com/shorts/{v['id']}",
        "titulo": sn.get("title", ""),
        "canal": sn.get("channelTitle", ""),
        "publicado": sn["publishedAt"],
        "duracion_s": dur,
        "vistas": vistas,
        "likes": likes,
        "comentarios": int(est.get("commentCount", 0)),
        "vistas_por_hora": round(vistas / horas),
        "likes_por_mil": round(likes / vistas * 1000, 1) if vistas else 0,
    }


def _explorar_canal(c: dict, ex: dict, desde: str, ahora: dt.datetime, key: str) -> tuple[list[dict], dict]:
    ids = []
    for q in c["busquedas"]:
        ids += buscar(q, c["region"], c["idioma"], desde, ex["resultados_por_busqueda"], key)
    ids = list(dict.fromkeys(ids))
    diag = {"candidatos": len(ids), "duración": 0, "idioma": 0, "tema": 0, "vistas": 0}
    videos = []
    for v in detalles(ids, key):
        motivo = motivo_descarte(v, c["idioma"], ex["duracion_minima_s"], c.get("debe_contener"), c.get("excluir"))
        if motivo:
            diag[motivo] += 1
            continue
        p = puntuar(v, ahora, c["idioma"], ex["duracion_minima_s"], c.get("debe_contener"), c.get("excluir"))
        if p["vistas"] < ex["minimo_vistas"]:
            diag["vistas"] += 1
            continue
        videos.append(p)
    return videos, diag


def run() -> str:
    cfg = config()
    ex = cfg["explorador"]
    key = clave("YOUTUBE_API_KEY")
    ahora = dt.datetime.now(dt.timezone.utc)
    desde = (ahora - dt.timedelta(hours=ex["horas_atras"])).strftime("%Y-%m-%dT%H:%M:%SZ")

    resultado, encontrado, total = {}, [], 0
    for canal, c in cfg["canales"].items():
        videos, diag = _explorar_canal(c, ex, desde, ahora, key)
        ventana = ex["horas_atras"]
        amplia = ex.get("ventana_ampliada_horas")
        if not videos and amplia and amplia > ventana:
            # Control explorador-sin-virales (reglas.yaml): un canal a cero deja al Analista sin nada que estudiar.
            desde_amplio = (ahora - dt.timedelta(hours=amplia)).strftime("%Y-%m-%dT%H:%M:%SZ")
            videos, diag = _explorar_canal(c, ex, desde_amplio, ahora, key)
            ventana = amplia
        videos.sort(key=lambda p: p["vistas_por_hora"], reverse=True)
        top = videos[: ex["top_por_canal"]]
        resultado[canal] = top
        total += len(top)

        encontrado.append(f"### {canal} — {len(top)} virales" + (f" (ventana ampliada a {ventana} h)" if ventana != ex["horas_atras"] else ""))
        encontrado.append(f"_Candidatos: {diag['candidatos']} · descartados por duración {diag['duración']}, "
                          f"idioma {diag['idioma']}, tema {diag['tema']}, menos de {ex['minimo_vistas']:,} vistas {diag['vistas']}_")
        if top:
            encontrado += ["", "| # | Vídeo | Canal | Vistas | Vistas/h | Likes/1000 | Duración |",
                           "| --- | --- | --- | --- | --- | --- | --- |"]
            for n, p in enumerate(top, 1):
                titulo = p["titulo"].replace("|", "/")[:70]
                encontrado.append(
                    f"| {n} | [{titulo}]({p['url']}) | {p['canal'][:25]} | {p['vistas']:,} | "
                    f"{p['vistas_por_hora']:,} | {p['likes_por_mil']} | {p['duracion_s']} s |")
        encontrado.append("")

    datos = RAIZ / "datos" / "virales"
    datos.mkdir(parents=True, exist_ok=True)
    (datos / f"{hoy()}.json").write_text(json.dumps(resultado, indent=2, ensure_ascii=False), encoding="utf-8")

    escribir_informe("explorador", {
        "Hecho": [f"- Búsquedas en {len(cfg['canales'])} canales, Shorts de las últimas {ex['horas_atras']} h "
                  f"con al menos {ex['minimo_vistas']:,} vistas y {ex['duracion_minima_s']} s, en {', '.join(sorted({c['idioma'] for c in cfg['canales'].values()}))}, ordenados por vistas por hora."],
        "Encontrado": encontrado,
        "Propongo": ["- El Analista estudia los primeros de cada lista."],
    })
    return f"{total} virales guardados"


if __name__ == "__main__":
    ejecutar("explorador", run)
