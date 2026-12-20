"""Utilidades compartidas por todos los bots de la nave (solo librería estándar)."""
import datetime as dt
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo

RAIZ = Path(__file__).resolve().parent.parent
MADRID = ZoneInfo("Europe/Madrid")
ESTADO = RAIZ / "bots" / "estado.json"


def json_ia(salida: str, reparar: bool = False) -> dict:
    """JSON de la respuesta de una IA. Tolera barras invertidas sueltas (\\e, \\$…), que tumbaron Ideas de humor el 17-12-2026."""
    import re
    m = re.search(r"```json\s*(\{.*\})\s*```", salida, re.S) or re.search(r"(\{.*\})", salida, re.S)
    if not m:
        raise ValueError("la IA no devolvió JSON")
    texto = m.group(1)
    try:
        return json.loads(texto)
    except json.JSONDecodeError:
        arreglado = re.sub(r'\\(?![\\"/bfnrtu])', r"\\\\", texto)
        try:
            return json.loads(arreglado, strict=False)
        except json.JSONDecodeError:   # 18-12-2026 «Expecting ',' delimiter»: comillas sin escapar dentro de un texto o coma final
            try:
                return json.loads(_comillas_internas(arreglado), strict=False)
            except json.JSONDecodeError:   # 19-12-2026: coma olvidada entre dos campos u objetos (gpt-oss, sala de guionistas)
                try:
                    return json.loads(_comas_que_faltan(_comillas_internas(arreglado)), strict=False)
                except json.JSONDecodeError as e:   # 20-12-2026: tercera vez «Expecting ',' delimiter»: reparador general si está
                    datos = _reparador(texto) if reparar else None   # solo guiones: puede perder un trozo y el validador lo ve
                    if not datos:
                        raise e
                    return datos


def _reparador(texto: str) -> dict | None:
    """json_repair (si está instalado: lo instala guiones.yml/diario.yml) para lo que no arreglan los parches de arriba."""
    try:
        from json_repair import loads
        datos = loads(texto)
    except Exception:   # noqa: BLE001
        return None
    return datos if isinstance(datos, dict) and datos else None


def _comas_que_faltan(texto: str) -> str:
    """Pone la coma que la IA olvidó al final de una línea cuando la siguiente abre otro campo u objeto."""
    import re
    return re.sub(r'(["}\]]|\d|true|false|null)(\s*\n\s*)(?=["{\[])', r"\1,\2", texto)


def _comillas_internas(texto: str) -> str:
    """Escapa comillas dobles sueltas dentro de valores de una línea («"title": "Earl's "best" day",») y quita comas finales."""
    import re
    lineas = []
    for linea in texto.splitlines():
        m = re.match(r'^(\s*(?:"[^"\n]*"\s*:\s*)?)"(.*)"(\s*,?\s*)$', linea)
        if m and '"' in m.group(2).replace('\\"', "") and not re.search(r'"\s*[:,]\s*"', m.group(2)):
            interior = re.sub(r'(?<!\\)"', r'\\"', m.group(2))
            linea = f'{m.group(1)}"{interior}"{m.group(3)}'
        lineas.append(linea)
    return re.sub(r",(\s*[}\]])", r"\1", "\n".join(lineas))


def hoy() -> str:
    return dt.datetime.now(MADRID).strftime("%Y-%m-%d")


def ahora() -> str:
    return dt.datetime.now(MADRID).strftime("%Y-%m-%d %H:%M")


def config() -> dict:
    return json.loads((RAIZ / "bots" / "config.json").read_text(encoding="utf-8"))


def nave_parada() -> bool:
    return (RAIZ / "PARAR").exists()


def clave(nombre: str) -> str:
    valor = os.environ.get(nombre, "").strip()
    if not valor:
        raise RuntimeError(f"Falta el secreto {nombre}")
    return valor


def http_json(url: str, cuerpo: dict | None = None, timeout: int = 120) -> dict:
    datos = json.dumps(cuerpo).encode() if cuerpo is not None else None
    req = urllib.request.Request(url, data=datos, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        detalle = e.read().decode(errors="replace")[:500]
        # Nunca mostrar la URL completa: puede llevar la clave.
        raise RuntimeError(f"HTTP {e.code}: {detalle}") from None


def escribir_informe(bot: str, secciones: dict[str, list[str]]) -> Path:
    carpeta = RAIZ / "informes" / hoy()
    carpeta.mkdir(parents=True, exist_ok=True)
    ruta = carpeta / f"{bot}.md"
    lineas = [f"# {bot} · {hoy()}", "", f"_Generado: {ahora()} (Madrid)_", ""]
    for titulo in ("Hecho", "Encontrado", "Propongo", "Problemas"):
        lineas.append(f"## {titulo}")
        contenido = secciones.get(titulo) or ["Nada."]
        lineas += contenido
        lineas.append("")
    ruta.write_text("\n".join(lineas), encoding="utf-8")
    return ruta


def _estado() -> dict:
    return json.loads(ESTADO.read_text(encoding="utf-8")) if ESTADO.exists() else {}


def registrar(bot: str, ok: bool, nota: str = "") -> bool:
    """Guarda el resultado. Devuelve True si el bot debe quedar apagado."""
    estado = _estado()
    e = estado.get(bot, {"fallos_seguidos": 0, "apagado": False})
    e["ultima"] = ahora()
    e["ok"] = ok
    e["nota"] = nota[:200]
    e["fallos_seguidos"] = 0 if ok else e.get("fallos_seguidos", 0) + 1
    if e["fallos_seguidos"] >= config()["fallos_para_apagar"]:
        e["apagado"] = True
    estado[bot] = e
    ESTADO.write_text(json.dumps(estado, indent=2, ensure_ascii=False), encoding="utf-8")
    return e["apagado"]


def bot_apagado(bot: str) -> bool:
    return _estado().get(bot, {}).get("apagado", False)


def ejecutar(bot: str, funcion) -> None:
    """Envoltorio común: PARAR, apagado por fallos, informe de error."""
    if nave_parada():
        print("Archivo PARAR presente: la nave está detenida.")
        return
    if bot_apagado(bot):
        print(f"{bot} está apagado por fallos seguidos. Claude debe revisarlo.")
        return
    try:
        nota = funcion() or "ok"
        registrar(bot, True, nota)
        print(f"{bot}: {nota}")
    except Exception as exc:  # noqa: BLE001 — todo fallo se registra
        apagado = registrar(bot, False, str(exc))
        escribir_informe(bot, {
            "Problemas": [f"- Error: {exc}"] + (["- **Bot apagado tras 3 fallos seguidos.**"] if apagado else []),
        })
        print(f"{bot} falló: {exc}", file=sys.stderr)
        sys.exit(1)
