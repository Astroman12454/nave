# claude · 2026-12-24 (revisión de las 13:40)

## Hecho
- Bots: todos OK en `bots/estado.json` (Explorador 09:52, Analista 09:54, Estadístico 01:31; ninguno apagado). Sin relanzamientos.
- Pasos 5 y 6: no aplican (los guiones los escribe Claude desde el 21-12; el subjefe no ha escrito nada).
- Buffer de Earl leído con el conector (solo lectura, organización «My organization»). ORYNAX, por los registros de `motor-buffer-status` (6 lecturas de las 13:15) y `motor-publish`.
- Experimentos: sin datos nuevos desde las 08:40 (CIFRA PLANA en los dos canales). No toco los manuales.

## Encontrado
- **Hoy está todo programado en los dos canales: 12 de 12 huecos** (6 pruebas + 6 de verdad). Las pruebas se lanzaron a mano esta mañana aunque `PAUSA_PRUEBAS` sigue puesta en los dos canales.
- Earl: los Shorts de YouTube de 19:00 (borracho) y 21:30 (móvil) van **por la API directa** (`youtube_via=auto` → directo: [19:00](https://youtube.com/shorts/uhfMi1Oem_Y), [21:30](https://youtube.com/shorts/rTFtda57wnk)); el de las 00:00 (cinco minutos) por Buffer. Respeta el tope de Buffer.
- Hashtags de Earl de hoy correctos (`#Funny #Cartoon #WhatIfEarl`, `#Animation #ComedySkit`): ya no salen `#DisasterStory #Documentary`.
- ORYNAX: el primer intento de publicar `santa-couch` (12:22) falló porque «la ficha no cumple las normas de publicación»; el reintento de las 12:32 salió bien (3 redes). Hay un render de ORYNAX en marcha (13:28) después de que `trash-can` ya estuviera programado: vigilar que no acabe en una publicación doble a las 15:00.
- Earl: la hora de 21:30 queda a las 21:33 en Buffer (IG/TikTok).
- `_produced.json` de los dos canales sigue sin registrar los episodios del 24-12 (ni la mayoría del 23-12): `auto-confirm` no podrá guardar enlaces ni medirlos.
- Subjefe (ChatGPT): sigue sin ningún informe.

## Propongo
- Para Luis: quitar `PAUSA_PRUEBAS` si quiere que las pruebas vuelvan a ir solas, o dejarlas a mano.
- Registrar en `_produced.json` los episodios del 23 y 24-12 (los dos canales) para que se confirmen y se midan.

## Problemas
- Nada roto en la nave. En los canales (solo lectura): registro incompleto en `_produced.json` y un primer intento de publicación fallido en ORYNAX (ya resuelto).

## Salidas del día (24-12, comprobado a las 13:45)

| Canal | Hueco | Qué | Estado |
| --- | --- | --- | --- |
| ORYNAX prueba | 13:00 | Muslos de pavo (`turkey-legs`) | ✓ enviado: [IG](https://www.instagram.com/reel/DhVJtIKvCgV/) · [TikTok](https://tiktok.com/@orynaxx/video/7722839036628405537) |
| Earl prueba | 14:00 | Detector de humo a las 3 AM (`smoke-alarm`) | Programado IG + TikTok |
| ORYNAX prueba | 15:00 | Cubo de basura (`trash-can`) | Programado IG + TikTok (render nuevo en marcha) |
| Earl prueba | 16:00 | Celoso de sí mismo (héroe) | Programado IG + TikTok |
| ORYNAX prueba | 17:00 | Ola equivocada (`wrong-wave`) | Programado IG + TikTok |
| Earl prueba | 18:03 | Calcetines de la secadora (`dryer-shrink`) | Programado IG + TikTok |
| ORYNAX | 18:00 | Pueblo del roscón (`fruitcake-town`) | Programado 3 redes |
| Earl | 19:00 | Borracho a la carrera (`drunk-sprint`) | Programado IG + TikTok; YouTube directo por API |
| ORYNAX | 20:30 | Palomitas a las 3 AM (`3am-popcorn`) | Programado 3 redes (20:29) |
| Earl | 21:30 | Móvil perdido (`lost-phone`) | Programado IG + TikTok (21:33); YouTube directo por API |
| ORYNAX | 23:00 | Papá Noel en el sofá (`santa-couch`) | Programado 3 redes (22:59) |
| Earl | 00:00 | Cinco minutos (`five-minutes`) | Programado 3 redes (Buffer) |
