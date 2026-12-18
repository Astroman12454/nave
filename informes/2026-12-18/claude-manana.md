# claude · 2026-12-18 (revisión de las 08:40)

## Hecho
- **Ideas de humor (fallo del 17-12, «Invalid \escape»):** lector de JSON tolerante compartido (`comun.json_ia`) en Ideas y en la sala de guionistas, más un reintento antes de fallar. Con test.
- **Sala de guionistas 18-12 (0/3 listos):** Groq respondía «HTTP 403 error 1010» (Cloudflare bloquea el agente de urllib) y Gemini estaba sin cuota. `bots/ia.py` manda ahora un agente propio. Con test.
- **Control nuevo `fiesta-en-temporada`:** el bot propuso Acción de Gracias el 18-12; `ideas_humor.fiesta_pasada` lo rechaza y pide otra. Con test (15 tests verdes).
- Ideas de Earl de hoy (`mayday-atlas-humor/2026-12-18.json`) revisadas: recomendadas 1) guerra con el vecino (con Gary), 2) siervo de 1347 que llega a rey (sin chistes de peste), 3) top 3 del parque temático inventado. Acción de Gracias → pasarla a Navidad. Idea mía añadida para el 25–27-12: devolver un jersey el 26-12.
- 1 aprendizaje en el manual de Earl: el antagonista sufre su propio plan, con rótulos de 1–3 palabras (viral de 7,9 M).
- Relanzado el Diario (ideas + sala de guionistas) con los arreglos.

## Encontrado
- **CAUSA PRINCIPAL: las tareas programadas de Claude se quedaron sin uso.** Las 6 producciones del 17-12 (Earl 19:00, 21:30 y 00:00; ORYNAX 18:00, 20:30 y 23:00) y el lanzador de pruebas terminaron en «USAGE_LIMIT_REACHED» a los 10 s. No hubo vídeos de verdad el 17-12 en ninguno de los dos canales, y tampoco la revisión de Claude del 17-12.
- Ya el 16-12 por la noche faltaron Earl 21:30 y 00:00 y ORYNAX 23:00; el de ORYNAX 20:30 (termostato) se quedó en «queued» en `_produced.json`.
- Earl 16-12 19:00 (White Elephant): TikTok e Instagram enviados; YouTube en error en Buffer («daily posting limit»); `_produced.json` lo marca `publish_failed`.
- Pruebas: Earl 16:00 del 17-12 falló 3 veces (13,6 s y 14,1 s < 15 s mínimo; rótulos solapados). Mismos dos fallos que el 16-12 (kiss cam, césped de ORYNAX 14,5 s). Se repiten → es del motor (testlane), no de la nave.
- Subjefe (ChatGPT): sigue sin ningún informe (más de 13 días). Tampoco hay ideas nuevas de ORYNAX desde el 16-12: las de `orynax/2026-12-15.json` y `2026-12-16.json` siguen sin usar (las producciones no corrieron) y valen para hoy.
- Experimentos (n=1 en todo, muy poco): mejor entrada `list_promise` (1,18; formato `what_if_escalation`, final `twist`); peor `object_closeup` (0,30, final `loop`). `action_open` (boost) aún sin vídeos.

## Propongo
- Luis: decidir cómo recuperar el uso de Claude (esperar el reinicio, ampliar el plan o bajar a 2 vídeos al día por canal). Sin uso, la máquina no produce nada.
- Motor (para el taller o una producción): que el testlane alargue a ≥15 s antes de renderizar y que el validador bloquee dos titulares en el mismo instante; son los dos fallos que más pruebas tiran.
- ORYNAX: cerrar a mano el termostato del 16-12 (quedó en «queued»).

## Problemas
- No puedo ver el Buffer de ORYNAX desde esta sesión (el conector es el de Earl): sus estados salen de `_produced.json`.

## Salidas del día (17-12, más lo que faltaba del 16-12)

| Canal | Hueco | Qué | Estado |
| --- | --- | --- | --- |
| Earl | 16-12 19:00 | White Elephant | TikTok e IG enviados; YouTube en error (límite diario de Buffer) |
| Earl | 16-12 21:30 · 00:00 | — | No se hicieron |
| ORYNAX | 16-12 18:00 | anuncio de la nevera | Publicado |
| ORYNAX | 16-12 20:30 | termostato de papá | Se quedó en «queued», no salió |
| ORYNAX | 16-12 23:00 | — | No se hizo |
| ORYNAX prueba | 17-12 13:00 | — | No se hizo |
| Earl prueba | 17-12 14:00 | — | No se hizo |
| ORYNAX prueba | 17-12 15:00 | lujo en el contenedor | Programada en Buffer según `_produced.json` (sin confirmar) |
| Earl prueba | 17-12 16:00 | sushi de gasolinera | Falló 3 veces (duración < 15 s ×2, rótulos solapados) |
| ORYNAX prueba | 17-12 17:00 | — | No se hizo |
| Earl prueba | 17-12 18:00 | — | No se hizo |
| ORYNAX | 17-12 18:00 · 20:30 · 23:00 | — | No se hicieron (Claude sin uso) |
| Earl | 17-12 19:00 · 21:30 · 00:00 | — | No se hicieron (Claude sin uso) |
