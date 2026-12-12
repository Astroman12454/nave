"""Analista: Gemini (o la siguiente IA gratuita de bots/ia.py) ve los Shorts más virales y explica por qué funcionan, según el manual de cada canal.

Usa GEMINI_API_KEY (plan gratuito). Gemini puede ver vídeos públicos de YouTube a partir de su URL.
"""
import json

import ia
from comun import RAIZ, config, ejecutar, escribir_informe, hoy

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


def preguntar(modelos: list[str], v: dict, texto: str) -> tuple[str, str]:
    """Gemini ve el vídeo; si no tiene cuota, otra IA gratuita analiza título, cifras y descripción (bots/ia.py)."""
    datos = (f"\n\nDATOS DEL VÍDEO (si no puedes verlo, analiza con esto y dilo): título «{v['titulo']}», canal {v.get('canal','?')}, "
             f"{v.get('duracion_s','?')} s, {v['vistas']:,} vistas, {v.get('likes',0):,} likes, {v.get('comentarios',0):,} comentarios, "
             f"publicado {v.get('publicado','?')}. URL: {v['url']}")
    respuesta, modelo, _ = ia.preguntar(texto + datos, gemini_modelos=modelos, video_url=v["url"])
    return modelo, respuesta


def run() -> str:
    cfg = config()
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
                modelo, analisis = preguntar(cfg["analista"]["modelos"], v, texto)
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
        "Hecho": [f"- {hechos} Shorts virales analizados (Gemini ve el vídeo; si no hay cuota, otra IA gratuita con sus datos)."],
        "Encontrado": encontrado,
        "Propongo": ["- Claude revisa los puntos «Qué copiar» y decide cuáles pasan a los manuales."],
        "Problemas": problemas,
    })
    return f"{hechos} vídeos analizados"


if __name__ == "__main__":
    ejecutar("analista", run)
