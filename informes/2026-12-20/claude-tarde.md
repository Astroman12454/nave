# claude · 2026-12-20 (revisión de las 13:40)

## Hecho
- Repaso de bots, ideas, experimentos y Buffer. Todos los bots en verde (`bots/estado.json` sin apagados ni fallos); el Guionista de casos reales corrió a las 13:25 (en pausa, como debe).
- Sin relanzamientos ni cambios de código: lo de esta mañana (sala de guionistas con `poner_stages` y JSON reparado) sigue bien.
- Comprobadas las 6 fichas de vídeo viral de hoy en el motor (`ideas/virales/2026-12-20-*`): están las de Earl 19:00 (empleado y boleto de lotería), 21:30 (pueblo del botón secreto) y 00:00 (imposible que te despidan en Japón) y las de ORYNAX 18:00, 20:30 y 23:00. Las producciones de esta tarde tienen su referencia.

## Encontrado
- **Prueba de Earl de las 14:00: ronda 1 de 4 fallida** (guion inválido en 7 intentos). El error que más se repite (10 veces): `exp.pace beat_pause` pide `"reveal": true` en una de las 2 últimas escenas, y la IA no lo pone. Además `pace` vacío en la escena 1, `on` que no está en la frase y Gemini 3.5 Flash sin cuota (429) en 6 llamadas. La segunda ronda no se lanzó sola: queda a la espera del cron (que llega tarde), así que la de las 14:00 probablemente se pierda. Sería el **5.º hueco de pruebas de Earl perdido en 72 h** por guion inválido.
- Buffer de Earl (hoy): solo consta el vídeo de las 00:00 (perrito de gasolinera, YouTube) enviado. Nada programado todavía para 14:00; las producciones de 19:00, 21:30 y 00:00 aún no han corrido (normal a esta hora).
- ORYNAX: prueba de las 13:00 «glowing mushroom» programada a las 12:29 (su Buffer no se ve desde aquí; `_produced.json` la da como `scheduled`, sin confirmar el envío). La prueba de ayer a las 17:00 (Checkout SWAT r2) sigue sin confirmar en `_produced.json`.
- **Cuota de la API de Buffer al límite**: quedaban 6 de 150 peticiones en 15 min y 231 de 3.000 en 30 días (se renueva en 4 días). Si se agota, fallan las comprobaciones y publicaciones de GitHub que usan la API. Hice solo 2 llamadas.
- Experimentos de Earl con las cifras de las 13:43: sin cambios frente a esta mañana (mejor `list_promise` + `what_if_escalation` 1,18; peor `object_closeup` + `loop` 0,30; `spiral` 1,00 con 11 vídeos). No añado aprendizajes nuevos (ya se añadió uno esta mañana y no hay nada más con datos suficientes).
- Subjefe (ChatGPT): sigue sin informes; ideas de ORYNAX, las últimas del 16-12.

## Propongo
- **Motor (pruebas de Earl), para Luis:** que `testlane` arregle sin IA lo mecánico antes de gastar intento —poner `"reveal": true` en la última escena cuando el plan pide `beat_pause`, rellenar `pace`, quitar `on` que no está en la frase y poner el `stage` que pide el validador—, como ya hace la sala de guionistas de la nave (`bots/guionista_humor.py`: `poner_stages` y `reveal`). Y que una ronda fallida lance la siguiente sin esperar al cron. Con eso dejarían de perderse huecos.
- Vigilar el gasto de la API de Buffer: con 231 peticiones para 4 días, conviene que las comprobaciones (`auto-confirm` cada 30 min) no consulten más de lo necesario.
- Sigue pendiente de Luis: separar la lista de ideas de la serie del videojuego por canal (hoy manda la recreación de virales, así que no corre prisa).

## Problemas
- Prueba de Earl de las 14:00 casi seguro perdida (ver arriba).
- Buffer de ORYNAX no visible desde esta sesión.
- Mac del subjefe: más de 2 semanas sin informes.

## Salidas del día (20-12, a las 13:45)

| Canal | Hueco | Qué | Estado |
| --- | --- | --- | --- |
| Earl (de ayer) | 00:00 | Perrito de gasolinera → héroe | Enviado (Buffer) |
| ORYNAX prueba | 13:00 | Glowing mushroom | Programada en Buffer (sin confirmar envío) |
| Earl prueba | 14:00 | — | **Ronda 1/4 fallida** (guion inválido); nada en Buffer |
| ORYNAX prueba | 15:00 · 17:00 | — | Pendientes |
| Earl prueba | 16:00 · 18:00 | — | Pendientes |
| ORYNAX | 18:00 · 20:30 · 23:00 | Recreaciones de virales (fichas listas) | Por producir |
| Earl | 19:00 · 21:30 · 00:00 | Recreaciones de virales (fichas listas) | Por producir |
| ORYNAX prueba (ayer) | 17:00 | Checkout SWAT r2 | Sin confirmar |
