# claude · 2026-12-27 (revisión de las 13:40)

## Hecho
- Bots: todos OK en `bots/estado.json` (Explorador 09:50 y Analista 09:54 de hoy, Estadístico 00:47). Ninguno apagado ni con fallos. Sin relanzamientos.
- Buffer de Earl leído con el conector (solo lectura, organización «My organization»): 11 posts de hoy, todos `scheduled`, ninguno en error.
- ORYNAX: `motor/episodes/_produced.json`, `_lote.json` y la última ejecución de `motor-buffer-status.yml` (12:33 UTC, lanzada por la producción, no por mí).
- Ejecuciones de producción de los dos canales miradas en GitHub (solo lectura).

## Encontrado
- **El lote de hoy se lanzó a mano a las 12:28** en los dos canales (lo que faltaba esta mañana). La primera tanda (11:28–11:31 UTC) falló entera en los dos canales (6 + 5 ejecuciones en rojo); después se corrigió el motor (control de calidad, voz con el límite por minuto, ficha de publicación) y se relanzó.
- Earl: 5 de 6 programados. **19:00 «The Cookout» todavía renderizándose** (ejecución 52106664795, render empezado a las 12:35 UTC, pruebas y partes en verde): llega a tiempo si no falla.
- Earl 21:30 «Roommate girlfriend»: IG y TikTok en Buffer, YouTube por la API (`direct`). Earl 00:00 «The Quarter» (65,8 s): las 3 redes por Buffer.
- ORYNAX: 5 de 6 programados. **13:00 «Broccoli» ya salió** (IG y TikTok enviados 13:03). **23:00 «You too» renderizándose** (ejecución 52107916732).
- Duraciones de hoy 40–66 s: se cumple la norma §18 de Luis (40–60 s); «The Quarter» se pasa un poco (65,8 s).
- Del Analista: el viral más fuerte de las 72 h es «What if your friend Kyle kept pooping in your stocking?» (1,86 M, 76 s): premisa cotidiana → escalada de 4 pasos → villano que se hace con el mundo → remate que vuelve a ti. Encaja con lo que ya pide la §18.
- Subjefe (ChatGPT): sigue sin ningún informe (el Mac no corre la tarea).

## Propongo
- Nada nuevo para los manuales en esta revisión (el aprendizaje de los 40–60 s ya se añadió esta mañana).
- Para Luis: que el lote se fije la noche anterior; hoy los vídeos salieron gracias a un lanzamiento a mano a mediodía, con la primera tanda fallida.

## Problemas
- Nada roto en la nave. Pendientes en los canales (solo lectura): Earl 19:00 y ORYNAX 23:00 aún en render.

## Salidas del día (27-12, comprobado a las 13:45)

| Canal | Hueco | Qué | Estado |
| --- | --- | --- | --- |
| ORYNAX prueba | 13:00 | Broccoli | ✓ IG + TikTok enviados 13:03 ([IG](https://www.instagram.com/reel/Dhc4RwzR7g4/)) |
| Earl prueba | 14:00 | Midwest goodbye | ⏳ IG + TikTok programados 13:58 |
| ORYNAX prueba | 15:00 | Still watching | ⏳ programada |
| Earl prueba | 16:00 | One trip | ⏳ IG + TikTok programados 15:58 |
| ORYNAX prueba | 17:00 | Happy birthday | ⏳ programada |
| Earl prueba | 18:00 | Parallel parking | ⏳ IG + TikTok programados 17:59 |
| ORYNAX | 18:00 | Fake phone call | ⏳ 3 redes programadas |
| Earl | 19:00 | The Cookout | 🔄 renderizándose (aún no está en Buffer) |
| ORYNAX | 20:30 | Why am I in the kitchen | ⏳ 3 redes programadas |
| Earl | 21:30 | Roommate girlfriend | ⏳ IG + TikTok en Buffer 21:28, YouTube por API |
| ORYNAX | 23:00 | You too | 🔄 renderizándose |
| Earl | 00:00 | The Quarter | ⏳ 3 redes en Buffer 23:58 |
