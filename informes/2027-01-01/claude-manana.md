# claude · 2027-01-01 (revisión de las 08:40)

## Hecho
- Bots: Estadístico (02:27) corrió bien; Explorador y Analista, ayer a las 10:26–10:28 sin fallos. Ideas de humor y Sala de guionistas siguen en pausa a propósito. Nada apagado ni con error; sin relanzamientos.
- Buffer de Earl leído con el conector (solo lectura, organización «My organization»): de ayer 12:00 a hoy 09:00, **16 enviados, 0 en error**; 12 programados para hoy.
- ORYNAX (sin conector de Buffer propio): leídos `_produced.json` y la salida de «Confirmar que los vídeos salieron» de las 00:57 UTC (Actions de ORYNAX, solo lectura).
- Experimentos de los dos canales: no hay cifras nuevas desde ayer a las 21:30 UTC (la medida de las 06:23 UTC aún no ha corrido). Con lo de anoche, 2 aprendizajes nuevos en los manuales (abajo).

## Encontrado
- 🎉 **Nochevieja salió entera en los dos canales.** Earl: «Peores momentos», «Las doce uvas» y «El último que queda» en YouTube (API, 18:58 / 21:27 / 23:57), IG y TikTok. ORYNAX: «Small party», «Midnight text» y «Two midnights» confirmados en las 3 redes.
- 🏆 **Earl pasa las 100.000 visitas** (143.726; +22.596 en un día) y llega a 106 suscriptores. ORYNAX: 53.374 visitas y 255 suscriptores.
- **«El vecino y la escalera» de Earl: 18.175 visitas en YouTube** (ayer por la mañana 6.473). Con «La ex y el castillo» (25.673) son los únicos dos por encima de 11.000: los dos son una persona de tu vida que sube la apuesta plano a plano.
- ORYNAX: «Exes club» es el mejor de la semana en IG (2.338) y en YouTube (1.217), pero YouTube de Rocco sigue en su techo de ~1.000 (8 de los 10 mejores entre 980 y 1.220).
- ORYNAX: 5 vídeos apuntados como del 31-12 («Quiet», «One hoodie», «Doorbell», «I'm fine», «I'm dead») **no son fallos**: Buffer los ha pasado a hoy y mañana (quiet 09:57/12:57, hoodie 14:58, doorbell 16:57, I'm fine 19:57/22:57, I'm dead 2-01). Por eso siguen «scheduled» en `_produced.json`.
- Earl: «Tijeras» salió en IG y TikTok a las 03:00; su YouTube va por Buffer hoy a las 21:30. Los de hoy (ganso abogado 19:00, mahjong de la abuela y bañera-yate 00:00) están hechos y programados; YouTube del ganso y de la bañera por la API.
- Subjefe (ChatGPT): sigue sin informes, nunca ha dejado uno. `guiones/propuestos/orynax/` solo tiene el LEEME: nada que revisar.
- Ideas de humor: el bot está en pausa desde el 21-12 (los guiones los escribe Claude); no hay ideas nuevas que revisar.

## Aprendizajes añadidos
- `manuales/mayday-atlas.md`: «alguien de tu vida se pasa de la raya» + escalada es lo único que rompe el techo de YouTube (la ex 25.673, el vecino 18.175). Confirma la norma §18 de Luis; no la cambia.
- `manuales/orynax.md`: la ex también es el mejor tema de Rocco, pero sin escalada no salta de ~1.000 en YouTube.

## Propongo
- Para Luis: probar en ORYNAX un vídeo de «tipo de persona» CON escalada (una cosa más cada plano), con premisa distinta a la de Earl. Es lo que separa a los dos vídeos grandes de Earl del resto.
- Rehacer para YouTube otra escalada del barrio o de la familia en Earl (el suegro, la compañera de piso, el jefe…).

## Problemas
- Nada roto en la nave.
- Motor (no lo toco): **«Pruebas del motor» en rojo en los dos canales con la tanda F** (06:29–06:30 UTC): `test_world_rules` falla porque en `toon_datebistro` una persona atraviesa una mesa a los 26 s. Lo de hoy de Earl ya está hecho, pero frenará el próximo render (o el del lote) si no se arregla.
- Motor: la lectura de estado de Earl falló 9 veces ayer a las 12:24–12:44 UTC (fichas renombradas, ya conocido).
- `_lote.json` de los dos canales sigue con fecha del 31-12. En Earl lo de hoy ya está producido; en ORYNAX no puedo ver desde aquí qué va en YouTube hoy a las 18:00, 20:30 y 23:00 (no tengo su Buffer): mirarlo en la revisión de las 13:40.

## Salidas del día (31-12 desde las 12:00 y 1-01, a las 08:50, hora de Madrid)

| Canal | Hueco | Qué | Estado |
| --- | --- | --- | --- |
| Earl | 31-12 12:58 | «Solo una» (prueba) | ✅ IG 13:02 |
| Earl | 31-12 13:00 | El viaje a casa (prueba) | ✅ YouTube (API); IG 14:59; TikTok 1-01 06:04 |
| Earl | 31-12 13:58 | «¿Por qué número vas?» (prueba) | ✅ TikTok 13:59 |
| ORYNAX | 31-12 13:00 | Under the bed / La lista borracha (pruebas) | ✅ IG (ya visto ayer); ⚠️ «La lista» sin apuntar en `_produced.json` |
| ORYNAX | 31-12 18:00 | Small party | ✅ IG + TikTok + YouTube |
| Earl | 31-12 19:00 | Peores momentos | ✅ IG 15:58 · TikTok 18:59 · YouTube 18:58 (API) |
| ORYNAX | 31-12 20:30 | Midnight text | ✅ IG + TikTok + YouTube |
| Earl | 31-12 21:30 | Las doce uvas | ✅ IG 18:33 · TikTok 21:29 · YouTube 21:27 (API) |
| ORYNAX | 31-12 23:00 | Two midnights | ✅ IG + TikTok + YouTube |
| Earl | 1-01 00:00 | El último que queda | ✅ IG 21:00 · TikTok 23:59 · YouTube 23:57 (API) |
| Earl | 1-01 03:00 | Tijeras | ✅ IG + TikTok 03:03; YouTube hoy 21:30 (Buffer) ⏳ |
| Earl | 1-01 06:00 | Nueve manzanas en caja (TikTok) | ✅ 06:04 |
| Earl | 1-01 09:00 | «Solo una» (TikTok) | ⏳ programado 09:00 |
| ORYNAX | 1-01 09:57 / 12:57 | Quiet (prueba) | ⏳ TikTok / IG |
| Earl | 1-01 10:57–17:27 | Despedida mexicana, zapatos, ex y perro, ganso, abuela | ⏳ 7 posts IG/TikTok programados |
| ORYNAX | 1-01 14:58 / 16:57 | One hoodie / Doorbell (pruebas) | ⏳ IG |
| Earl | 1-01 19:00 | Ganso abogado | ⏳ TikTok 18:57 · YouTube 18:57 (API) · IG 15:57 |
| ORYNAX | 1-01 19:57 / 22:57 | I'm fine | ⏳ TikTok / IG |
| Earl | 1-01 21:30 | Mahjong de la abuela + YouTube de «Tijeras» | ⏳ IG 17:27 · TikTok 16:01 · YouTube Tijeras 21:30 (Buffer) |
| Earl | 2-01 00:00 | Bañera-yate | ⏳ IG 20:57 · TikTok 23:57 · YouTube 23:57 (API) |
| ORYNAX | 1-01 18:00 / 20:30 / 23:00 | YouTube de hoy | ❔ sin ver desde aquí (mirar a las 13:40) |
