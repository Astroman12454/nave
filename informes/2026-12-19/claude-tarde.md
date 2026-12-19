# claude · 2026-12-19 (revisión de las 13:40)

## Hecho
- **Sala de guionistas (relanzada a las 09:07): 1 borrador limpio de 3** (campesino del año 800 que inventa las suscripciones, nota 5, «revisar humor»). Los otros dos: FenceBot (otra coma en el JSON, en la línea 247; no se guarda la salida en bruto para ver el caso) y la secta de los snacks (`drop` «yogurt»/«lox», un «—» suelto y `pose: sit`).
  - `pose: sit` ya no es error: el motor lo permite desde las 11:03 (silla bajo el personaje).
  - Arreglado en el bot sin IA: `limpiar_drop` (solo balls/boxes/cans/money/pizza/presents; plurales y sinónimos se traducen, lo inventado se quita) y `limpiar_narracion` («—», «-», «&» sueltos → coma o «and»). Test nuevo; 30 verdes con el motor.
  - Control `drop-y-guiones-del-guion` en `controles/reglas.yaml`.
- Sin relanzamientos (la sala ya corrió a las 09:07 y la cuota gratuita de hoy está gastada en parte).
- Ideas de hoy: ya revisadas a las 08:40 (6 del bot + 2 de Claude); sin cambios desde entonces.

## Encontrado
- **Motor (mañana, Claude en el motor):** YouTube ya va solo 1 Short al día por Buffer y el resto directo por la API (`8e3121f`). «Cita con zaza» y White Elephant se resubieron a YouTube (Buffer muestra 2 envíos hoy a las 11:01 y 12:02). Resuelto lo que proponía esta mañana.
- También en el motor hoy: escenarios rellenos (`Dressing.ts`), 100 escenarios nuevos, figurantes sentados/bebiendo, acciones (sentarse, beber, puertas), el sitio reacciona, y **reparto nuevo (policía, jefe, doctora, cajera, abuela) bloqueado hasta que Luis lo apruebe**.
- **Prueba de Earl de las 14:00 perdida:** la IA de pruebas (Gemini, con dos 503) no sacó un guion válido en 7 intentos. Segundo hueco seguido de Earl que cae así (ayer las 18:00). Los errores son mecánicos y casi todos arreglables sin IA: «12–14 palabras sin cambiar de titular (máx. 11; añade un beat)», `on` que no aparece en la narración, `drop «stars»`, primera frase de 15 palabras (máx. 12), `action_open` sin objeto en el fotograma 0, `long` con 91 palabras (95–130).
- ORYNAX: prueba de las 13:00 «Checkout King» programada en Buffer (QA superado); no puedo confirmar el envío desde aquí (el conector es el Buffer de Earl). Prueba de 15:00 del 18-12 sigue en «scheduled» en `_produced.json`.
- Experimentos (producción, medianas ≥ 24 h):
  - Earl: `spiral` ya tiene 4 vídeos con datos y va en **0,65** (YouTube ~670 visitas), por debajo de `what_if_escalation` (1,19), `pov`/`callback` (1,05) y `fake_tutorial` (0,99), todos con n=1. Peor: `object_closeup` + `loop` (0,30) y una `absurd_question` con 0,09 (YouTube 88, IG 1; aún joven).
  - ORYNAX: mejor `absurd_question` + `diary` + `loop` (1,19) y `bold_claim` + `story` (1,17); peor `list_promise` + `fake_ad` (0,45). Todo n=1.
  - Pruebas: solo 1 con datos (pov_paranoia, 18 % visto en TikTok). Sin aprendizajes con base todavía: no añado ninguno al manual.
- Subjefe (ChatGPT): sigue sin informes ni ideas de ORYNAX desde el 16-12.

## Propongo
- **Para Luis (choca con su norma):** `spiral` está fijado como formato (`humor.focus_exp`) y con 4 vídeos es el formato de Earl que peor va (0,65 frente a ~1,0–1,2 de los demás, n=1 cada uno). Propongo soltarlo unos días para que el plan pruebe `what_if_escalation`, `fake_tutorial`, `top_list`, `fake_ad`… No lo aplico.
- **Motor (pruebas):** que `testlane` arregle sin IA lo mecánico antes de gastar otro intento (partir un beat cuando pasa de 11 palabras, quitar `on` que no está en la frase, `drop` fuera de lista → quitar, recortar la primera frase), como hace ya la sala de la nave. Dos huecos de Earl perdidos en 24 h por esto.
- Reparto nuevo (Officer Doug, Mr. Hargrove, Dr. Reyes, Tasha, Grandma June): espera tu visto bueno (`humor.cast_approved`).

## Problemas
- El Buffer de ORYNAX no se ve desde esta sesión: su estado sale de `_produced.json`.
- Buffer: el límite de la API va justo (14 de 150 peticiones en 15 min al revisar); hice solo 2 lecturas.
- Mac del subjefe: más de 2 semanas sin informes.

## Salidas del día (19-12, revisado a las 13:50)

| Canal | Hueco | Qué | Estado en Buffer |
| --- | --- | --- | --- |
| Earl (resubida) | 11:01 | «Cita con zaza» a YouTube (antes, límite de Buffer) | Enviada |
| Earl (resubida) | 12:02 | White Elephant a YouTube | Enviada |
| ORYNAX prueba | 13:00 | Checkout King | Programada (`_produced.json`), sin confirmar |
| Earl prueba | 14:00 | — | **Perdida**: guion inválido en 7 intentos (ronda 1/4) |
| ORYNAX prueba | 15:00 | — | Pendiente |
| Earl prueba | 16:00 | — | Pendiente (se lanza a las 15:47) |
| ORYNAX prueba | 17:00 | — | Pendiente |
| Earl prueba | 18:00 | — | Pendiente |
| ORYNAX | 18:00 · 20:30 · 23:00 | — | Por producir |
| Earl | 19:00 · 21:30 · 00:00 | — | Por producir (nada programado aún en Buffer) |
