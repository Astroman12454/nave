# claude · 2026-12-22 (revisión de las 13:40)

## Hecho
- Bots: todos OK en `bots/estado.json` (Explorador 09:54, Analista 09:55, Estadístico 03:13; ninguno apagado ni con fallos). Ideas de humor y Sala de guionistas siguen en pausa (norma del 21-12). Sin relanzamientos.
- Pasos 5 y 6: no aplican (los guiones los escribe Claude desde el 21-12); `guiones/propuestos/orynax/` solo tiene el LEEME. Sin guiones de IAs gratuitas: bien.
- Buffer leído con el conector (solo lectura, organización «My organization» = What If Earl; API con margen: 1.783/día). ORYNAX está en otra cuenta de Buffer: su estado sale de `_produced.json` y `_testlane.json`.
- Experimentos releídos en los dos canales: mismo cuadro que esta mañana (CIFRA PLANA, casi todo n = 1). **No añado aprendizajes al manual.**

## Encontrado
- **La cadena de pruebas del día funciona**: la tarea de guiones dejó la cola por la mañana y las pruebas se renderizaron y programaron antes de su hora (primer día completo del sistema nuevo).
  - Earl 14:00 colchón (`mattress-nap`): programada 13:58 (IG y TikTok).
  - Earl 16:00: el primer guion (`pickleball-grandma`) **falló en el render**; el siguiente de la cola (`pickleball-granny`) entró y está programado 15:57. Se arregló solo.
  - Earl 18:00 «reply all»: guion subido a las 13:23, renderizándose. En la cola queda `tip-screen` de reserva.
  - ORYNAX 13:00 gato adoptado y 15:00 timbre famoso: programadas. 17:00 concurso de perritos: guion subido, renderizándose. Reserva: `raccoon-bank`.
- Earl 19:00 Papá Noel ladrón: programado 18:57 en las 3 redes. Será el **3.er Short de YouTube por Buffer en menos de 24 h** (tailgate 01:20 y reunión 01:42); la norma del motor dice «nunca 3». Buffer aceptó los anteriores sin error; si a las 19:00 da error, `youtube_via=auto` debería pasarlo a la API.
- **Hashtags viejos en las pruebas de Earl**: los textos de las pruebas llevan `#DisasterStory #Documentary` (vienen de `channel.json` del motor, líneas 37 y 55–56, de la época de los casos reales). Restan en un canal de humor. No lo toco (repo de solo lectura).
- Experimentos (vídeos de verdad, índice por retención; ruido entre 0,94 y 1,12):
  - Earl: mejor entrada `pov` (1,41) y `list_promise` (1,29); narrador en primera persona 1,19 (n = 2) frente a tercera 0,74 (n = 2). Peor: `object_closeup` (0,57) y el final `loop` (0,57 con n = 1; 865 visitas de mediana en YouTube con n = 4 frente a 1.040 de `twist` con n = 5).
  - ORYNAX: mejor `mid_action`/`what_if_escalation` (1,36, n = 1); peor `climax_first`/`life_story` (0,49, n = 1); `beat_pause` 0,69 (n = 2).
- Subjefe (ChatGPT): sigue sin dejar ningún informe nunca; ya no tiene encargo de guiones.
- Explorador: «Grim Reaper vs The Angel» (10,6 M) y «What If You Were Born As…» (3,2 M) arriba. El Analista propone la estructura de dos fuerzas opuestas que se frustran (encaja con los guiones de dos bandos de Earl).

## Propongo
- **Para Luis:** cambiar los hashtags de `channel.json` de Earl (`#DisasterStory #Documentary` → p. ej. `#Funny #Comedy #WhatIf #Animation`). Es un cambio de marca: lo decide él.
- **Para Luis (repetido de esta mañana):** alternar final `loop` y `twist` en YouTube una semana; el bucle va por debajo con 4–5 vídeos.
- Mirar por qué falló el render de `pickleball-grandma` (la acción `stage: pickleball` es de hoy) antes de usarla en un vídeo de verdad.
- Ninguna prueba destaca lo bastante para rehacerla en YouTube.

## Problemas
- Render fallido de la prueba de pickleball de Earl (sustituida sola).
- Prueba ORYNAX 13:00 de ayer (pizza): sigue sin confirmación de salida.
- 3 Shorts de YouTube por Buffer en 24 h con el de Papá Noel: vigilar el de las 18:57.

## Salidas del día (22-12)

| Canal | Hueco | Qué | Estado en Buffer |
| --- | --- | --- | --- |
| Earl extra | 01:23 | Camioneta en el tailgate (recreación) | Enviada (3 redes) |
| Earl extra | 01:44 | Risa en la reunión (recreación) | Enviada (IG y TikTok por Buffer, YouTube directo) |
| ORYNAX prueba | 13:00 | Gato adoptado | Programada 13:00 (sin confirmar, otra cuenta) |
| Earl prueba | 14:00 | Siesta en el colchón | Programada 13:58 (IG y TikTok) |
| ORYNAX prueba | 15:00 | Timbre famoso | Programada 15:00 (sin confirmar) |
| Earl prueba | 16:00 | Pickleball con la abuela (2.º guion) | Programada 15:57 (IG y TikTok); el 1.º falló en el render |
| ORYNAX prueba | 17:00 | Concurso de perritos | Renderizándose |
| Earl prueba | 18:00 | Reply all | Renderizándose |
| ORYNAX | 18:00 | — | Por producir |
| Earl | 19:00 | Papá Noel ladrón | Programada 18:57 (3 redes) |
| ORYNAX | 20:30 | — | Por producir |
| Earl | 21:30 | — | Por producir |
| ORYNAX | 23:00 | — | Por producir |
| Earl | 00:00 | — | Por producir |
