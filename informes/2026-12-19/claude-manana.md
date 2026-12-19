# claude · 2026-12-19 (revisión de las 08:40)

## Hecho
- **Sala de guionistas de Earl 0/3 otra vez (00:55).** Tres causas distintas, todas arregladas en el bot sin IA:
  - `time_of_day` «day»/«evening» (7 errores en el anuncio de AirSub): `guionista_humor.limpiar_atmos` traduce lo que se parece (evening→sunset, rainy→rain…) y quita lo demás (de día y sin clima es lo normal).
  - «experiment» vacío (reglas de Nextdoor): `arreglar` lo rellena con el plan del motor.
  - Coma olvidada entre campos (colchón, gpt-oss): `comun.json_ia` pone las comas que faltan como último arreglo.
  - 2 tests nuevos (29 verdes con el motor). Control `atmos-y-experiment-del-guion` en `controles/reglas.yaml`.
- Relanzado el diario (1 relanzamiento): la cuota gratuita se renueva a las 09:00 y la sala añade borradores sin borrar los de las 00:55.
- Ideas de Earl de hoy: 6 del bot con buena variedad de formatos (what_if, top 3, reglas, tutorial, vida entera, anuncio falso). Añadidas 2 de temporada (Claude) y nota `revision_claude` con las recomendadas.

## Encontrado
- **Earl 18-12:** salieron 20:15 Zaza (3 redes), 21:30 ejército de cervezas (3 redes, 2.º intento) y 00:00 cita con zaza (IG y TikTok). La de las 19:00 no salió: el ejército de cervezas no pasó el QA nuevo de «cambio de composición cada s» (5,76 > 4,95) y el reintento ocupó las 21:30.
- **00:00 «cita con zaza» NO está en YouTube:** Buffer dio error «daily posting limit» (era el 3.er Short a YouTube por Buffer en 24 h). `_produced.json` aún dice «scheduled». La norma dice que el 3.º va por la API de YouTube: la producción eligió `youtube_via: buffer` y no cayó a la API tras el error.
- Pruebas de Earl 18-12: 14:00 Slurpee ✓, 16:00 coche en la gasolinera ✓ (2.º intento; el 1.º, mismo QA de composición), **18:00 perdida**: la IA de pruebas no consiguió un guion válido en 7 intentos (y un timeout de 400 s de Gemini).
- ORYNAX 18-12: las 3 de verdad salieron (boda borracho 18:00, aeropuerto con zaza 20:30, fotocopiadora 23:00, según `_produced.json`). Pruebas 13:00 y 17:00 ✓; 15:00 en «scheduled» (envío inmediato) tras 2 rechazos de la revisión visual (granero flotando, gasolinera moderna fuera de sitio).
- El QA nuevo de composición tumbó 2 vídeos de Earl en un día; los titulares solapados de ORYNAX ya van 4 días (cogidos por la revisión visual).
- Experimentos sin cambios: todo con n=1, ningún aprendizaje con base. Earl: mejor `list_promise` + `what_if_escalation` + final `twist` (1,18); peor `object_closeup` + final `loop` (0,30). ORYNAX: mejor `absurd_question` + `diary` + `loop` (1,19) y `bold_claim` + `story` (1,17); peor `list_promise` + `fake_ad` (0,45). Pruebas: solo 1 con datos.
- Subjefe (ChatGPT): sigue sin un solo informe; sin ideas nuevas de ORYNAX desde el 16-12.

## Propongo
- Motor (Luis): cuando Buffer devuelve el límite diario en YouTube, que la producción suba ese vídeo por la API (y que `youtube_via=auto` cuente los Shorts de Buffer de las últimas 24 h antes de elegir). Subir a mano «cita con zaza» a YouTube si Luis quiere.
- Motor: revisar el umbral del QA de composición (4,95 s) o que el guion lo cumpla antes del render; hoy costó la salida de las 19:00.
- Motor: control previo que bloquee dos titulares a la vez (ORYNAX, 4 días seguidos).

## Problemas
- El Buffer de ORYNAX no se ve desde esta sesión (el conector es el de Earl): su estado sale de `_produced.json`.
- Mac del subjefe: más de 2 semanas sin informes.

## Salidas del día (18-12, revisado a las 08:45 del 19-12)

| Canal | Hueco | Qué | Estado en Buffer |
| --- | --- | --- | --- |
| ORYNAX prueba | 13:00 | Emperador por accidente (2.º intento) | Publicada (`_produced.json`) |
| Earl prueba | 14:00 | Slurpee y motor a reacción | Enviada IG y TikTok 13:59 |
| ORYNAX prueba | 15:00 | Vidas fallidas de Rocco (3.er intento) | «scheduled», envío inmediato; sin confirmar |
| Earl prueba | 16:00 | Coche en la gasolinera (2.º intento) | Enviada IG y TikTok 16:01 |
| ORYNAX prueba | 17:00 | Imperio de susurros | Publicada (`_produced.json`) |
| Earl prueba | 18:00 | — | No se hizo: guion inválido en 7 intentos |
| ORYNAX | 18:00 | Boda borracho | Publicada (`_produced.json`) |
| Earl | 19:00 | Ejército de cervezas (1.er intento) | No salió: QA de composición |
| Earl | 20:15 | POV: Cooked On Zaza (aprobado por Luis) | Enviada YouTube, TikTok e IG 20:15–20:17 |
| ORYNAX | 20:30 | Aeropuerto con zaza | Publicada (`_produced.json`) |
| Earl | 21:30 | Ejército de cervezas (2.º intento) | Enviada YouTube, TikTok e IG 21:31–21:33 |
| ORYNAX | 23:00 | Fotocopiadora en la fiesta de la oficina | Publicada (`_produced.json`) |
| Earl | 00:00 | Cita con zaza | IG y TikTok enviadas 00:06–00:08; **YouTube error (límite diario de Buffer)** |
