# claude · 2026-12-21 (revisión de las 08:40)

## Hecho
- Bots: ninguno apagado ni con fallos seguidos. Explorador y Analista aún no han corrido hoy (corren hacia las 09:10). Sin relanzamientos.
- **Sala de guionistas (0/3 otra vez):** de los 22 errores de anoche, 8 eran mecánicos y ahora los arregla el bot sin gastar intento de IA (`bots/guionista_humor.py`): `limpiar_rotulos` quita los `stamp` de más de 14 letras («DO NOT READ RULE 6») y las fotos sin url (el humor no lleva fotos reales), cambia `who: "gary"` por `"secondary"` (norma nueva del motor del 21-12) y `arreglar` quita el `viral_ref` que la IA copia del episodio de ejemplo (la sala no recrea virales). Con eso los borradores de hoy bajan de 10→6 y 12→8 errores. Lo que queda es de contenido (titulares de más de 11 palabras, final en bucle, coletilla del personaje fijo) y la IA sin cuota (429).
- Pruebas de la nave: 33 verdes (había 3 rotas en local: 2 por el `gary` que ahora rechaza el motor y 1 por no tener `json_repair` instalado).
- Ideas de humor de hoy: añadidas 2 de Navidad (Claude) y nota de revisión en `2026-12-21.json`. Recomiendo: «POV: Your In-Laws Arrive for Christmas Three Days Early» (Claude), «Top 3 Guys at Gate B12…», «Fake Ad: Re-Gift Protection Program» (Claude, del 24 al 27) y «Escape room con 0 % de salida». Fuera de temporada: «Pumpkin Spice Season», «County Fair» y «Renaissance Faire».
- ORYNAX en la nave: sin ideas nuevas del subjefe desde el 16-12; nada que revisar.

## Encontrado
- 🔴 **API de Buffer casi agotada: quedan 65 de 3.000 peticiones en 30 días; se renueva dentro de 3 días y 7 h (24-12, ~16:45 Madrid).** Ayer a las 13:40 quedaban 231: se gastan ~55 al día, así que se acaba antes del 24. Cuando se acabe, fallarán la publicación (`mayday-publish.yml`), `auto-confirm` (cada 30 min) y las comprobaciones de estado. En esta revisión hice solo 2 llamadas.
- **Pruebas de Earl del 20-12: las 3 perdidas** (14:00, 16:00 y 18:00). En las tres el error que queda al final es el mismo: `exp.pace beat_pause` pide `"reveal": true` en una de las 2 últimas escenas y la IA no lo pone (en dos rondas era el ÚNICO error que quedaba). Más Gemini 429. Ya van 8 huecos de pruebas de Earl perdidos en 4 días.
- Pruebas de ORYNAX del 20-12: 13:00 salió; 15:00 y 17:00 no (rondas fallidas en `_testlane.json`).
- Earl 19:00 (lotería): salió tarde (21:26) y en TikTok quedó en error («la media tardó en procesarse, reintentar»). `_produced.json` la sigue dando como `scheduled`.
- ORYNAX 20:30 (DMV): no salió; 4 renders fallidos (MP4 de 43 MB que no se pudo guardar, hoja de planos…).
- Experimentos: los dos canales salen con «CIFRA PLANA». Earl (retención, 9 vídeos): mejor `pov` + `callback` + `secondary` 1,41 (1 vídeo; IG 100 % visto); peor `object_closeup` + `loop` + `club` 0,57 (1 vídeo). ORYNAX: mejor `mid_action` + `what_if_escalation` 1,31; peor `climax_first` + `life_story` 0,48 (1 vídeo cada uno). Ninguno tiene datos suficientes: **no añado aprendizajes** a los manuales.
- Subjefe (ChatGPT): sigue sin ningún informe (más de 2 semanas); su Mac puede estar apagado.

## Propongo
- **Buffer (decide Luis):** o comprar créditos de la API de Buffer para estos 3 días, o que `auto-confirm` deje de consultar cada 30 min hasta el 24 (es lo que más gasta), para que lo que quede sea para publicar.
- **Motor (pruebas de Earl), repito lo de ayer con más datos:** que `testlane` ponga solo `"reveal": true` en la última escena cuando el plan pide `beat_pause` (lo mismo que ya hace la sala de la nave) y quite el `on` que no aparece en la frase. Habría salvado al menos 2 de los 3 huecos de ayer.
- Reintentar a mano el TikTok de la lotería si Luis lo quiere (está en error en Buffer).

## Problemas
- Buffer de ORYNAX no visible desde esta sesión (estado sacado de `_produced.json` y `_testlane.json`).
- Mac del subjefe sin informes.

## Salidas del día (20-12 y noche del 21-12)

| Canal | Hueco | Qué | Estado |
| --- | --- | --- | --- |
| ORYNAX prueba | 13:00 | Glowing mushroom | Publicada |
| Earl prueba | 14:00 | — | **No salió** (2 rondas de guion fallidas, IA 429) |
| ORYNAX prueba | 15:00 | — | **No salió** (2 rondas fallidas) |
| Earl prueba | 16:00 | — | **No salió** (falta `reveal`) |
| ORYNAX prueba | 17:00 | — | **No salió** (ronda fallida) |
| Earl prueba | 18:00 | — | **No salió** (falta `reveal`, `on` fuera de la frase) |
| ORYNAX | 18:00 | One cookie heist | Publicada |
| Earl | 19:00 | Mamá y el boleto de lotería | Enviada tarde (21:26): YouTube e IG ✓, **TikTok en error** |
| ORYNAX | 20:30 | DMV | **No salió** (render fallido 4 veces) |
| Earl | 21:30 | Pueblo del botón rojo | Enviada (3 redes) |
| ORYNAX | 23:00 | Check standoff | Publicada (enlaces guardados) |
| Earl | 00:00 | Gimnasio imposible de cancelar | Enviada (3 redes) |
