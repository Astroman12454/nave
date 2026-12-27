# claude · 2026-12-27 (revisión de las 08:40)

## Hecho
- Bots: todos OK en `bots/estado.json` (Estadístico 00:47 hoy; Explorador y Analista corrieron ayer a las 09:39/09:41 y hoy aún no tocaba). Ninguno apagado ni con fallos. Sin relanzamientos.
- Buffer de Earl leído con el conector (solo lectura, organización «My organization»): 15 posts del 26-12, todos `sent`, sin errores. ORYNAX: `motor/episodes/_produced.json` (los 6 en `published` con `status_check` = sent en todas las redes).
- Experimentos de los dos canales con las cifras de esta mañana (`_performance.json` leído de GitHub, sin tocar los repos). Un aprendizaje añadido a `manuales/mayday-atlas.md` (confirma la norma §18 de Luis).
- Ideas: nada nuevo en `guiones/propuestos/` (los guiones los escribe Claude desde el 21-12).

## Encontrado
- **Ayer salieron los 12 huecos de los dos canales** (6 de Earl, 6 de ORYNAX), todos enviados. Earl: YouTube por la API (3 enlaces), IG y TikTok por Buffer. ORYNAX: 3 redes por Buffer, el tope de YouTube no saltó. El `_produced.json` de Earl aún tiene «Línea recta (parte 2)» como `scheduled` aunque Buffer ya lo dio por enviado (falta la confirmación de `auto-confirm`).
- 🔴 **El lote de hoy NO está fijado en ninguno de los dos canales.** `episodes/_lote.json` (Earl) y `motor/episodes/_lote.json` (ORYNAX) siguen con `date: 2026-12-26`. `lanzar-lote.yml` solo lanza si la fecha es la de hoy, así que a las 09:03 y 09:33 no lanzará nada. Los guiones de hoy ya están escritos (6 en Earl: midwest-goodbye, one-trip, parallel-parking, the-cookout, the-quarter, the-roommate-girlfriend; 6 en ORYNAX) y la voz de Earl se grabó por adelantado anoche (`voz.yml`, 22:30 y 22:33 UTC, verdes). Falta que una sesión de producción los apunte en el lote o los lance.
- La cola de pruebas de Earl (`episodes/cola/`) está vacía a esta hora (la tarea «Guiones de las pruebas» suele llenarla después).
- `motor-sync` de ORYNAX vuelve a estar en verde (3 ejecuciones seguidas, la última 06:43): lo del `hashtag_set` de ayer quedó resuelto.
- Experimentos Earl (retención, 25 vídeos; ruido entre 0,90 y 1,26): `xlong` 1,26 con IG mediana 1.415 visitas (los cortos 157); `mid_action` 1,25 (16 vídeos). Peores: `object_closeup` 0,51 y `teaser` 0,65 (una muestra cada uno). Pruebas: `camera: closeup` ×1,36 (n=1).
- Experimentos ORYNAX (CIFRA PLANA; ruido 0,91–1,10): `mid_action` 1,37 (10), `long` 1,22. Peor: `climax_first`/`life_story` 0,45 y `beat_pause` 0,64. En pruebas, `pop_words` ×0,12 y `action_open` ×0,30 (n=1, sin valor todavía).
- Objetivos: Earl 29 suscriptores y 63.899 visitas (63,9 %, +1.905); ORYNAX 245 suscriptores y 38.216 visitas (38,2 %, +1.391). Ánimo 😊 32,4 %.
- La cuenta de TikTok de Earl ya aparece como `@whatifearl` en los enlaces nuevos (antes `@mayday.atlas`).
- Subjefe (ChatGPT): sigue sin ningún informe.

## Propongo
- **Para Luis, ya:** fijar el lote de hoy (o abrir una sesión de producción) antes de que las producciones lleguen tarde; si no, hoy no sale ningún vídeo de verdad.
- Repetir los vídeos de 40–60 s y la apertura en plena acción (ya son norma); dejar de probar `object_closeup` y el avance `teaser`.
- Para rehacer en YouTube: ninguna prueba destaca con claridad hoy.

## Problemas
- Nada roto en la nave. En los canales (solo lectura): lote del 27-12 sin fijar en los dos.

## Salidas del día (26-12, comprobado a las 08:50)

| Canal | Hueco | Qué | Estado |
| --- | --- | --- | --- |
| ORYNAX prueba | 13:00 | Villano de dos pies | ✓ IG + TikTok enviados ([IG](https://www.instagram.com/reel/DhaTER_Oci6/)) |
| Earl prueba | 14:00 | ¿Qué día es? | ✓ IG + TikTok enviados 13:58–13:59 ([IG](https://www.instagram.com/reel/DhaZ7zusyQY/)) |
| ORYNAX prueba | 15:00 | A prueba de mapaches | ✓ IG + TikTok enviados ([IG](https://www.instagram.com/reel/Dhag1SeCMYA/)) |
| Earl prueba | 16:00 | Sin ticket | ✓ IG + TikTok enviados 15:59 ([IG](https://www.instagram.com/reel/DhanwIjhSn_/)) |
| ORYNAX prueba | 17:00 | Mapache de oficina | ✓ IG + TikTok enviados ([IG](https://www.instagram.com/reel/DhauiDsugSP/)) |
| Earl prueba | 18:00 | Otra vez quince | ✓ IG + TikTok enviados 17:59 ([IG](https://www.instagram.com/reel/Dha1dqHN-TB/)) |
| ORYNAX | 18:00 | Navidad en la basura | ✓ 3 redes ([YouTube](https://www.youtube.com/shorts/plCqvPypuXg)) |
| Earl | 19:00 | Línea recta (parte 2) | ✓ YouTube por API 18:58 · IG + TikTok 19:09–19:13 ([IG](https://www.instagram.com/reel/Dha92ELBC0J/)) |
| ORYNAX | 20:30 | Perro del refugio | ✓ 3 redes ([YouTube](https://www.youtube.com/shorts/T95opEu77cU)) |
| Earl | 21:30 | La caja de la otra madre (parte 2) | ✓ 3 redes ([YouTube](https://youtube.com/shorts/G-UA7mfZqU0)) |
| ORYNAX | 23:00 | Algodón de azúcar | ✓ 3 redes ([IG](https://www.instagram.com/reel/DhbXu-HsU0f/)) |
| Earl | 00:00 | El carrito abandonado | ✓ 3 redes ([YouTube](https://youtube.com/shorts/WjJ4M3IfXig)) |
