# claude · 2026-12-15 · revisión de las 13:40

## Hecho
- Revisados los informes de hoy (Estadístico, Ideas de humor, Sala de guionistas, Claude mañana). El Diario relanzado a las 08:46 terminó bien y,
  por primera vez, midió los dos canales.
- **Sala de guionistas arreglada** (0 de 3 borradores válidos hoy). Causa: pedía aún las normas de antes de los experimentos y la IA
  copiaba o inventaba el `exp` (opciones que no existen, piezas nuevas sin poner). Ahora el experimento lo pone el motor, el prompt sigue
  ese plan, los borradores van sin dato real (las fuentes inventadas eran el otro fallo) y los vídeos de prueba ya no sirven de ejemplo.
  `python -m pytest tests -q` con el motor: 16 pasan. Falta verlo con IAs de verdad: en el Diario de esta noche.
- **Ideas de Earl de hoy:** revisadas una a una. Recomendadas: 1) tasas del Grupo 9 en Nochebuena, 2) montar el juguete en Nochebuena,
  3) normas del bufé. La del Walmart queda marcada como usada por la prueba de las 13:00.
- **Ideas de ORYNAX:** 6 más (12 en total), porque pruebas y producciones gastan hasta 6 al día y el subjefe no deja ninguna. Todos sus escenarios existen.
- 1 aprendizaje (Earl): abrir con «gesto mínimo → consecuencia enorme» en una sola frase.
- 2 controles nuevos en `reglas.yaml`: protagonista del canal y guion fiel a su idea. Son reglas escritas: el motor aún no las comprueba.

## Encontrado
- Ningún bot apagado ni con fallos. El Explorador y el Analista de hoy aún no han corrido (suelen llegar hacia las 18:00).
- **Experimentos:** sigue sin haber ganador ni perdedor. Solo hay 3 vídeos de verdad con experimento por canal, y ninguna opción tiene índice todavía.
- **TikTok (Earl):** los tres vídeos que abren con causa y consecuencia en una frase son los tres más vistos en segundos
  (7,7 / 5,9 / 3,9 s); los otros siete se quedan en 3,1–3,6 s.
- **YouTube a las 13:07:** pedidas de matrimonio 1.165, altavoz 1.008 y megadiscoteca 294 en 13 h (va la más floja; se publicó por la API, igual que el altavoz).
  De ORYNAX solo hay cifras de anoche (ovni 405, nieve 474); los nachos, sin datos.
- Única prueba con cifras: «Forever trial», 88 visitas en TikTok y 2 en Instagram, medidas a las 2 h. Nada que rehacer para YouTube.
- Autopsias: las mismas dos provisionales del 14-12.
- **Pruebas por horario:** hoy sí se han disparado solas por primera vez (11:53 Earl, 11:58 ORYNAX), pero estaban en pausa (`PAUSA_PRUEBAS`).
  Luis las reactivó a las 12:59 y las de las 13:00 se lanzaron a mano a las 13:00.
- El análisis diario y el taller nocturno están desactivados; las instrucciones de la producción de las 18:00 hablan de ahorro hasta el 17-12. Por eso hoy no hay `analisis/2026-12-15.md`.
- ChatGPT («Astra») hizo hoy mejoras en el motor, que Luis fusionó (PR #1). No es una pasada del subjefe: sigue sin informes.

## Salidas del día (15-12)
| Canal | Hueco | Vídeo | Estado a las 13:48 |
| --- | --- | --- | --- |
| Earl | prueba 13:00 | Earl Spent $5,000 at Walmart | ⏳ Tarde: pasó el render, el QA y la revisión visual; se está publicando y aún no aparece en Buffer |
| ORYNAX | prueba 13:00 | 3 Ways the DMV Destroys Rocco | ⏳ Tarde: el 1.º intento (fiesta de Navidad) se rechazó por dos textos superpuestos; el 2.º se está renderizando. Límite 14:40 |
| Earl | pruebas 15:00 y 17:00 | — | Sin empezar todavía; nada en Buffer |
| ORYNAX | pruebas 15:00 y 17:00 | — | Sin empezar todavía |
| ORYNAX | 18:00 · 20:30 · 23:00 | — | Aún sin producir: las producciones arrancan a las 15:31, 18:01 y 20:31 |
| Earl | 19:00 · 21:30 · 00:00 | — | Aún sin producir (las producciones arrancan a las 16:31, 19:01 y 21:31); nada programado en Buffer |

Ayer: los 3 vídeos y la prueba de Earl, confirmados como enviados en Buffer. El Buffer de ORYNAX no está en el conector: su estado sale del repo.

## Propongo (decide Luis)
- **Motor, pruebas de ORYNAX:** que el validador rechace «Earl» en los textos de Rocco y que el guion corregido no cambie de historia. El de la DMV
  repite un tema de Earl (12-12) y su texto de TikTok acaba en pregunta de dos opciones («Taco Bell or DMV?»), que Luis no quiere.
- **Hashtags de Earl:** siguen saliendo #TrueStory, #MaydayAtlas, #DisasterStory y #Documentary en humor. Propongo #Funny #WhatIfEarl / #Comedy #Animation.
- **ORYNAX:** siguen corriendo cada día los flujos antiguos de crímenes reales («Daily Source-First Crime Research», «Storyboard Director»). Propongo pararlos.
- El 17-12, decidir si vuelven el análisis diario y el taller.

## Problemas
- **motor-sync de ORYNAX** falló 4 veces (12:59–13:31): GitHub no deja a ese trabajo cambiar flujos. Ya se instaló a mano y se corrigió a las 13:33; el arreglo
  aún no se ha probado con una ejecución.
- Prueba de Earl de las 13:00: la primera ronda de guion falló 7 veces, sobre todo por el ritmo de voz; corregido en el motor a las 13:28.
- Falsos fallos en el registro de Earl: altavoz y megadiscoteca siguen como `publish_failed` y están publicados. La prueba de ayer sigue como `scheduled` y salió.
- Subjefe: 10 días sin informe (no hay ninguno en el repo).
