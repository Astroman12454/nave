"""La cadena de IAs gratuitas pasa a la siguiente cuando una se queda sin cuota, y nunca usa modelos de pago."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "bots"))
import ia  # noqa: E402


def test_salta_a_la_siguiente_ia_si_gemini_no_tiene_cuota(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "x"); monkeypatch.setenv("GROQ_API_KEY", "y")
    for v in ("NVIDIA_API_KEY", "CEREBRAS_API_KEY", "OPENROUTER_API_KEY", "MISTRAL_API_KEY"):
        monkeypatch.delenv(v, raising=False)
    ia._cache_modelos.clear()

    def falsa(url, cuerpo, cab, timeout):
        if "generativelanguage" in url:
            raise ia.SinCuota("HTTP 429")
        if url.endswith("/models"):
            return {"data": [{"id": "whisper-large"}, {"id": "llama-3.3-70b-versatile"}]}
        return {"choices": [{"message": {"content": "hola"}}]}
    monkeypatch.setattr(ia, "_peticion", falsa)
    texto, modelo, _ = ia.preguntar("prueba")
    assert texto == "hola" and modelo == "groq/llama-3.3-70b-versatile"


def test_openrouter_solo_modelos_gratis(monkeypatch):
    monkeypatch.setenv("OPENROUTER_API_KEY", "z"); ia._cache_modelos.clear()
    monkeypatch.setattr(ia, "_peticion", lambda *a: {"data": [
        {"id": "openai/gpt-5", "pricing": {"prompt": "0.00001", "completion": "0.00003"}},
        {"id": "deepseek/deepseek-chat:free", "pricing": {"prompt": "0", "completion": "0"}}]})
    assert ia._modelos("openrouter") == ["deepseek/deepseek-chat:free"]


def test_sin_claves_lo_dice_claro(monkeypatch):
    for v in ("GEMINI_API_KEY", "GROQ_API_KEY", "NVIDIA_API_KEY", "CEREBRAS_API_KEY", "OPENROUTER_API_KEY", "MISTRAL_API_KEY"):
        monkeypatch.delenv(v, raising=False)
    try:
        ia.preguntar("x"); assert False
    except RuntimeError as e:
        assert "No hay ninguna IA configurada" in str(e)


def test_nvidia_entra_en_la_cadena_tras_groq(monkeypatch):
    for v in ("GEMINI_API_KEY", "GROQ_API_KEY", "CEREBRAS_API_KEY", "OPENROUTER_API_KEY", "MISTRAL_API_KEY"):
        monkeypatch.delenv(v, raising=False)
    monkeypatch.setenv("NVIDIA_API_KEY", "n"); ia._cache_modelos.clear()

    def falsa(url, cuerpo, cab, timeout):
        assert "integrate.api.nvidia.com" in url
        if url.endswith("/models"):
            return {"data": [{"id": "nvidia/nv-embedqa-e5-v5"}, {"id": "meta/llama-3.3-70b-instruct"}]}
        return {"choices": [{"message": {"content": "ok"}}]}
    monkeypatch.setattr(ia, "_peticion", falsa)
    assert ia.preguntar("x")[1] == "nvidia/meta/llama-3.3-70b-instruct"


def test_una_ia_sin_cuota_o_colgada_no_se_vuelve_a_esperar_enseguida(monkeypatch):
    """Claude 16-12-2026: cada intento de la sala de guionistas volvía a esperar a las mismas IAs y el Diario se cortó a los 35 min."""
    for v in ("NVIDIA_API_KEY", "CEREBRAS_API_KEY", "OPENROUTER_API_KEY", "MISTRAL_API_KEY"):
        monkeypatch.delenv(v, raising=False)
    monkeypatch.setenv("GEMINI_API_KEY", "x"); monkeypatch.setenv("GROQ_API_KEY", "y")
    ia._cache_modelos.clear(); ia._descansa.clear()
    llamadas, caida = [], []

    def falsa(url, cuerpo, cab, timeout):
        if url.endswith("/models"):
            return {"data": [{"id": "llama-3.3-70b-versatile"}]}
        llamadas.append("gemini" if "generativelanguage" in url else "groq")
        if "generativelanguage" in url and not caida:
            raise RuntimeError("conexión: TimeoutError: timed out")
        if "groq" in url and caida:
            raise ia.SinCuota("HTTP 429")
        if "generativelanguage" in url:
            return {"candidates": [{"content": {"parts": [{"text": "vuelta"}]}}]}
        return {"choices": [{"message": {"content": "hola"}}]}
    monkeypatch.setattr(ia, "_peticion", falsa)
    assert ia.preguntar("a")[0] == "hola"
    n = llamadas.count("gemini")
    assert ia.preguntar("b")[0] == "hola" and llamadas.count("gemini") == n     # la segunda vez no espera a Gemini
    caida.append(1)
    assert ia.preguntar("c")[0] == "vuelta"                                      # si no queda ninguna despierta, se prueban todas
    ia._descansa.clear()


def test_peticion_lleva_agente_propio(monkeypatch):   # Groq/Cloudflare 1010 con el agente de urllib (18-12-2026)
    import ia
    visto = {}

    class R:
        def __enter__(self): return self
        def __exit__(self, *a): return False
        def read(self): return b"{}"

    def falso(req, timeout=0):
        visto["ua"] = req.get_header("User-agent")
        return R()
    monkeypatch.setattr(ia.urllib.request, "urlopen", falso)
    ia._peticion("https://x.invalid/v1", {"a": 1}, {}, 5)
    assert visto["ua"] and "urllib" not in visto["ua"].lower()


def test_respuesta_vacia_pasa_al_siguiente_modelo(monkeypatch):   # 18-12-2026: gpt-oss devolvió contenido vacío
    monkeypatch.setenv("GROQ_API_KEY", "y")
    for v in ("GEMINI_API_KEY", "NVIDIA_API_KEY", "CEREBRAS_API_KEY", "OPENROUTER_API_KEY", "MISTRAL_API_KEY"):
        monkeypatch.delenv(v, raising=False)
    ia._cache_modelos.clear(); ia._descansa.clear()

    def falsa(url, cuerpo, cab, timeout):
        if url.endswith("/models"):
            return {"data": [{"id": "openai/gpt-oss-120b"}, {"id": "llama-3.3-70b-versatile"}]}
        if cuerpo["model"] == "openai/gpt-oss-120b":
            return {"choices": [{"message": {"content": None}, "finish_reason": "length"}]}
        return {"choices": [{"message": {"content": "{}"}}]}
    monkeypatch.setattr(ia, "_peticion", falsa)
    texto, modelo, _ = ia.preguntar("prueba")
    assert texto == "{}" and modelo.endswith("llama-3.3-70b-versatile")


def test_json_ia_pone_comas_olvidadas():
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "bots"))
    from comun import json_ia
    assert json_ia('{"a": 1\n "b": [\n {"x": 1}\n {"y": "q"}\n ]\n}') == {"a": 1, "b": [{"x": 1}, {"y": "q"}]}
