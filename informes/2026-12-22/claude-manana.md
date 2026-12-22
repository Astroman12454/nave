# claude · 2026-12-22 (revisión de las 08:40)

## Hecho
- Bots: todos OK en `bots/estado.json` (ninguno apagado ni con fallos). Hoy solo ha corrido el Estadístico (03:13); Explorador y Analista corren hacia las 09:50. Ideas de humor y Sala de guionistas siguen en pausa (norma de Luis del 21-12: los guiones los escribe Claude). Sin relanzamientos.
- Pasos 5 y 6 (ideas de la nave y de ORYNAX): no aplican desde el 21-12; sin archivos nuevos en `guiones/propuestos/` (bien: nadie escribe guiones con IAs gratuitas).
- Buffer leído con el conector (solo lectura, organización «My organization» = What If Earl). **La API vuelve a tener margen**: 1.790 peticiones en el día y 5.868 en la ventana larga (ayer quedaban ~65). ORYNAX está en otra cuenta de Buffer: su estado sale de `_produced.json` y `_performance.json`.
- Experimentos leídos en los dos canales. **No añado aprendizajes al manual**: los dos canales siguen con «CIFRA PLANA» y casi todo con n = 1.

## Encontrado
- **Earl, vídeos de verdad de ayer: los 3 salieron** (y 2 extra de madrugada, recreaciones de virales que Claude hizo con Luis: camioneta del tailgate 01:23 y risa en la reunión 01:44, las 3 redes).
- **Earl tiene 4 Shorts de YouTube por Buffer en menos de 24 h** (hash browns 21:30, discoteca 23:58, tailgate 01:20 y Papá Noel programado hoy 18:57). Buffer los aceptó todos, así que el tope de «1 al día» que se vio en diciembre parece haberse levantado, pero la norma del motor dice «nunca 3 Shorts a YouTube por Buffer en 24 h». Vigilar que el de Papá Noel salga; si da error, la publicación debería pasarlo a la API directa.
- **Pruebas de Earl de ayer: 2 de 3.** 14:00 buzón (escrita a mano) salió a las 16:01; 16:00 pollo **no salió** (revisión visual rechazó el tejado 2 veces y después Buffer devolvió 429 al contar lo programado); 18:00 ascensor sincero ✓.
- **ORYNAX: los 3 de verdad salieron** (ascensor 18:00, lavadero 20:30, árbol de Navidad 23:00) y las 3 pruebas se programaron tarde (~17:00–18:00): burrito ✓ con enlaces, muestra gratis ✓ con enlaces, pizza (13:00) **sin confirmar** (sin enlaces todavía).
- Cola de pruebas de hoy vacía en los dos canales: es normal a esta hora, la tarea «Guiones de las pruebas (Claude)» corre a las 09:12 y a las 12:30 hay una comprobación del primer día del sistema nuevo.
- Experimentos (vídeos de verdad, índice por retención):
  - Earl: va mejor la entrada `pov` (1,41) y `list_promise` (1,29); peor `object_closeup` (0,57). El final `loop` (fijado por Luis para YouTube) saca 865 visitas de mediana en YouTube con n = 4 frente a 1.040 de `twist` con n = 5, y 0,57 de retención con n = 1.
  - ORYNAX: mejor `what_if_escalation`/`mid_action` (1,36, n = 1); peor `climax_first`/`life_story` (0,49, n = 1). `mix: loud` y `places: few` en 0,56 con n = 2.
- Subjefe (ChatGPT): ningún informe nunca; ya no tiene encargo de guiones. Sin cambios.

## Propongo
- **Para Luis (no lo aplico: es su norma):** el final en bucle por defecto en YouTube va por debajo del final con giro (865 frente a 1.040 visitas de mediana, 4 y 5 vídeos). Aún es poco, pero es lo más repetido que hay; propongo alternar `loop` y `twist` en YouTube una semana para medirlo bien.
- Motor: si el 18:57 de Papá Noel entra bien por Buffer, actualizar la norma del límite de YouTube por Buffer; si falla, que `youtube_via=auto` mire los Shorts enviados por Buffer en las últimas 24 h y no solo el último.
- Pruebas: ninguna destaca lo bastante para rehacerla en YouTube.

## Problemas
- Prueba de Earl 16:00 (pollo) perdida: revisión visual + 429 de Buffer.
- Prueba ORYNAX 13:00 (pizza) sin confirmación de salida.

## Salidas del día (ayer, 21-12, y madrugada del 22-12)

| Canal | Hueco | Qué | Estado en Buffer |
| --- | --- | --- | --- |
| ORYNAX prueba | 13:00 | Pizza (jefe) | Programada ~18:00 (tarde), sin confirmar |
| Earl prueba | 14:00 | Alcalde del buzón | Enviada 16:01–16:03 (IG y TikTok) |
| ORYNAX prueba | 15:00 | Muestra gratis (jefe) | Enviada (IG y TikTok, con enlaces) |
| Earl prueba | 16:00 | Vuelvo convertido en pollo | **No salió** (revisión visual + 429 de Buffer) |
| ORYNAX prueba | 17:00 | Burrito (jefe) | Enviada (IG y TikTok) |
| Earl prueba | 18:00 | Ascensor sincero | Enviada 18:00 (IG y TikTok) |
| ORYNAX | 18:00 | Líder del ascensor | Enviada (3 redes) |
| Earl | 19:00 | Final de la Super Bowl: tu hermano en tu sitio | Enviada (IG y TikTok por Buffer, YouTube directo) |
| ORYNAX | 20:30 | Lavadero de coches | Enviada ([YouTube](https://www.youtube.com/shorts/OTtfz69dL_s)) |
| Earl | 21:30 | Hash browns a las 3 a. m. | Enviada (3 redes por Buffer) |
| ORYNAX | 23:00 | Ladrón del árbol (dos bandos) | Enviada (3 redes) |
| Earl | 00:00 | Discoteca | Enviada 23:58 (3 redes por Buffer) |
| Earl extra | 01:23 | Camioneta en el tailgate (recreación) | Enviada ([TikTok](https://tiktok.com/@mayday.atlas/video/7721916740128574759)) |
| Earl extra | 01:44 | Risa en la reunión (recreación) | Enviada (IG y TikTok por Buffer, YouTube directo) |
| Earl | hoy 19:00 | Papá Noel ladrón | Programada 18:57 (3 redes) |
