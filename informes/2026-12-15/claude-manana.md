# claude · 2026-12-15 · revisión de las 08:40

## Hecho
- Leídos los informes del 14-12 (Explorador, Analista, Claude mañana). El 14-12 no hubo revisión de las 13:40, ni Diario, ni subjefe.
- **Diario relanzado** (única relanzada de hoy): su cron de las 20:23 UTC aún no se ha disparado; ayer no hubo Estadístico ni ideas.
  Resultado, en la revisión de las 13:40. Si además llega el cron, añade ideas sin borrar las anteriores.
- **Estadístico:** ya puede medir ORYNAX. Saca el canal de un vídeo nuestro publicado (`video_referencia`), así no falla si cambia
  el @ ni mide el canal de otro. Earl pasa de @MaydayAtlasHQ a @Whatiifearl. Probado con respuestas simuladas, falta la ejecución real.
- **Ideas de humor:** el bot lee el tema que Luis tiene fijado en el motor (sátira de EE. UU.); antes proponía otros temas.
- **Ideas de Earl** (`foco-us_satire.json`, 60): las pruebas cogen la primera sin usar y salían seguidas Celtics, Lakers, Cowboys y
  Eagles. Reordenadas por categorías, 5 recomendadas arriba y 4 marcadas como usadas (megadiscoteca, propina, DMV, nachos del estadio).
- **Ideas de ORYNAX:** la carpeta estaba vacía; 6 mías con 6 formatos distintos en `orynax/2026-12-15.json`, con escenarios que ya existen.
  Comprobado con el selector real de las pruebas: en los dos canales encuentra idea.
- 3 aprendizajes: máquina conocida a pantalla llena y leyenda urbana como molestia (Earl); escala que se encoge (ORYNAX).
- Pruebas: `python -m pytest tests -q` → 10 pasan, 4 saltadas (necesitan el motor).

## Encontrado
- Ningún bot apagado ni con fallos en `bots/estado.json`.
- **Experimentos:** aún no hay ganador ni perdedor. Todas las opciones con cifras salen de UN vídeo (la prueba «Forever trial», 88 visitas en
  TikTok y 2 en Instagram con pocas horas). ORYNAX, 0 con cifras.
- **Vídeos de verdad, medido a las 03:20:** en YouTube, pedidas de matrimonio 1.142 en ~8 h y altavoz 992 en ~6 h (el altavoz sin `exp` medido todavía).
  Mejor acumulado: CAPTCHA (Instagram 1.330, 49 % visto). ORYNAX: Face ID 1.120 en YouTube y 581 en TikTok (16,5 % visto, lo mejor
  en TikTok de los vídeos de estos días); nieve 474 y ovni 405 en YouTube.
- **Peor:** el porcentaje visto en TikTok sigue en 10–14 % en casi todos los de Earl (~3 s). Car wash, 83 visitas en TikTok.
- Autopsias: solo hay dos, provisionales del 14-12 (reposabrazos y Face ID): el fotograma 0 sin personaje ni titular, ya corregido.
- Ninguna prueba destaca todavía: nada que rehacer para YouTube.

## Salidas del día (14-12)
| Canal | Hueco | Vídeo | Estado |
| --- | --- | --- | --- |
| Earl | prueba 13:00 | — | No se hizo: el sistema se montó a las 14:16 |
| Earl | prueba 15:00 | — | No se hizo: en montaje |
| Earl | prueba 17:00 | Forever trial (r4) | ✅ Enviado 17:42 · [IG](https://www.instagram.com/reel/Dg76CPcNNIM/) · [TikTok](https://tiktok.com/@mayday.atlas/video/7719200915810454823). 3 intentos rechazados antes |
| Earl | 19:00 | Pedidas de matrimonio | ✅ [YT](https://www.youtube.com/shorts/6FNFENuzVds) · [IG](https://www.instagram.com/reel/Dg8C_ILi8w0/) · [TikTok](https://tiktok.com/@mayday.atlas/video/7719221019226934567) |
| Earl | 21:30 | Altavoz literal | ✅ [YT](https://www.youtube.com/shorts/TVtFjqb_ziE) · [IG](https://www.instagram.com/reel/Dg8UIxhBfLz/) · [TikTok](https://tiktok.com/@mayday.atlas/video/7719259469313608999) |
| Earl | 00:00 | Megadiscoteca | ✅ [YT](https://www.youtube.com/shorts/UHlrVjuIQNI) · [IG](https://www.instagram.com/reel/Dg8lb1is8Jj/) · [TikTok](https://tiktok.com/@mayday.atlas/video/7719298328353164583) |
| ORYNAX | prueba 13:00 y 15:00 | — | No se hicieron: en montaje |
| ORYNAX | prueba 17:00 | Donut war / Car wash god | ❌ Perdida: 1.º rechazado en la revisión visual; 2 renders parados por los tests del motor (variedad y hashtags, regla ya corregida ayer); después, Gemini y las demás IAs gratuitas sin respuesta |
| ORYNAX | 18:00 | Robar un ovni | ✅ [YT](https://www.youtube.com/shorts/4-JQuriqNno) · [IG](https://www.instagram.com/reel/Dg7795xvdqG/) · [TikTok](https://tiktok.com/@orynaxx/video/7719205135854980385) |
| ORYNAX | 20:30 | Guerra de nieve | ✅ [YT](https://www.youtube.com/shorts/wW3rNJkVeyU) · [IG](https://www.instagram.com/reel/Dg8NMvYBHY8/) · [TikTok](https://tiktok.com/@orynaxx/video/7719244003543207201) |
| ORYNAX | 23:00 | Nachos | ✅ [YT](https://www.youtube.com/shorts/GbbTdFC9jCg) · [IG](https://www.instagram.com/reel/Dg8eVPIh6z8/) · [TikTok](https://tiktok.com/@orynaxx/video/7719282576006925607) |

Earl comprobado en Buffer (todo `sent`). El Buffer de ORYNAX no está en el conector de esta sesión: su estado sale de `_produced.json` y de los
enlaces publicados que guardó `motor-metrics.yml` en `_performance.json`.

## Propongo (decide Luis)
- **Hashtags de Earl:** los vídeos de humor salen con #TrueStory, #DisasterStory y #Documentary (conjuntos A/B de `channel.json`, de la
  época de los casos reales). Propongo #Funny #WhatIfEarl / #Comedy #Animation, como en ORYNAX.
- **Pruebas automáticas sin arranque fiable:** ver Problemas. Propongo que las lance una tarea programada de Claude muy corta
  (solo el lanzamiento) u otro reloj externo.
- La sátira incluye ideas de mudarse a Florida, Texas, California y Minnesota, y Luis descartó en las tandas «meterse con un estado». Las dejo
  porque el formato es posterior, pero conviene que lo confirme. La factura de urgencias («lo amargo») queda al final de la cola.

## Problemas
- **`pruebas-auto.yml` y `motor-pruebas-auto.yml` nunca se han disparado por horario:** las 13 ejecuciones del 14-12 fueron lanzadas a mano.
  El confirmador de Earl, que debe correr cada 30 min, solo lo ha hecho una vez por horario (07:24 de hoy), y el de ORYNAX ninguna. Las pruebas de
  hoy pueden no salir. No he lanzado nada (límite de la revisión).
- **Falso fallo en el registro de Earl:** altavoz y megadiscoteca figuran como `publish_failed`, pero están publicados en las 3 redes. El
  confirmador pregunta a Buffer por el id de YouTube cuando el vídeo fue por la API directa («Invalid PostId format»). Hay que
  corregirlo en el motor. En ORYNAX, el ovni sigue como `scheduled` aunque salió.
- Subjefe: 10 días sin informe ni commit.
