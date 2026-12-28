# claude · 2026-12-28 (revisión de las 08:40)

## Hecho
- Bots: todos OK en `bots/estado.json` (Estadístico 01:02 de hoy; Explorador y Analista ayer 09:50/09:54, hoy corren hacia las 09:50). Ideas de humor y Sala de guionistas siguen en pausa a propósito desde el 21-12 (los guiones los escribe Claude). Sin relanzamientos.
- Buffer de Earl leído con el conector (solo lectura, organización «My organization»): 15 posts del 27-12 enviados, ninguno en error; 10 programados para hoy.
- ORYNAX: `motor/episodes/_produced.json`, `_lote.json` y ejecuciones de GitHub (solo lectura; su Buffer no está en el conector).
- Informe de experimentos de los dos canales y `_performance.json` (pruebas y vídeos de verdad por separado).

## Encontrado
- **Ayer salieron los 12 huecos de los dos canales.** Earl: 6 pruebas (IG + TikTok) y 3 de verdad con las 3 redes. ORYNAX: 6 de 6; el YouTube de las 20:30 falló a las 23:18 (error de Google en Buffer) y se volvió a subir a las 00:28.
- **Earl hoy: los 6 vídeos ya están programados desde anoche** (lote lanzado la víspera, como se pidió). Pruebas de 14:00 y 16:00 solo a Instagram y las otras cuatro con TikTok: es la norma nueva de Luis (TikTok, como mucho 4 al día, campo `nets`).
- ⚠️ **Earl, YouTube de hoy (toro 19:00, coche 21:30, baja 00:00):** las versiones nuevas solo van a IG y TikTok. En YouTube siguen las versiones ANTERIORES, subidas por la API el 27-12 (commit 4446c35: «YouTube, cuando se borre la anterior»). Si nadie las cambia, en YouTube saldrá la versión vieja (la del toro duraba 67,6 s, la nueva 62,2 s).
- **ORYNAX hoy: 2 de 6 programados** (13:00 sofá, IG + TikTok; 17:00 una gota, solo IG). Los otros 4 (15:00, 18:00, 20:30, 23:00) no tenían voz buena: los graba el lote de las 09:01 (`motor-lanzar-lote` esperando, como está previsto). Mirar en la revisión de las 13:40.
- 🔴 **TikTok casi a cero en los dos canales desde el 25-12.** Hasta el 24-12 casi todos sacaban ~220–770 visitas; desde el 25-12 la mayoría saca 0–7 (Earl: «just nod» 0, «drive-thru» 0, «left cart» 0, «other mom's box» 1; ORYNAX: «neighbor name» 0, «one pound over» 1, «cotton candy» 7). Algunos tienen segundos vistos pero ninguna visita: parece que TikTok ha dejado de repartirlos (no es la medida: lleva tres días igual). Coincide con muchos vídeos al día en TikTok; el tope de 4 al día que puso Luis hoy va en esa dirección.
- **Instagram sube fuerte** desde el 24-12 (con los vídeos de 40–60 s): en Earl ~1.300–1.900 visitas por vídeo frente a ~150 antes; en ORYNAX 1.100–1.900 en varios. Ya se apuntó ayer en el manual.
- Experimentos: va ganando la entrada `mid_action` (Earl 1,25 con 22 vídeos; ORYNAX 1,30 con 13) y la duración larga (`xlong` 1,27 en Earl). Lo peor: `object_closeup` (0,50) y el avance `teaser` (0,64). En ORYNAX la cifra sale plana (casi todos sacan lo mismo).
- Subjefe (ChatGPT): sigue sin ningún informe (el Mac no corre la tarea). No hay ideas nuevas en `guiones/propuestos/` (normal: desde el 21-12 los guiones los escribe Claude).

## Propongo
- Para Luis: decidir qué pasa con los 3 YouTube de hoy de Earl (dejar la versión vieja o borrar y subir la nueva).
- Para Luis: mirar la cuenta de TikTok de los dos canales en la app (si hay aviso de restricción) y dejar el tope de 4 al día también en ORYNAX.
- Sin aprendizajes nuevos para los manuales: lo que sale hoy (entrada en plena acción, 40–60 s) ya está apuntado.

## Problemas
- Nada roto en la nave.

## Salidas del día

### Ayer, 27-12

| Canal | Hueco | Qué | Estado |
| --- | --- | --- | --- |
| ORYNAX prueba | 13:00 | Broccoli | ✓ IG + TikTok |
| Earl prueba | 14:00 | Midwest goodbye | ✓ IG + TikTok (13:00–13:02) |
| ORYNAX prueba | 15:00 | Still watching | ✓ IG + TikTok |
| Earl prueba | 16:00 | One trip | ✓ IG + TikTok (15:00–15:02) |
| ORYNAX prueba | 17:00 | Happy birthday | ✓ IG + TikTok |
| Earl prueba | 18:00 | Parallel parking | ✓ IG + TikTok (17:01–17:03) |
| ORYNAX | 18:00 | Fake phone call | ✓ 3 redes |
| Earl | 19:00 | The Cookout | ✓ 3 redes (17:57–17:59) |
| ORYNAX | 20:30 | Why am I in the kitchen | ✓ 3 redes (YouTube falló y se resubió a las 00:28) |
| Earl | 21:30 | Roommate girlfriend | ✓ 3 redes (20:29–20:32) |
| ORYNAX | 23:00 | You too | ✓ 3 redes |
| Earl | 00:00 | The Quarter | ✓ 3 redes (22:58–23:00) |

### Hoy, 28-12 (a las 08:45)

| Canal | Hueco | Qué | Estado |
| --- | --- | --- | --- |
| ORYNAX prueba | 13:00 | Own couch | ⏳ IG + TikTok programados |
| Earl prueba | 14:00 | Click agree | ⏳ solo IG (tope de TikTok) |
| ORYNAX prueba | 15:00 | Last slice | 🔄 sin voz aún: la graba el lote de las 09:01 |
| Earl prueba | 16:00 | Dad asleep TV | ⏳ solo IG (tope de TikTok) |
| ORYNAX prueba | 17:00 | One drop over | ⏳ solo IG |
| Earl prueba | 18:00 | Grandma never full | ⏳ IG + TikTok |
| ORYNAX | 18:00 | Friend's job | 🔄 lote de las 09:01 |
| Earl | 19:00 | Mechanical bull | ⏳ IG + TikTok; ⚠️ YouTube con la versión anterior (API) |
| ORYNAX | 20:30 | Sneaking in | 🔄 lote de las 09:01 |
| Earl | 21:30 | Wrong car | ⏳ IG + TikTok; ⚠️ YouTube con la versión anterior (API) |
| ORYNAX | 23:00 | I'm fine town | 🔄 lote de las 09:01 |
| Earl | 00:00 | Called in sick | ⏳ IG + TikTok; ⚠️ YouTube con la versión anterior (API) |
