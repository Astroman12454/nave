# claude · 2027-01-02 (revisión de las 08:40)

## Hecho
- Bots: Estadístico 02:20 OK; Explorador y Analista de ayer OK (10:46 / 10:51). Nada apagado ni con error; sin relanzamientos.
- Buffer de Earl leído con el conector (solo lectura, organización «My organization»), del 1-01 13:00 al 3-01 01:00: 12 enviados, 8 programados, 0 en error.
- ORYNAX: estado leído de «Estado en Buffer (solo lectura)» de las 01:31 UTC en sus Actions y de `_produced.json` / `_lote.json` (solo lectura).
- Experimentos de los dos canales (cifras del 1-01): 1 aprendizaje nuevo en cada manual.

## Encontrado
- 🎉 **Ayer salió todo en los dos canales, 0 en error.** Earl: 4 Shorts en YouTube (mahjong 16:00 y ganso 18:56 por la API, tijeras 21:31 por Buffer, bañera 23:57 por la API) + todas las IG/TikTok. ORYNAX: Hot plate 18:14, Lunch bank 20:40 e I'm fine 23:40 en YouTube, las 2 pruebas de IG (One hoodie, Doorbell) y la madrugada.
- 🏆 **Earl pasa las 150.000 visitas** (153.663, +9.937 en un día; 111 suscriptores, +5). ORYNAX 56.865 visitas (+3.491) y 257 suscriptores.
- **Hoy, los dos canales cubiertos.** Earl: 5 YouTube por la API (carne asada 13:00, cuenta falsa 16:00, tarta gratis 19:00, el amigo borracho 21:30, la casa-camión 00:00) e IG/TikTok escalonados en Buffer (8 programados). ORYNAX: pruebas 13:00/15:00/17:00 (share blanket, tiny purse, call 911) y YouTube 17:58 (Retirement home), 20:48 (I'm dead) y 23:46 (trash tank).
- Lo que avisé ayer (sin lote para el 2-01) quedó resuelto: los vídeos de hoy ya estaban hechos. Los lotes de hoy ya son para el 3 y el 4 de enero (Earl 1 prueba; ORYNAX 9 vídeos), y salen a las 09:01.
- Sin pruebas de Earl ni madrugada de Earl hoy en Buffer (el calendario ahora reparte IG/TikTok de los vídeos de YouTube; no es un fallo).
- Experimentos Earl (producción, 44 vídeos medidos): mecánica **escalada 1,41 (n=28)** frente a dos bandos 0,74 y guerra de vecinos 0,77; **música `comedy` 1,52 (n=24)** frente a `stadium` 0,72 y `club` 0,75; duración `xlong` 1,32 (n=31); título `number` 1,54 (n=3, ruido). ORYNAX: **`mid_action` 1,51 (n=32)** frente a `action_open` 0,91 (15); `xlong` 1,51 (26); final `twist` 1,27 frente a `loop` 0,94. Pruebas: todo n=1 (ruido).
- Subjefe (ChatGPT): sin informes (el último cambio en `guiones/propuestos/orynax/` es del 23-12). Ideas de humor y Sala de guionistas: en pausa (los guiones los escribe Claude).

## Aprendizajes añadidos
- `manuales/mayday-atlas.md`: música `comedy` por defecto; `club`/`stadium` solo si el sitio lo pide (con la salvedad de que va muy junto con la escalada).
- `manuales/orynax.md`: en Rocco también gana empezar en plena acción (`mid_action`) frente a la pose de impacto suelta (`action_open`).

## Propongo
- Para Luis: en ORYNAX el final `twist` (1,27, n=21) rinde más que el `loop` (0,94, n=28), al revés que en Earl. Si le parece, que Rocco deje el bucle como final por defecto (hoy `focus_exp.ending: loop` en los dos canales, decisión suya del 19-12).
- Sigue en pie: recreación de la «escalada que se dobla» con contador arriba para Earl, y en ORYNAX un «tipo de persona» con escalada.

## Problemas
- Nada roto en Buffer. ORYNAX «Pruebas del motor» falló una vez a las 00:38 UTC y volvió a verde en las 4 siguientes.
- ORYNAX `_produced.json`: los YouTube de ayer (Hot plate, Lunch bank, I'm fine) ya salieron; se apuntan cuando pase «Confirmar que los vídeos salieron».

## Salidas del día

### Ayer (1-01)

| Canal | Hueco | Qué | Estado |
| --- | --- | --- | --- |
| ORYNAX | 03:00 / 06:00 / 09:57 | Madrugada + Quiet (TikTok) | ✅ |
| Earl | 09:00–12:59 | «Solo una», despedida mexicana, zapatos, ex y Gary (YouTube) | ✅ |
| Earl | 13:58 | Despedida mexicana (TikTok) | ✅ 13:58 |
| ORYNAX | 14:58 | One hoodie (prueba, IG) | ✅ 14:58 |
| Earl | 14:57 | Ex y perro (prueba, IG) | ✅ 14:57 |
| Earl | 16:00 | Ganso (IG) · Mahjong (YouTube, API) | ✅ 16:00 · ✅ 16:00 |
| Earl | 16:12 / 17:29 | Mahjong (TikTok / IG) | ✅ |
| ORYNAX | 16:57 | Doorbell (prueba, IG) | ✅ 16:59 |
| ORYNAX | 18:00 → 18:14 | Hot plate (YouTube) | ✅ [enlace](https://www.youtube.com/shorts/y6KhqcwNQXw) |
| Earl | 19:00 | Ganso abogado | ✅ YouTube 18:56 (API) · TikTok 19:09 |
| ORYNAX | 19:57 / 22:57 | I'm fine (TikTok / IG) | ✅ |
| ORYNAX | 20:30 → 20:40 | Lunch bank (YouTube) | ✅ [enlace](https://www.youtube.com/shorts/k5LGP3YY-vk) |
| Earl | 20:58 | Bañera-yate (IG) | ✅ |
| Earl | 21:30 | Tijeras (YouTube, Buffer) | ✅ 21:31 |
| ORYNAX | 23:00 → 23:40 | I'm fine (YouTube) | ✅ [enlace](https://www.youtube.com/shorts/_nJA031BzgY) |
| Earl | 00:00 | Bañera-yate | ✅ YouTube 23:57 (API) · TikTok 23:59 |

### Hoy (2-01, a las 08:45)

| Canal | Hueco | Qué | Estado |
| --- | --- | --- | --- |
| ORYNAX | 09:57 / 11:57 | Madrugada/aplazados (TikTok, IG) | ⏳ programados |
| Earl | 12:57 / 15:58 | Cuenta falsa (IG / TikTok) | ⏳ programados |
| Earl | 13:00 | Carne asada (YouTube, API) | ⏳ programado en YouTube |
| ORYNAX | 13:00 / 15:00 / 17:00 | Share blanket · Tiny purse · Call 911 (pruebas) | ⏳ programadas |
| Earl | 15:57 / 18:57 | Tarta gratis (IG / TikTok) | ⏳ programados |
| Earl | 16:00 | Cuenta falsa (YouTube, API) | ⏳ programado en YouTube |
| ORYNAX | 18:00 → 17:58 | Retirement home (YouTube) | ⏳ programado |
| Earl | 18:27 / 21:27 | Amigo borracho (IG / TikTok) | ⏳ programados |
| Earl | 19:00 | Tarta gratis (YouTube, API) | ⏳ programado en YouTube |
| ORYNAX | 20:30 → 20:48 | I'm dead (YouTube) | ⏳ programado |
| Earl | 20:57 / 23:57 | Casa-camión (IG / TikTok) | ⏳ programados |
| Earl | 21:30 | Amigo borracho (YouTube, API) | ⏳ programado en YouTube |
| ORYNAX | 23:00 → 23:46 | Trash tank (YouTube) | ⏳ programado |
| Earl | 00:00 | Casa-camión (YouTube, API) | ⏳ programado en YouTube |
