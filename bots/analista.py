"""Analista: Gemini ve los Shorts más virales y explica por qué funcionan, según el manual de cada canal.

Usa GEMINI_API_KEY (plan gratuito). Gemini puede ver vídeos públicos de YouTube a partir de su URL.
"""
import json

from comun import RAIZ, clave, config, ejecutar, escribir_informe, hoy, http_json

API = "https://generativelanguage.googleapis.com/v1beta/models"

PROMPT = """Eres el Analista de un equipo que produce YouTube Shorts para el canal «{canal}».
Este es el manual del canal:
---
{manual}
---
Mira este Short viral ({vistas:,} vistas, {vph:,} vistas por hora) y responde en ESPAÑOL, breve y concreto:

1. Gancho: qué pasa en los primeros 3-5 segundos y por qué engancha.
2. Estructura: cómo avanza la historia y dónde está el giro o la respuesta.
3. Ritmo y montaje: cada cuántos segundos cambia la imagen, tipo de planos, movimiento, texto en pantalla, sonido.
4. Guion: frases o recursos que repiten los vídeos virales.
5. Qué copiar para nuestro canal (3 puntos aplicables, respetando el manual).
6. Qué NO copiar (si choca con el manual).
"""


def preguntar(modelos: list[str], key: str, url_video: str, texto: str) -> tuple[str, str]:
    cuerpo = {"contents": [{"parts": [
        {"file_data": {"file_uri": url_video, "mime_type": "video/*"}},
        {"text": texto},
    ]}]}
    errores = []
    for modelo in modelos:
        try:
            r = http_json(f"{API}/{modelo}:generateContent?key={key}", cuerpo, timeout=300)
            partes = r["candidates"][0]["content"]["parts"]
            return modelo, "".join(p.get("text", "") for p in partes).strip()
        except Exception as exc:  # pasa al siguiente modelo de la cadena
            errores.append(f"{modelo}: {str(exc)[:150]}")
    raise RuntimeError("Ningún modelo respondió — " + " | ".join(errores))


def run() -> str:
    cfg = config()
    key = clave("GEMINI_API_KEY")
    archivo = RAIZ / "datos" / "virales" / f"{hoy()}.json"
    if not archivo.exists():
        raise RuntimeError("No hay datos del Explorador de hoy")
    virales = json.loads(archivo.read_text(encoding="utf-8"))

    encontrado, problemas, hechos = [], [], 0
    for canal, videos in virales.items():
        manual = (RAIZ / cfg["canales"][canal]["manual"]).read_text(encoding="utf-8")
        for v in videos[: cfg["analista"]["videos_por_canal"]]:
            texto = PROMPT.format(canal=canal, manual=manual, vistas=v["vistas"], vph=v["vistas_por_hora"])
            try:
                modelo, analisis = preguntar(cfg["analista"]["modelos"], key, v["url"], texto)
            except RuntimeError as exc:
                problemas.append(f"- {v['url']}: {exc}")
                continue
            hechos += 1
            encontrado += [f"### {canal} · [{v['titulo'][:80]}]({v['url']})",
                           f"_{v['vistas']:,} vistas · {v['vistas_por_hora']:,}/h · modelo {modelo}_", "",
                           analisis, ""]

    if hechos == 0:
        raise RuntimeError("No se pudo analizar ningún vídeo: " + "; ".join(problemas)[:400])

    escribir_informe("analista", {
        "Hecho": [f"- {hechos} Shorts virales analizados con Gemini."],
        "Encontrado": encontrado,
        "Propongo": ["- Claude revisa los puntos «Qué copiar» y decide cuáles pasan a los manuales."],
        "Problemas": problemas,
    })
    return f"{hechos} vídeos analizados"


if __name__ == "__main__":
    ejecutar("analista", run)
