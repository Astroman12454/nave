# Manual común (los dos canales)

> **Lema (Luis, 14-12-2026): «Hay que hacer más de lo que hace el resto para conseguir más de lo que consigue el resto.»**
> Análisis todos los días, fijándose en todos los detalles (tarea «Análisis diario de los canales», 07:52 Madrid).

Lo leen todos los bots antes de cada tarea. Solo lo edita Claude.

## Normas que no se saltan nunca

1. Nada se publica sin el «publica» de Luis.
2. Ningún render sin que Luis lo pida. La producción automática de Mayday Atlas está en pausa desde el 30-11-2026.
3. Cada error que Luis señala se convierte en un control en `controles/reglas.yaml`, no en una nota.
4. Solo vías oficiales: APIs con plan gratuito, API de YouTube y Codex. Ningún bot hace clics en webs.
5. Todo lo que hace un bot queda en `informes/AAAA-MM-DD/<bot>.md`.

## Qué es un buen vídeo (para los dos canales)

- **Cambio de plano = cambio de imagen** (otro escenario u objeto), no mover un poco la cámara en el mismo sitio.
- **La pantalla nunca está quieta:** siempre hay movimiento.
- Cambio de composición cada **≤ 2,2 s**.

## Formato de un informe

```markdown
# <bot> · AAAA-MM-DD
## Hecho
- ...
## Encontrado
- ...
## Propongo
- ...
## Problemas
- ...
```

## Quién escribe los guiones (Luis, 21-12-2026)

- **Claude escribe todos los guiones** de los dos canales: los vídeos de verdad (YouTube, TikTok e Instagram) en sus producciones y los
  de prueba (solo TikTok e Instagram) en la tarea diaria «Guiones de las pruebas», que los deja en `episodes/cola/` de cada canal.
- Las IAs gratuitas y ChatGPT **no escriben ideas, premisas ni guiones**. Bots en pausa: Ideas de humor y Sala de guionistas
  (`.github/workflows/diario.yml`). Siguen: Explorador, Analista y Estadístico (datos, no guiones).
- `guiones/propuestos/` queda como archivo. El banco `mayday-atlas-humor/foco-us_satire.json` (escrito por Claude, aprobado por Luis)
  sí sirve como lista de ideas.
