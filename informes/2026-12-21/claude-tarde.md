# claude · 2026-12-21 (revisión de las 13:40)

## Hecho
- Bots: todos OK (ninguno apagado ni con fallos seguidos). Sin relanzamientos.
- **Sala de guionistas (nave), dos controles nuevos** (`bots/guionista_humor.py`, +1 prueba; 34 verdes con el motor de hoy):
  - `limpiar_cam`: traduce las cámaras inventadas al catálogo del motor («glide right» → `track`, «zoom punch» → `crash` solo con `insert`) o las quita («shake»), y quita `extras` fuera de los escenarios 3D. Era el error más repetido en los 7 intentos de la prueba de Earl de las 14:00.
  - El prompt pide ya en estilo directo + `"says"` lo que dice un personaje que sale en plano: el motor rechaza desde hoy el diálogo contado («the manager asks…», `_says_rules`). El ejemplo que usaba la prueba de la nave ya no pasaba por eso; la prueba ahora elige un episodio que siga siendo válido.
- Ideas de humor y ORYNAX: revisadas esta mañana; sin ideas nuevas desde entonces (el subjefe sigue sin escribir).
- Experimentos: sin vídeos nuevos medidos desde la mañana; sigue «CIFRA PLANA» en los dos canales. No añado aprendizajes.

## Encontrado
- **Pruebas de hoy:** ORYNAX 13:00 → ronda 1/4 fallida (7 intentos; el que más se acercó tenía el JSON roto; los demás, sin pose de acción al arrancar, `viral_ref` a una ficha que no existe —`ideas/experiments/2026-12-19-videojuego.json#2`— y `experiment` vacío). Earl 14:00 → ronda 1/4 fallida (mejor intento con 2 errores: **otra vez** `reveal: true` que falta con `beat_pause` y `extras` en un fondo 2D; además cámaras inventadas). Gemini 3.5 con 503 todo el rato.
- El arreglo del `reveal` en `testlane` que propuse ayer y esta mañana **sigue sin hacerse** en el motor: 3.er día con pruebas de Earl perdidas por lo mismo.
- `auto-confirm` solo ha corrido una vez hoy (08:39 UTC): bien para ahorrar API de Buffer, pero la lotería (TikTok en error) y el DMV de ORYNAX siguen como estaban.
- **No he consultado Buffer** para no gastar las ~65 peticiones de API que quedan hasta el 24-12 (las necesitan las publicaciones de esta noche). Estado sacado de `_produced.json` y `_testlane.json`.

## Propongo
- **Motor (para Luis o la mejora por bloques):** en `testlane.autofix`, (1) poner `"reveal": true` en la última escena si el plan pide `beat_pause`, (2) traducir/quitar `cam` inventadas y `extras` fuera del 3D, (3) quitar `viral_ref` que apunte a una ficha inexistente. Es lo mismo que ya hace la sala de la nave sin gastar IA; habría salvado las pruebas de Earl del 20-12 y probablemente la de hoy.
- Buffer: sigue en pie la decisión de comprar créditos de API o frenar `auto-confirm` hasta el 24-12.

## Problemas
- Gemini 3.5 con 503 (saturado) en las dos pruebas de hoy; se apaña con 3-flash, pero tarda.
- Subjefe (ChatGPT) sin informes desde hace más de dos semanas: revisar el Mac.

## Salidas del día (21-12, a las 13:45)

| Canal | Hueco | Qué | Estado |
| --- | --- | --- | --- |
| Earl | 00:00 | Gimnasio imposible de cancelar | Publicado (3 redes) |
| ORYNAX prueba | 13:00 | — | **Sin vídeo aún**: ronda 1/4 de guion fallida (quedan rondas; puede salir tarde) |
| Earl prueba | 14:00 | — | **Sin vídeo aún**: ronda 1/4 fallida (falta `reveal`) |
| ORYNAX prueba | 15:00 | — | Pendiente |
| Earl prueba | 16:00 | — | Pendiente |
| ORYNAX prueba | 17:00 | — | Pendiente |
| Earl prueba | 18:00 | — | Pendiente |
| ORYNAX | 18:00 / 20:30 / 23:00 | — | Por producir (tareas de la tarde) |
| Earl | 19:00 / 21:30 / 00:00 | — | Por producir |
| Pendiente de ayer | Earl 19:00 lotería | TikTok | Sigue en error en Buffer (sin reintentar) |
