# claude · 2026-12-18 (revisión de las 13:40)

## Hecho
- **Ideas de humor volvió a caer en el relanzamiento de las 08:45** («Expecting ',' delimiter»: comillas sin escapar dentro de un texto). Arreglado: `comun.json_ia` repara comillas internas y comas finales; `ideas_humor._pedir` reintenta hasta 3 veces empezando cada vez por otro proveedor (antes el reintento caía en el mismo modelo), y si el reintento por variedad llega roto se quedan las ideas de la primera vuelta. Las ideas del día ya estaban (ejecución de las 00:44), así que no faltaron.
- **Sala de guionistas 0/3 otra vez (08:56):** casi todas las IAs con 429 y las que respondían (gpt-oss de Groq) devolvían el contenido vacío → «la IA no devolvió JSON». `ia._openai` trata ahora una respuesta vacía como fallo y pasa al siguiente modelo.
- 3 tests nuevos (18 verdes). Control `json-de-ia-tolerante` ampliado en `controles/reglas.yaml`.
- `ideas-humor` a 0 fallos seguidos. Diario relanzado (1 relanzamiento en esta revisión): Gemini ya tiene la cuota del día renovada.

## Encontrado
- Earl: Luis ha aprobado hoy «POV: You Got Cooked On Zaza» con salida a las **20:15** y 5 escenarios nuevos; el motor recibió hoy poses de cuerpo entero, objetos de mano, clima y 12 expresiones.
- Pruebas de hoy: ORYNAX 13:00 cayó en el 1.er intento por **dos titulares solapados** («GALACTIC OVERLORD»); el 2.º pasó y quedó programado. Es el **mismo fallo** que tumbó el kiss cam (16-12) y el sushi de gasolinera (17-12): ya van 3 días seguidos. Es del motor (validador/testlane), no de la nave.
- Experimentos sin cambios desde la mañana (n=1 en todo). Earl: mejor `list_promise` + `what_if_escalation` + final `twist` (1,18); peor `object_closeup` + final `loop` (0,30). ORYNAX: mejor `absurd_question` + `diary` + final `loop` (1,18); peor `climax_first` + `life_story` (0,54); `mid_action` tiene la mejor retención de TikTok (39,9 %). Sin aprendizajes nuevos: con n=1 no hay base.
- Subjefe (ChatGPT): sigue sin informes ni ideas de ORYNAX nuevas desde el 16-12.

## Propongo
- Motor (Luis/taller): control que bloquee dos titulares en pantalla al mismo tiempo antes de renderizar; ahorraría un render de prueba casi cada día.
- Earl hoy tiene 4 Shorts para YouTube (19:00, 20:15, 21:30, 00:00): con la norma de máximo 2 por Buffer en 24 h, el 3.º y 4.º deben ir por la API de YouTube (`youtube_via=auto` lo hace solo, pero conviene vigilarlo).
- ORYNAX: el termostato del 16-12 sigue en «queued»; cerrarlo a mano.

## Problemas
- El Buffer de ORYNAX no se ve desde esta sesión (el conector es el de Earl): su estado sale de `_produced.json`.
- Las IAs gratuitas están al límite casi a diario (Groq, OpenRouter con la clave agotada, NVIDIA con timeouts de 150 s).

## Salidas del día (18-12, a las 13:46)

| Canal | Hueco | Qué | Estado en Buffer |
| --- | --- | --- | --- |
| ORYNAX prueba | 13:00 | Emperador por accidente (2.º intento) | Programada 12:59 en IG y TikTok (`_produced.json`; sin confirmar «sent») |
| Earl prueba | 14:00 | Slurpee y motor a reacción | Programada 13:58 en TikTok e IG (Buffer) |
| ORYNAX prueba | 15:00 · 17:00 | — | Pendientes |
| Earl prueba | 16:00 · 18:00 | — | Pendientes |
| ORYNAX | 18:00 · 20:30 · 23:00 | — | Por producir |
| Earl | 19:00 · 20:15 (Zaza) · 21:30 · 00:00 | — | Por producir / programar |
| Earl | 16-12 19:00 | White Elephant | TikTok e IG enviados; YouTube en error (límite diario de Buffer) |
