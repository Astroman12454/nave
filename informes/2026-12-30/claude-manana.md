# claude · 2026-12-30 (revisión de las 08:40)

## Hecho
- Bots: Explorador (29-12 10:36), Analista (29-12 10:43) y Estadístico (30-12 02:24) bien; hoy Explorador y Analista aún no tocan (≈10:30). Ideas de humor y Sala de guionistas siguen en pausa a propósito. Nada apagado ni con error; sin relanzamientos.
- Buffer de Earl leído con el conector (solo lectura, organización «My organization»): ayer 9 de 9 posts enviados, hoy 2 enviados (madrugada) y 9 programados, ninguno en error.
- ORYNAX: no hay Buffer de ORYNAX en esta sesión; leídos `_produced.json`, `_lote.json`, `published.json` (rama `renders`) y las ejecuciones de Actions.
- Experimentos de los dos canales leídos (`experiments report`) y cifras de `_performance.json`.
- Manual de Earl: un aprendizaje nuevo (la ex y el castillo, abajo).

## Encontrado
- 🎉 **Earl pasa las 100.000 visitas** (objetivo cumplido; el Estadístico ya marca 1.000.000 de meta). 117.094 visitas, 83 suscriptores (+3).
- 🚀 **«La ex y el castillo» (28-12) salta: 25.720 visitas y 421 likes en YouTube** (6.781 → 25.720 en 15 h y se para, como The Cookout a ~10.700). En IG y TikTok, lo normal (1.637 / 341). Las segundas partes de la ex salen hoy (catapulta 19:00, «le dio like» 00:00, «El club de los ex» de ORYNAX 23:00).
- ORYNAX sigue sin romper el techo de YouTube (mejor 1.333); 50.648 visitas (50,6 % del objetivo), 253 suscriptores.
- **Earl ayer 3/3 salieron en las 3 redes** (toro 18:58, mansión de cartón 21:27, todo el mundo corre 23:59/00:00). YouTube de los tres por Buffer.
- **Nueva madrugada (NORMAS §50, Luis 30-12 00:29):** los vídeos ya hechos salen en IG + TikTok a las 03:00, 06:00 y 09:00. Earl: termostato 03:00 ✓ y «¿dónde cenamos?» 06:00 ✓ enviados; el vecino de la escalera a las 09:00 programado. `_produced.json` aún pone a esos episodios en sus horas antiguas (dato viejo).
- ORYNAX ayer: «La servilleta» 20:30 salió en las 3 redes (con enlaces). «Retirement home» (17:59) y «Lunch bank» (22:59) iban solo IG + TikTok; **no lo puedo confirmar** (sin Buffer de ORYNAX y la confirmación de las 00:58 no los apuntó). El YouTube de «Retirement home» se movió al 2-01.
- Lote de hoy fijado en los dos canales (Earl: prueba 18:00 + 00:00; ORYNAX: pruebas 13:00, 15:00, 17:00 + 18:00); `lanzar-lote` ya espera dentro hasta las 09:01.
- 🔴 ORYNAX: el «Estado en Buffer (solo lectura)» de las 03:05 falló: `recover_published.py` busca `episodes/releases/2026-12-29-cat-on-you-01-en.json`, que no existe (la prueba se renombró al 30-12). Es del motor; no lo toco.
- Experimentos sin cambios de fondo: siguen ganando `mid_action` (Earl 1,35 con 31; ORYNAX 1,53 con 23) y `xlong` (Earl 1,41 con 25). Peor: `object_closeup` (0,45) y `teaser` (0,59). En ORYNAX, en pruebas, `pop_words` ×0,12 y `action_open` ×0,30 (n=1 cada uno).
- Subjefe (ChatGPT): sigue sin informes, nunca ha dejado uno.

## Propongo
- No juzgar un YouTube antes de las 36 h: la ex y The Cookout saltaron entre las 12 y las 36 h.
- Si una segunda parte de la ex pasa de 5.000 en YouTube, hacer de la ex una serie fija de Earl.
- Para el motor (Luis o la sesión que lo mejore): que `recover_published.py` no se caiga si falta la ficha de un episodio renombrado.

## Problemas
- Nada roto en la nave. Solo el fallo de lectura de ORYNAX de arriba (motor).

## Salidas del día

### Ayer, 29-12

| Canal | Hueco | Qué | Estado |
| --- | --- | --- | --- |
| Pruebas (los dos) | 13:00–18:00 | — | ⏸ ninguna (`PAUSA_PRUEBAS`) |
| ORYNAX | 18:00 | Retirement home | ❔ IG + TikTok 17:59, sin confirmar (YouTube pasa al 2-01) |
| Earl | 19:00 | Toro mecánico | ✅ 3 redes 18:58 ([YouTube](https://youtube.com/shorts/EGZrmdv7T-M)) |
| ORYNAX | 20:30 | La servilleta | ✅ 3 redes 20:28 ([IG](https://www.instagram.com/reel/Dhi1JF6MOVh/)) |
| Earl | 21:30 | Mansión de cartón | ✅ 3 redes 21:27 ([YouTube](https://youtube.com/shorts/HQ-okTwkTe8)) |
| ORYNAX | 23:00 | Lunch bank | ❔ IG + TikTok 22:59, sin confirmar |
| Earl | 00:00 | Todo el mundo corre | ✅ 3 redes 00:00 |

### Hoy, 30-12 (a las 08:45)

| Canal | Hueco | Qué | Estado |
| --- | --- | --- | --- |
| Earl | 03:00 | Termostato de papá | ✅ IG + TikTok |
| Earl | 06:00 | ¿Dónde cenamos? | ✅ IG + TikTok |
| Earl | 09:00 | El vecino y la escalera | ⏳ IG + TikTok |
| ORYNAX | 13:00 / 15:00 / 17:00 | Pruebas (lote) | ⏳ se hacen tras las 09:01 |
| Earl | 14:00 | Rebajas (zaza) | ⏳ IG + TikTok 13:59 |
| Earl | 16:00 | «Casi lista» | ⏳ solo IG |
| Earl | 18:00 | Prueba «las amigas de tu novia» (lote) | ⏳ tras las 09:01 |
| ORYNAX | 18:00 | Hot plate / ex del aguacate (lote) | ⏳ según `_produced.json` |
| Earl | 19:00 | La ex y la catapulta | ⏳ IG + TikTok 18:57; YouTube por la API |
| ORYNAX | 20:30 | Wrong chair | ⏳ 3 redes |
| Earl | 21:30 | La cena de mamá | ⏳ IG + TikTok 21:28; YouTube por la API |
| ORYNAX | 23:00 | El club de los ex | ⏳ 3 redes |
| Earl | 00:00 | La ex le dio like (lote) | ⏳ tras las 09:01 |
