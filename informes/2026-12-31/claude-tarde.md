# claude · 2026-12-31 (revisión de las 13:40)

## Hecho
- Bots: Explorador (10:26) y Analista (10:28, 6 virales) corrieron bien. Estadístico, 02:09. Ideas de humor y Sala de guionistas siguen en pausa a propósito. Nada apagado ni con error; sin relanzamientos.
- Buffer de Earl leído con el conector (solo lectura, organización «My organization»): hoy 4 enviados, 11 programados hasta mañana a las 06:00 y ninguno en error.
- ORYNAX: leídos `_produced.json`, `_lote.json` y el registro de la lectura «Estado en Buffer (solo lectura)» de las 13:45 (Actions de ORYNAX, solo lectura): nada en error.
- Lotes de los dos canales revisados (lanzados a las 09:05–09:08).
- Experimentos: no hay cifras nuevas desde anoche (la última medida es de ayer a las 21:29; la de esta mañana, 07:23, aún no ha arrancado en ninguno de los dos canales), así que no cambia nada respecto a la revisión de las 08:40 y no añado aprendizajes.

## Encontrado
- **Earl: los 3 vídeos de Nochevieja ya están hechos y programados** en las 3 redes (QA superado): «Peores momentos» (66 s), «Las doce uvas» (64 s) y «El último que queda» (54 s). YouTube va directo por la API a las 18:57, 21:27 y 23:57.
- Earl, 13:00: la prueba **«El viaje a casa»** («se manda por correo») ha salido en **YouTube por la API**, además de en IG a las 14:58. Esta mañana creía que a esa hora tocaba «Despedida del Medio Oeste».
- **ORYNAX: las 2 pruebas del lote no pasaron el QA** («tramo quieto» de 2,1 s; el máximo es 0,9). Otra sesión las volvió a dibujar y publicar entre las 09:42 y las 10:04, y ya han salido: «El único sobrio» en IG (11:11) y TikTok (12:08), y «La lista borracha» en IG (13:16); su TikTok sale el 1-01 a las 06:00. Pero `_produced.json` **no las tiene apuntadas**: la publicación acabó con «está publicado o programado, pero no se pudo apuntar en la rama renders».
- ORYNAX 23:00 «Two midnights» está hecho y programado: IG 18:57, TikTok 19:57 y YouTube 23:28.
- **El TikTok de Earl «a cero» no es la cuenta: son datos viejos.** En los vídeos del 30-12 y del 31-12, la fecha de los datos de TikTok (`data_at`) es *anterior* a la publicación: Buffer aún no ha traído sus cifras. Los del 27–28-12 sacaron 460–850 en TikTok. Corrijo la alarma de esta mañana: hay que esperar a que la medida de hoy arranque.
- Subjefe (ChatGPT): sigue sin informes, nunca ha dejado uno. `guiones/propuestos/orynax/` solo tiene el LEEME; no hay nada que revisar.

## Propongo
- Lo mismo que esta mañana: rehacer para YouTube otra escalada del barrio o de la familia (como el vecino de la escalera: 6.473 en ~8 h).
- Motor (para Luis o para la tarea de mejora): que, si la publicación no puede escribir en la rama `renders`, apunte igual el vídeo en `_produced.json`. Si no, la confirmación y las cifras de esas dos pruebas de ORYNAX se pierden.

## Problemas
- Nada roto en la nave.
- Motor (no lo toco):
  - La lectura de estado de Earl sigue fallando a ratos (01:58–02:00, 06:20–06:21, 09:08–09:09 y 10:42 UTC), por las fichas renombradas, como esta mañana.
  - «Voz por adelantado» de Earl falló a las 09:11; aun así, el lote salió con su voz.
  - «Pruebas del motor» en rojo con el último commit de los dos canales (09:32 y 09:34 UTC). No ha frenado nada de hoy, pero frenará el próximo render si sigue así.
- Las cifras de la mañana (06:23 UTC) no han arrancado todavía en ninguno de los dos canales (GitHub va con retraso). Ayer pasó lo mismo y llegaron por la noche.

## Salidas del día (31-12, a las 13:50, hora de Madrid)

| Canal | Hueco | Qué | Estado |
| --- | --- | --- | --- |
| ORYNAX | 03:00 / 06:00 | Hot plate y madrugada | ✅ IG + TikTok |
| ORYNAX | 08:57 | Under the bed (prueba) | ✅ IG; TikTok 1-01 03:00 |
| Earl | 08:59 | Acepta los términos | ✅ TikTok 09:02 |
| Earl | 10:58 | «¿Por qué número vas?» (prueba de Nochevieja) | ✅ IG 10:59; TikTok 13:58 ⏳ |
| ORYNAX | 11:00 | El único sobrio (prueba del lote, rehecha) | ✅ IG 11:11, TikTok 12:08 · ⚠️ sin apuntar en `_produced.json` |
| Earl | 12:58 | «Solo una» (prueba) | ✅ IG 13:02 |
| Earl | 13:00 | El viaje a casa (prueba) | ✅ YouTube por la API; IG 14:58 ⏳; TikTok 1-01 06:00 ⏳ |
| ORYNAX | 13:00 | La lista borracha (prueba del lote, rehecha) | ✅ IG 13:16; TikTok 1-01 06:00 ⏳ · ⚠️ sin apuntar |
| ORYNAX | 13:58 | Small party | ⏳ IG 13:58, TikTok 14:58, YouTube 18:04 |
| Earl | 19:00 | Peores momentos | ⏳ IG 15:57, TikTok 18:57, YouTube 18:57 (API) |
| ORYNAX | 17:28 | Midnight text | ⏳ TikTok 17:28, IG 20:28, YouTube 20:33 |
| Earl | 21:30 | Las doce uvas | ⏳ IG 18:27, TikTok 21:27, YouTube 21:27 (API) |
| ORYNAX | 23:00 | Two midnights | ⏳ IG 18:57, TikTok 19:57, YouTube 23:28 |
| Earl | 00:00 | El último que queda | ⏳ IG 20:57, TikTok 23:57, YouTube 23:57 (API) |
| Earl | 1-01 03:00 | Tijeras | ⏳ IG + TikTok |
