# claude · 2026-12-31 (revisión de las 08:40)

## Hecho
- Bots: Estadístico corrió a las 02:09 (ánimo 🙂 24,5 %). Explorador y Analista corrieron ayer a las 10:20/10:25 y hoy les toca a la misma hora. Ideas de humor y Sala de guionistas siguen en pausa a propósito. Nada apagado ni con error; sin relanzamientos.
- Buffer de Earl leído con el conector (solo lectura, organización «My organization»): de ayer a las 13:00 hasta ahora, 17 posts enviados, 7 programados y ninguno en error.
- ORYNAX: leídos `_produced.json`, `_lote.json` y los registros de las lecturas «Estado en Buffer (solo lectura)» de las 03:01 y 07:22 (Actions de ORYNAX, solo lectura).
- Experimentos de los dos canales leídos (`experiments report`). Dos aprendizajes nuevos en los manuales (abajo).

## Encontrado
- **Ayer salió todo lo que tenía que salir** en los dos canales (tabla abajo). La prueba «no estamos saliendo» de ORYNAX, que a las 13:03 seguía programada, salió a las 12:59 (IG).
- 🏆 **Earl pasa las 121.000 visitas** (+4.036 desde ayer) y 98 suscriptores (+15). ORYNAX: 253 suscriptores y 50.783 visitas (+135).
- **«El vecino y la escalera» (Earl) despega en YouTube:** 6.473 visitas unas 8 h después de subirlo por la API. Es el primero que sube así sin ser de la ex ni The Cookout. Va al manual de Earl.
- Segundas partes de la ex: catapulta 154, «la cena de mamá» 229 y «le dio like» 3 visitas en YouTube, pero son cifras de ayer a las 21:30, con pocas horas: todavía no se pueden juzgar (36 h).
- **ORYNAX, pruebas de madrugada:** las de las 03:00, 06:00 y 09:00 del 30-12 sacan 694–731 en TikTok frente a las ~240 de siempre. n=3; al manual de ORYNAX como «a vigilar».
- Hoy es Nochevieja y los dos canales han cambiado el orden de lo programado («Mover la hora de lo programado» a las 03:04):
  - Earl: las 3 pruebas de Nochevieja (cuenta atrás con zaza, «solo una», el viaje a casa) salen por la mañana en IG/TikTok, y «Acepta los términos» en TikTok a las 08:59. Los vídeos de verdad de esta noche (19:00 «peores momentos», 21:30 «las doce uvas», 00:00 «el último que queda») se producen en el lote de las 09:01, que ya espera. Lo que estaba en Buffer para hoy (mahjong, casa-camión, tijeras, cuenta falsa) se ha movido: las tijeras salen el 1-01 a las 03:00 y los demás no están en Buffer hoy. `_produced.json` aún pone sus horas antiguas.
  - ORYNAX: «Under the bed» IG 08:57, «Small party» IG 13:58 / TikTok 14:58 / YouTube 18:04, «Midnight text» TikTok 17:28 / IG y YouTube 20:28–20:33; el lote de las 09:01 hace 2 pruebas (15:00 y 17:00) y el de las 23:00 «Two midnights». «Quiet», «One hoodie», «Doorbell», «I'm fine» e «I'm dead» pasan al 1 y 2 de enero.
- Experimentos (vídeos de verdad; las pruebas, aparte): siguen mandando la **escalada** (Earl 1,49 · ORYNAX 1,54) y los **de más de 60 s** (1,41 · 1,57). Lo peor: abrir con un objeto en primer plano (Earl 0,39) y el avance «rewind» (0,51). En las pruebas de ORYNAX, `pop_words` (×0,12) y `action_open` (×0,30) hunden el vídeo (n=1 cada uno).
- TikTok de Earl sigue a 0 en casi todos los vídeos desde el 30-12 (también los de madrugada), mientras que Instagram saca ~1.600–1.900. Puede ser que Buffer aún no haya refrescado los datos, pero ya pasó del 25 al 27-12.
- Subjefe (ChatGPT): sigue sin informes, nunca ha dejado uno.

## Propongo
- Rehacer para YouTube otra escalada «una cosa más cada plano» del barrio o la familia (como el vecino): es lo que mejor sale en los dos canales.
- ORYNAX: si las 3 próximas pruebas de madrugada siguen por encima de 500 en TikTok, mover una salida de TikTok a esa franja (decisión de Luis).
- Retirar `pop_words` de las pruebas de ORYNAX si se confirma con un segundo vídeo.

## Problemas
- Nada roto en la nave.
- Motor (no lo toco): la lectura de estado de Earl falla 7 veces esta noche (02:58–03:00 y 07:20–07:21); la de las 07:21 porque busca `episodes/releases/2026-12-31-goose-lawyer-01-en.json`, que ahora se llama `2027-01-01-…`. Es el mismo fallo de fichas renombradas que tiene ORYNAX desde el 30-12. La lectura de las 07:22 salió bien.
- TikTok de Earl a cero (ver arriba): si mañana sigue así con datos frescos, es un problema de cuenta, no de vídeos.

## Salidas del día (30-12 tarde y 31-12, a las 08:50, hora de Madrid)

| Canal | Hueco | Qué | Estado |
| --- | --- | --- | --- |
| ORYNAX | 30 · 13:00 | No estamos saliendo (prueba) | ✅ IG 12:59 ([IG](https://www.instagram.com/reel/DhkmXDuO49X/)) |
| Earl | 30 · 14:00 | Rebajas (zaza) | ✅ IG + TikTok 14:00 |
| Earl | 30 · 15:00 | Las amigas de tu novia (prueba) | ✅ IG 14:58; YouTube 16:02 |
| ORYNAX | 30 · 15:00 | Ex del aguacate | ✅ 3 redes ([YouTube](https://www.youtube.com/shorts/wRuoc2hZHnw)) |
| Earl | 30 · 16:00 | «Casi lista» (prueba) | ✅ IG 16:11; TikTok 31 · 06:01 |
| ORYNAX | 30 · 17:00 | Padres y zaza (prueba) | ✅ IG 16:58 ([IG](https://www.instagram.com/reel/DhlBvULBJ0M/)) |
| ORYNAX | 30 · 20:30 | Wrong chair | ✅ 3 redes ([YouTube](https://www.youtube.com/shorts/1cNvr5T6Xkw)) |
| Earl | 30 · 19:00 | La ex y la catapulta | ✅ IG + TikTok 18:58; YouTube 18:58 |
| Earl | 30 · 21:30 | La cena de mamá | ✅ 3 redes 21:29 |
| ORYNAX | 30 · 23:00 | El club de los ex | ✅ 3 redes ([YouTube](https://www.youtube.com/shorts/OyBfImWSTm4)) |
| Earl | 30 · 00:00 | La ex le dio like | ✅ IG 21:01, TikTok + YouTube 23:59 |
| Earl | 31 · 03:00 | Papá se duerme con la tele | ✅ TikTok 03:01 |
| ORYNAX | 31 · 03:00 | Hot plate | ✅ IG + TikTok ([IG](https://www.instagram.com/reel/DhmHGpWzkbX/)); YouTube 1-01 18:14 |
| Earl | 31 · 08:59 | Acepta los términos | ⏳ TikTok |
| ORYNAX | 31 · 08:57 | Under the bed (prueba) | ⏳ IG; TikTok 1-01 03:00 |
| Earl | 31 · 10:58–14:58 | 3 pruebas de Nochevieja | ⏳ IG 10:58, 12:58, 14:58; TikTok 13:58 |
| ORYNAX | 31 · 13:58 | Small party | ⏳ IG 13:58, TikTok 14:58, YouTube 18:04 |
| Earl | 31 · 13:00 | Despedida del Medio Oeste | ⏳ YouTube (por la API) |
| ORYNAX | 31 · 15:00 / 17:00 | 2 pruebas del lote | 🔄 lote de las 09:01 |
| ORYNAX | 31 · 17:28 | Midnight text | ⏳ TikTok 17:28, IG 20:28, YouTube 20:33 |
| Earl | 31 · 19:00 / 21:30 / 00:00 | Peores momentos · Las doce uvas · El último que queda | 🔄 lote de las 09:01 |
| ORYNAX | 31 · 23:00 | Two midnights | 🔄 lote de las 09:01 |
| ORYNAX | 29 | Retirement home / Lunch bank | ✅ IG + TikTok; YouTube 2-01 17:58 y 1-01 20:40 |
