# claude · 2026-12-29 (revisión de las 08:40)

## Hecho
- Bots: todos OK en `bots/estado.json` (Estadístico 04:03 de hoy; Explorador y Analista ayer 10:49/10:55, hoy vuelven a correr hacia las 10:50). Ideas de humor y Sala de guionistas siguen en pausa a propósito desde el 21-12. Sin relanzamientos.
- Buffer de Earl leído con el conector (solo lectura, organización «My organization»): 13 posts del 28-12 enviados, ninguno en error; 7 programados para hoy.
- ORYNAX: leídos `motor/episodes/_produced.json`, `_lote.json`, `_performance.json` y las ejecuciones de GitHub (solo lectura; su Buffer no está en el conector).
- Informe de experimentos de los dos canales y cifras por red de los vídeos del 26 al 28-12 (pruebas y vídeos de verdad por separado).
- Manual de Earl: un aprendizaje nuevo (las ideas y recreaciones que da Luis multiplican YouTube por 5–10).

## Encontrado
- **Ayer salieron los 12 huecos de los dos canales.** Earl: 3 pruebas (14:00 y 16:00 solo IG, 18:00 IG + TikTok) y 3 de verdad en las 3 redes (19:00 la ex y el castillo con YouTube por la API). ORYNAX: 3 pruebas y 3 de verdad, confirmadas como `published` por `motor-auto-confirm`.
- 🎉 **YouTube de Earl despega:** «The Cookout» 10.488 visitas (187 likes), «La ex y el castillo» 6.781 en un día, «The Quarter» 4.947; el resto, ~1.000. Suscriptores de Earl: 80 (+51 en un día). El motor ya ha preparado las segundas partes para el 30-12 (NORMAS §45).
- **TikTok se recupera a medias:** las del 27-12 vuelven a 220–700 visitas en los dos canales; las del 28-12 aún marcan 0 (pocas horas, Buffer refresca una vez al día). Instagram sigue en ~1.100–2.000.
- **Earl hoy: 3 de 3 programados** (19:00 toro, IG + TikTok y YouTube por la API; 21:30 mansión de cartón, IG + TikTok y YouTube por la API; 00:00 «todo el mundo corre», 3 redes por Buffer). El 30-12 ya está programado entero (catapulta de la ex, cena de mamá, el vecino).
- ⚠️ **ORYNAX hoy: solo 1 de 3 vídeos de verdad** (20:30 la servilleta, 3 redes). **No hay episodio para las 18:00 ni para las 23:00 del 29-12**: los guiones de anoche fueron para el 30-12 (18:00 y 20:30 ya programados; 23:00 «el club de los ex» espera la voz del lote de las 09:01).
- **Hoy no hay pruebas en ninguno de los dos canales** (sin guiones de prueba para el 29-12; `PAUSA_PRUEBAS` sigue puesto en los dos).
- Experimentos: sigue ganando la entrada en plena acción (`mid_action`: Earl 1,41 con 28 vídeos; ORYNAX 1,37 con 19) y la duración larga (`xlong`: Earl 1,42, ORYNAX 1,53; ~1.450 visitas en IG). Lo peor: `object_closeup` (0,49) y el avance `teaser` (0,63). En ORYNAX la cifra sigue plana.
- Esta madrugada, en ORYNAX, fallaron 2 «Voz por adelantado» y 2 producciones del 30-12, pero se relanzaron y quedaron programadas (`solo programar` en verde).
- Subjefe (ChatGPT): sigue sin ningún informe (el Mac no corre la tarea). Nada nuevo en `guiones/propuestos/`, normal desde el 21-12.

## Propongo
- Para Luis: decidir si ORYNAX deja vacíos hoy las 18:00 y las 23:00 o si una producción los rellena.
- Para las producciones: segunda parte de «The Cookout» y más recreaciones de los vídeos que mande Luis (ya en marcha según NORMAS §45).
- «The Cookout» y «La ex y el castillo» merecen versión en ORYNAX solo si cambia la premisa (norma: nunca la misma en los dos canales).

## Problemas
- Nada roto en la nave.

## Salidas del día

### Ayer, 28-12

| Canal | Hueco | Qué | Estado |
| --- | --- | --- | --- |
| ORYNAX prueba | 13:00 | Own couch | ✓ IG + TikTok (IG 1.135) |
| Earl prueba | 14:00 | Click agree | ✓ IG (13:59) |
| ORYNAX prueba | 15:00 | Last slice | ✓ IG |
| Earl prueba | 16:00 | Dad asleep TV | ✓ IG (16:01) |
| ORYNAX prueba | 17:00 | One drop over | ✓ IG |
| Earl prueba | 18:00 | Grandma never full | ✓ IG + TikTok (17:58–17:59) |
| ORYNAX | 18:00 | Friend's job | ✓ 3 redes |
| Earl | 19:00 | La ex y el castillo | ✓ IG + TikTok (18:59–19:01); YouTube por la API (6.781) |
| ORYNAX | 20:30 | Sneaking in | ✓ 3 redes |
| Earl | 21:30 | Wrong car | ✓ 3 redes (21:28–21:30) |
| ORYNAX | 23:00 | I'm fine town | ✓ 3 redes |
| Earl | 00:00 | Called in sick | ✓ 3 redes (23:58–00:00) |

### Hoy, 29-12 (a las 08:45)

| Canal | Hueco | Qué | Estado |
| --- | --- | --- | --- |
| Pruebas (los dos) | 13:00–18:00 | — | ⏸ ninguna hoy (sin guiones; `PAUSA_PRUEBAS`) |
| ORYNAX | 18:00 | — | ❌ sin episodio |
| Earl | 19:00 | Toro mecánico | ⏳ IG + TikTok a las 18:58; YouTube por la API |
| ORYNAX | 20:30 | La servilleta | ⏳ 3 redes (YouTube por Buffer) |
| Earl | 21:30 | Mansión de cartón | ⏳ IG + TikTok a las 21:27; YouTube por la API |
| ORYNAX | 23:00 | — | ❌ sin episodio |
| Earl | 00:00 | Todo el mundo corre | ⏳ 3 redes a las 23:59 |
