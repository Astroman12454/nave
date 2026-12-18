"""Cadena de IAs gratuitas: si una se queda sin cuota (429) o falla, se pasa a la siguiente (Luis, 12-12-2026).

Proveedores con plan gratuito y API de texto (solo librería estándar, sin dependencias):
  gemini      GEMINI_API_KEY      Google AI Studio. El único que puede «ver» un vídeo de YouTube por su URL.
  groq        GROQ_API_KEY        console.groq.com (modelos Llama/Qwen abiertos, muy rápido)
  nvidia      NVIDIA_API_KEY      build.nvidia.com (NIM, plan gratuito; ~40 peticiones/min)
  cerebras    CEREBRAS_API_KEY    cloud.cerebras.ai
  openrouter  OPENROUTER_API_KEY  openrouter.ai (solo modelos con precio 0, «:free»)
  mistral     MISTRAL_API_KEY     console.mistral.ai (plan «Experiment», gratis)

Un proveedor sin su secreto se salta sin error: basta con crear la clave gratis y guardarla como secreto del repo.
Los modelos de cada proveedor se descubren solos (lista /models), así que no se quedan obsoletos cuando cambian de nombre.
Nunca se usa nada de pago: en OpenRouter solo entran modelos con precio 0; los demás proveedores son planes gratuitos.
Lista de referencia de planes gratuitos: https://github.com/cheahjs/free-llm-api-resources
"""
from __future__ import annotations

import http.client
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

GEMINI = "https://generativelanguage.googleapis.com/v1beta/models"
OPENAI_COMPAT = {
    "groq": ("https://api.groq.com/openai/v1", "GROQ_API_KEY"),
    "nvidia": ("https://integrate.api.nvidia.com/v1", "NVIDIA_API_KEY"),
    "cerebras": ("https://api.cerebras.ai/v1", "CEREBRAS_API_KEY"),
    "openrouter": ("https://openrouter.ai/api/v1", "OPENROUTER_API_KEY"),
    "mistral": ("https://api.mistral.ai/v1", "MISTRAL_API_KEY"),
}
ORDEN = ["gemini", "groq", "nvidia", "cerebras", "openrouter", "mistral"]
# Preferencias por proveedor: el primer modelo disponible cuyo id contenga alguno de estos textos, en este orden.
PREFIERE = {
    "groq": ["llama-3.3-70b", "llama-4", "qwen", "gpt-oss-120b", "70b"],
    "nvidia": ["llama-3.3-70b", "nemotron-3-ultra", "deepseek-v3", "qwen3-235b", "qwen", "70b"],
    "cerebras": ["gpt-oss-120b", "qwen-3", "llama-3.3-70b", "llama"],
    "openrouter": ["deepseek", "llama-3.3-70b", "qwen", "gemma"],
    "mistral": ["mistral-large", "mistral-medium", "mistral-small"],
}
_cache_modelos: dict[str, list[str]] = {}
# Claude 16-12-2026: la sala de guionistas perdía ~5 min por intento volviendo a esperar a las mismas IAs sin cuota o colgadas.
DESCANSO_S = 600            # un modelo que falla por cuota, corte o espera agotada descansa 10 min en esta ejecución
_descansa: dict[str, float] = {}


class SinCuota(RuntimeError):
    pass


def _despiertos(prov: str, modelos: list[str]) -> list[str]:
    return [m for m in modelos if _descansa.get(f"{prov}/{m}", 0) <= time.time()]


def _fallo(prov: str, modelo: str, e: Exception, t0: float) -> None:
    """Deja el fallo en el registro (sin claves: los mensajes nunca llevan la URL) y pone a descansar al modelo."""
    print(f"    ia · {prov}/{modelo} falló en {time.time() - t0:.0f} s: {str(e)[:100]}", file=sys.stderr, flush=True)
    if isinstance(e, SinCuota) or str(e).startswith("conexión"):
        _descansa[f"{prov}/{modelo}"] = time.time() + DESCANSO_S


def disponibles() -> list[str]:
    """Proveedores con clave puesta, en orden de la cadena."""
    out = []
    for p in ORDEN:
        var = "GEMINI_API_KEY" if p == "gemini" else OPENAI_COMPAT[p][1]
        if os.environ.get(var, "").strip():
            out.append(p)
    return out


# Groq (Cloudflare) devuelve «HTTP 403: error code: 1010» al agente por defecto de urllib (18-12-2026): agente propio.
UA = "nave-bots/1.0 (+https://github.com/Astroman12454/nave)"


def _peticion(url: str, cuerpo: dict | None, cabeceras: dict, timeout: int) -> dict:
    datos = json.dumps(cuerpo).encode() if cuerpo is not None else None
    req = urllib.request.Request(url, data=datos, headers={"Content-Type": "application/json", "User-Agent": UA, **cabeceras})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        detalle = e.read().decode(errors="replace")[:300]
        if e.code in (402, 429):
            raise SinCuota(f"HTTP {e.code}: {detalle}") from None
        raise RuntimeError(f"HTTP {e.code}: {detalle}") from None   # nunca la URL: puede llevar la clave
    except (urllib.error.URLError, http.client.HTTPException, ConnectionError, TimeoutError, OSError) as e:
        raise RuntimeError(f"conexión: {type(e).__name__}: {str(e)[:120]}") from None   # caída o corte: se pasa a la siguiente IA


def _modelos(p: str) -> list[str]:
    if p in _cache_modelos:
        return _cache_modelos[p]
    base, var = OPENAI_COMPAT[p]
    r = _peticion(f"{base}/models", None, {"Authorization": f"Bearer {os.environ[var].strip()}"}, 60)
    datos = r.get("data", r if isinstance(r, list) else [])
    ids = []
    for m in datos:
        mid = m.get("id", "")
        if p == "openrouter":   # solo gratis de verdad
            pr = m.get("pricing", {})
            if not (mid.endswith(":free") or (str(pr.get("prompt")) in ("0", "0.0") and str(pr.get("completion")) in ("0", "0.0"))):
                continue
        if re.search(r"whisper|tts|embed|guard|vision-only|audio|image|rerank|safety|parse|reward|clip|vila|-vl|ocr", mid, re.I):
            continue
        if p == "nvidia" and re.search(r"(^|[-/_.])([1-9]b|1[0-4]b|e\d+b|mini|nano|tiny|bolt)([-_.]|$)", mid.lower()):
            continue   # modelos pequeños: escriben peor (12-12-2026, guion con nemotron-bolt-e4b)
        ids.append(mid)
    orden = []
    for pref in PREFIERE.get(p, []):
        orden += [i for i in ids if pref in i.lower() and i not in orden]
    orden += [i for i in ids if i not in orden]
    _cache_modelos[p] = orden[:3]
    return _cache_modelos[p]


def _gemini(texto: str, modelos: list[str], video_url: str | None, buscar: bool, timeout: int) -> tuple[str, str, dict]:
    key = os.environ["GEMINI_API_KEY"].strip()
    partes = ([{"file_data": {"file_uri": video_url, "mime_type": "video/*"}}] if video_url else []) + [{"text": texto}]
    cuerpo: dict = {"contents": [{"parts": partes}]}
    if buscar:
        cuerpo["tools"] = [{"google_search": {}}]
    errores = []
    for m in _despiertos("gemini", modelos):
        t0 = time.time()
        try:
            r = _peticion(f"{GEMINI}/{m}:generateContent?key={key}", cuerpo, {}, timeout)
            c = r["candidates"][0]
            return "".join(x.get("text", "") for x in c["content"]["parts"]).strip(), f"gemini/{m}", c
        except (SinCuota, RuntimeError, KeyError) as e:
            errores.append(f"{m}: {str(e)[:120]}")
            _fallo("gemini", m, e, t0)
    raise SinCuota(" | ".join(errores) or "modelos en descanso")


def _openai(p: str, texto: str, timeout: int) -> tuple[str, str, dict]:
    base, var = OPENAI_COMPAT[p]
    errores = []
    for m in _despiertos(p, _modelos(p)):
        t0 = time.time()
        try:
            r = _peticion(f"{base}/chat/completions", {"model": m, "messages": [{"role": "user", "content": texto}], "temperature": 0.7},
                          {"Authorization": f"Bearer {os.environ[var].strip()}"}, timeout)
            contenido = (r["choices"][0]["message"].get("content") or "").strip()
            if not contenido:   # 18-12-2026: gpt-oss gastó los tokens razonando y devolvió vacío → «la IA no devolvió JSON» en la sala
                raise RuntimeError(f"respuesta vacía (finish_reason={r['choices'][0].get('finish_reason')})")
            return contenido, f"{p}/{m}", r
        except (SinCuota, RuntimeError, KeyError) as e:
            errores.append(f"{m}: {str(e)[:120]}")
            _fallo(p, m, e, t0)
    raise SinCuota(" | ".join(errores) or "sin modelos gratuitos, o en descanso")


def preguntar(texto: str, *, gemini_modelos: list[str] | None = None, video_url: str | None = None,
              buscar: bool = False, solo: list[str] | None = None, timeout: int = 300) -> tuple[str, str, dict]:
    """Devuelve (respuesta, «proveedor/modelo», respuesta cruda). Prueba la cadena entera antes de rendirse.

    video_url: solo Gemini lo ve; los demás reciben el texto (que debe incluir título y datos del vídeo).
    buscar: búsqueda de Google (solo Gemini); si Gemini no está o no tiene cuota, los demás escriben sin ella.
    """
    gm = gemini_modelos or ["gemini-3.5-flash", "gemini-3-flash-preview", "gemini-3.5-flash-lite"]
    hay = disponibles()
    cadena = ([x for x in solo if x in hay] if solo else hay)   # con «solo», en ese orden (p. ej. revisor distinto del guionista)
    errores: list[str] = []
    for vuelta in (1, 2):
        habia_descanso = any(t > time.time() and k.split("/", 1)[0] in cadena for k, t in _descansa.items())
        errores = []
        for p in cadena:
            try:
                if p == "gemini":
                    return _gemini(texto, gm, video_url, buscar, timeout)
                return _openai(p, texto, timeout)
            except (SinCuota, RuntimeError) as e:
                errores.append(f"{p}: {str(e)[:160]}")
        if vuelta == 2 or not habia_descanso:
            break
        for k in [k for k in _descansa if k.split("/", 1)[0] in cadena]:   # no quedaba ninguna despierta: última vuelta con todas
            del _descansa[k]
    if not errores:
        raise RuntimeError("No hay ninguna IA configurada (faltan los secretos GEMINI_API_KEY, GROQ_API_KEY…)")
    raise RuntimeError("Todas las IAs gratuitas fallaron o sin cuota — " + " || ".join(errores))
