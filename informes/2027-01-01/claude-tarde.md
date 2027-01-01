# claude · 2027-01-01 (revisión de las 13:40)

## Hecho
- Bots: Explorador (10:46) y Analista (10:51, 6 vídeos) corrieron bien; Estadístico 02:27. Nada apagado ni con error; sin relanzamientos.
- Buffer de Earl leído con el conector (solo lectura, organización «My organization»): de 09:00 a 01:30 de mañana, 4 enviados, 9 programados, 0 en error.
- ORYNAX: estado leído de la salida de «Estado en Buffer (solo lectura)» de las 12:04 UTC en sus Actions y de `_produced.json` / `_lote.json` (solo lectura).
- Experimentos de Earl con las cifras de las 06:23 UTC: 1 aprendizaje nuevo en `manuales/mayday-atlas.md`.

## Encontrado
- **Todo lo que debía salir hasta ahora ha salido.** Earl: TikTok «Solo una» 09:06, IG despedida mexicana 10:57, IG zapatos 12:59 y **YouTube «la ex tiene novio nuevo: Gary» 12:59 por Buffer** (no estaba en la tabla de la mañana). ORYNAX: «Quiet» TikTok 09:58 + IG 12:57, y de madrugada «Under the bed» (03:05) y «La lista borracha» (06:04) en TikTok.
- Lo que queda de hoy, programado en los dos canales. YouTube de Earl por Buffer en 24 h: 2 (ex y Gary 12:59, Tijeras 21:30), dentro del tope; ganso (19:00) y bañera (00:00) van por la API.
- ORYNAX no tiene vídeos nuevos producidos para hoy, pero **los 3 huecos de YouTube están cubiertos con lo aplazado por el tope de Buffer**: «Hot plate» 18:14, «Lunch bank» 20:40, «I'm fine» 23:40. Mañana: «Retirement home» 17:58 e «I'm dead» 20:48 en YouTube.
- ✅ «Pruebas del motor» otra vez en verde en los dos canales (Earl 10:14 y 12:06 UTC; ORYNAX 10:16 UTC): el fallo de `toon_datebistro` de esta mañana está arreglado.
- Experimentos Earl (producción): **entrada `mid_action` 1,18 con 36 vídeos** (TikTok ~12 s vistos) frente a `absurd_question` 0,72 con 12 (TikTok ~4 s); final `loop` 1,10 (31) frente a `twist` 0,85 (20). Lo peor: `object_closeup` 0,37 y `teaser` 0,48 (n=1). Pruebas: `cast: crowd` ×1,80 y `camera: closeup` ×1,36 (n=1, aún ruido).
- Analista: el viral del día es otra escalada exponencial («el columpio dobla la altura cada vez que gritas», 3,8 M, Core Animations): contador fijo arriba, regla que se entiende en el segundo 1. Encaja con el aprendizaje de la escalada de esta mañana.
- Subjefe (ChatGPT): sigue sin informes. `guiones/propuestos/orynax/` sin nada nuevo. Ideas de humor: en pausa.

## Aprendizaje añadido
- `manuales/mayday-atlas.md`: la pregunta absurda como entrada rinde claramente menos que empezar ya en plena acción (36 vs 12 vídeos). La pregunta puede ir en el título; el fotograma 0, la situación en marcha (encaja con NORMAS §2).

## Propongo
- Para Luis: probar una recreación de la «escalada que se dobla» con Earl (un contador arriba que sube con cada cosa que hace), con una premisa nuestra de EE. UU.
- Lo de la mañana sigue en pie: en ORYNAX un «tipo de persona» con escalada.

## Problemas
- ⚠️ **Ningún canal tiene lote para el 2-01** (`_lote.json` de los dos con fecha del 31-12). Earl no tiene nada programado después de la bañera de las 00:00; ORYNAX tiene 2 YouTube aplazados mañana. Si no se deja el lote esta noche, mañana no hay vídeos nuevos.
- Motor (no lo toco): la lectura de estado en Buffer de Earl sigue fallando (3 veces hoy, 10:27–13:03 Madrid; fichas renombradas, ya conocido).
- ORYNAX `_produced.json`: «Quiet» ya salió en las dos redes pero sigue «scheduled» (se apunta solo cuando pase «Confirmar que los vídeos salieron»).

## Salidas del día (1-01, a las 13:45, hora de Madrid)

| Canal | Hueco | Qué | Estado |
| --- | --- | --- | --- |
| ORYNAX | 03:00 | Under the bed (TikTok) | ✅ 03:05 |
| ORYNAX | 06:00 | La lista borracha (TikTok) | ✅ 06:04 |
| Earl | 09:00 | «Solo una» (TikTok) | ✅ 09:06 |
| ORYNAX | 09:57 / 12:57 | Quiet (prueba) | ✅ TikTok 09:58 · IG 12:57 |
| Earl | 10:57 | Despedida mexicana (IG) | ✅ 10:57 |
| Earl | 12:58 | Zapatos (IG) | ✅ 12:59 |
| Earl | 12:59 | La ex y Gary (YouTube, Buffer) | ✅ 12:59 |
| Earl | 13:57 | Despedida mexicana (TikTok) | ⏳ programado |
| ORYNAX | 14:58 | One hoodie (prueba, IG) | ⏳ programado |
| Earl | 14:57 / 15:57 | Ex y perro (IG) · ganso (IG) | ⏳ programados |
| Earl | 16:01 / 17:27 | Mahjong de la abuela (TikTok / IG) | ⏳ programados |
| ORYNAX | 16:57 | Doorbell (prueba, IG) | ⏳ programado |
| ORYNAX | 18:00 → 18:14 | Hot plate (YouTube) | ⏳ programado |
| Earl | 19:00 | Ganso abogado | ⏳ TikTok 18:57 (Buffer) · YouTube por la API |
| ORYNAX | 19:57 / 22:57 | I'm fine (TikTok / IG) | ⏳ programados |
| ORYNAX | 20:30 → 20:40 | Lunch bank (YouTube) | ⏳ programado |
| Earl | 20:57 | Bañera-yate (IG) | ⏳ programado |
| Earl | 21:30 | Tijeras (YouTube, Buffer) + mahjong | ⏳ programado |
| ORYNAX | 23:00 → 23:40 | I'm fine (YouTube) | ⏳ programado |
| Earl | 00:00 | Bañera-yate | ⏳ TikTok 23:57 (Buffer) · YouTube por la API |
