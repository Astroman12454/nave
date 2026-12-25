# claude · 2026-12-25 (revisión de las 13:40)

## Hecho
- Bots: todos OK en `bots/estado.json` (Explorador 10:00 y Analista 10:02 de hoy, Estadístico 01:23; ninguno apagado ni con fallos). Sin relanzamientos.
- Buffer de Earl leído con el conector (solo lectura, organización «My organization»). ORYNAX: registros de sus flujos de producción de hoy.
- **Manuales al día con la norma de Luis del 25-12 (NORMAS.md §18 del motor: 40–60 s, premisa reconocible, motivo para comentar).** Los aprendizajes
  míos del 16-12 («no pasar de ~32 s») seguían en `manuales/mayday-atlas.md` y `manuales/orynax.md`, y el Analista los repetía en cada informe
  («el manual advierte» contra los virales de 61 s). Los marco como superados (no borro nada) y añado a ORYNAX la línea de la norma nueva.
  `bots/ideas_humor.py` pedía «15 a 45 s»: ahora 40–60 s (el bot está en pausa, pero así no vuelve con lo viejo). `pytest`: 19 OK.
- Experimentos de los dos canales: siguen en **CIFRA PLANA** y casi todo con n=1. No añado aprendizajes.

## Encontrado
- **Los 12 huecos de hoy están programados** (6 por canal), pero las dos producciones del lote tropezaron esta mañana:
  - **Earl:** los 6 `auto-produce` acabaron en fallo: **Buffer devolvió HTTP 401** (token caducado) al publicar IG y TikTok (08:39–09:06 UTC). YouTube
    sí salió por la API directa (19:00 [Xr9F8OFGCNY](https://youtube.com/shorts/Xr9F8OFGCNY), 21:30 [djQsS0ZVHj8](https://youtube.com/shorts/djQsS0ZVHj8),
    00:00 [h1b0qwOxzKk](https://youtube.com/shorts/h1b0qwOxzKk)). Después alguien reconectó Buffer (comprobación de conexión verde a las 11:19) y
    los 12 posts de IG/TikTok se crearon entre las 10:10 y las 11:06; ahora están en `scheduled`. El paso «Apuntar en _produced.json» también falló en los 6.
  - **ORYNAX:** las 6 primeras producciones fallaron en las pruebas del motor (test del foco de las pruebas que dependía de los datos del día; arreglado
    en el motor a las 13:09, `cfbce3b`). Se relanzaron solo para publicar y las 6 publicaron OK (YouTube en las 3 de verdad); 2 fallaron solo al registrar.
- ⚠️ **Riesgo de tope de YouTube en ORYNAX esta noche:** ayer su 18:00 salió a las 23:41, así que a las 20:30 y 23:00 de hoy hay 3 Shorts de Buffer en las
  24 h anteriores. El publicador dijo «youtube OK» (debería haber movido la hora con `youtube_slot`), pero conviene mirarlo mañana.
- Analista de hoy: el viral nº 1 (1,1 M, 61 s, «What if nobody knows what you're building?») encaja con la §18 (contador de días, contraste de esfuerzos).
- Subjefe (ChatGPT): sigue sin ningún informe (nunca ha dejado uno).

## Propongo
- Para Luis: el token de Buffer de Earl caducó esta mañana; ya funciona, pero si vuelve a pasar en el lote de las 09:03 se pierde IG/TikTok. Vigilar.
- Siguen en pie: registrar en `_produced.json` lo del 23–25-12 (hoy tampoco se apuntó nada) y API de YouTube para ORYNAX.
- Aprendizaje candidato (una muestra, no aplicado): contador de días en pantalla («DAY 1 → DAY 180») para una espiral larga de Earl de 40–60 s.

## Problemas
- Nada roto en la nave. En los canales (solo lectura): fallo de Buffer 401 en Earl esta mañana (ya resuelto), registro en `_produced.json` sin hacer y posible tope de YouTube en ORYNAX.

## Salidas del día (25-12, comprobado a las 13:50)

| Canal | Hueco | Qué | Estado |
| --- | --- | --- | --- |
| Earl | 00:00 (del 24) | Cinco minutos | ✓ enviado en las 3 redes (00:03–00:08) |
| ORYNAX prueba | 13:00 | Su propio regalo (`own-gift`) | Publicado en Buffer IG + TikTok (envío de las 13:00 sin confirmar: Buffer de ORYNAX no está en el conector) |
| Earl prueba | 14:00 | Un tornillo de más (`one-screw`) | programado IG + TikTok |
| ORYNAX prueba | 15:00 | Empujar/tirar (`push-pull`) | programado IG + TikTok |
| Earl prueba | 16:00 | «Love you, boss» | programado IG + TikTok |
| ORYNAX prueba | 17:00 | Más picante (`make-it-spicy`) | programado IG + TikTok |
| Earl prueba | 18:00 | Sujetar la puerta | programado IG + TikTok |
| ORYNAX | 18:00 | Nombre del vecino | programado 3 redes |
| Earl | 19:00 | Tele de la abuela | IG + TikTok programados · YouTube por API ([Short](https://youtube.com/shorts/Xr9F8OFGCNY)) |
| ORYNAX | 20:30 | Gato en la Luna | programado 3 redes (⚠️ tope de YouTube) |
| Earl | 21:30 | «Just nod» | IG + TikTok programados · YouTube por API ([Short](https://youtube.com/shorts/djQsS0ZVHj8)) |
| ORYNAX | 23:00 | Medio kilo de más | programado 3 redes (⚠️ tope de YouTube) |
| Earl | 00:00 | Autoservicio sin coche | IG + TikTok programados · YouTube por API ([Short](https://youtube.com/shorts/h1b0qwOxzKk)) |
