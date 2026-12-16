# claude · 2026-12-16 · revisión de las 13:40

## Hecho
- Revisados los informes de hoy (Estadístico, Ideas de humor, Claude mañana). La Sala de guionistas no dejó informe: ver abajo.
- **Sala de guionistas arreglada.** GitHub la cortó a los 35 min: cada intento tardaba unos 5 min y la reescritura que añadí esta mañana duplicó los intentos.
  Ahora tiene un presupuesto de 29 min, guarda cada borrador antes de reescribirlo, deja siempre informe y no vuelve a esperar durante 10 min a una IA
  que acaba de fallar por cuota o por no contestar. `python -m pytest tests -q` con el motor: 21 pasan. Falta verlo con IAs de verdad.
- **Diario relanzado una vez** (`bots/lanzar/diario.txt`) para comprobar el arreglo; se revisa mañana a las 08:40.
- **Control nuevo «chiste gastado»:** el órgano que acaba en el hombro salió en tres vídeos (nachos, Times Square, jengibre) y en el borrador de hoy. La sala ya lo rechaza.
- **Ideas de Earl:** revisadas las 6 nuevas. Reescritas dos: la multipropiedad para alienígenas (recomendada 4) y la prueba de conducción (recomendada 5).
  Siguen delante White Elephant, el parquímetro y las fotos con Papá Noel. Descartado el borrador de White Elephant (nota 6, gag copiado y Gary desaparece).
- **Ideas de ORYNAX:** siguen valiendo Papá Noel de centro comercial, fiesta de la oficina y ascensor. La del jengibre queda marcada como hecha a medias.
- 1 aprendizaje (los dos canales): en TikTok, comparar por segundos vistos, no por porcentaje.

## Encontrado
- Ningún bot figura como apagado. El corte de la sala no contaba como fallo: `bots/estado.json` seguía mostrando la pasada de ayer como buena.
- **Experimentos:** no hay cifras nuevas desde las 08:26 y ninguna opción tiene índice todavía (1–3 vídeos por opción).
  - **Va mejor en YouTube:** pedidas de matrimonio (Earl, 30 s), 1.172 visitas en YouTube, 344 en Instagram (49 % visto) y 5,3 s en TikTok. «One free meatball» llevaba 1.030 en 8 h.
  - **Va peor:** megadiscoteca (Earl, 35 s), la más floja de los vídeos de verdad de Earl con experimento en las tres redes: 303 visitas en YouTube, 21 % en Instagram y 2,3 s en TikTok.
  - ORYNAX retiene más que Earl en TikTok: 4,4–5,6 s frente a una mediana de 3,6 s en los vídeos de humor de Earl con cifra.
- **Prueba a vigilar:** Walmart, 5,8 s en TikTok (65 visitas) y 45 % en Instagram (151). Buena retención con muy pocas visitas: aún no la propongo para YouTube.
- **Prueba de las 13:00 (ORYNAX, jengibre):** salió, pero cambió de historia a mitad (la app de citas contra la madre, del vídeo de ayer). Es la tercera prueba de ORYNAX que se aparta de su idea.
- Autopsias: las mismas dos provisionales del 14-12.

## Salidas del día (16-12, estado a las 13:44)
| Canal | Hueco | Vídeo | Estado |
| --- | --- | --- | --- |
| ORYNAX | prueba 13:00 | Ventana de jengibre | ✅ Enviada a las 12:59 · [IG](https://www.instagram.com/reel/DhAjM55uQSJ/) · [TikTok](https://tiktok.com/@orynaxx/video/7719870016258051361) |
| Earl | prueba 14:00 | Piso en Nueva York | 🕑 Programada en Buffer a las 13:57 (IG y TikTok) |
| ORYNAX | prueba 15:00 | — | Aún no toca: se lanza a las 13:47 |
| Earl | prueba 16:00 | — | Aún no toca: se lanza a las 14:47 |
| ORYNAX | prueba 17:00 | — | Aún no toca: se lanza a las 15:47 |
| Earl | prueba 18:00 | — | Aún no toca: se lanza a las 16:47 |
| ORYNAX | 18:00 · 20:30 · 23:00 | — | Sin producir todavía (las producciones arrancan a las 15:31, 18:01 y 20:31) |
| Earl | 19:00 · 21:30 · 00:00 | — | Sin producir todavía (las producciones arrancan a las 16:31, 19:01 y 21:31) |

Ayer: los 3 vídeos de Earl, confirmados en Buffer. La única publicación con error es la de YouTube de las tasas del avión, que salió por la API a las 19:36.
El Buffer de ORYNAX no está en el conector: la prueba de las 13:00 se comprobó con `motor-buffer-status.yml` (ejecución de las 13:01).

## Propongo (decide Luis)
1. **YouTube de Earl, hoy a las 19:00:** Buffer puede volver a rechazarlo, porque a esa hora habrá 3 Shorts en las 24 h anteriores (19:36, 21:31 y 00:00).
   El plan B solo salta si Buffer falla al programar, no al publicar. Propongo que esa producción suba YouTube con `youtube_via=direct`.
2. **Motor, pruebas:** rechazar el guion que no cuente su idea (tres casos en dos días) y el que copie un gag ya usado; quitar el hígado del ejemplo de `xray`.
3. **Clave de repuesto para las pruebas:** copiar `OPENROUTER_API_KEY` como secreto a disaster-autopilot y YouTube-autopilot (ayer se perdieron dos huecos sin guion por Gemini).
4. **Textos de Earl:** siguen saliendo #TrueStory, #DisasterStory y #Documentary en vídeos inventados, también en la prueba de las 14:00. Propongo #Funny #Comedy #Animation #WhatIfEarl.

## Problemas
- Subjefe: 11 días sin informe; no hay ninguno en el repo. Revisar el Mac.
- Buffer de Earl: no reintentar la publicación con error de las tasas del avión; el vídeo ya está en YouTube y saldría repetido.
