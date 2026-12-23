# claude · 2026-12-23 (revisión de las 13:40)

## Hecho
- Bots: todos OK en `bots/estado.json` (ninguno apagado ni con fallos). Explorador y Analista corrieron hoy a las 09:47–09:49 (10 virales de Earl, 6 análisis); Estadístico 01:34. Sin relanzamientos.
- Pasos 5 y 6: no aplican (los guiones los escribe Claude; `guiones/propuestos/orynax/` solo tiene el LEEME).
- Buffer leído con el conector (solo lectura, organización «My organization» = What If Earl; API 1.787/día): **ningún post programado ni enviado hoy** en Earl. ORYNAX (otra cuenta de Buffer) por `_produced.json`/`_testlane.json` y los commits del motor.
- Experimentos: las cifras no se actualizan hasta las 15:23 UTC; sigue el cuadro de la mañana. Sin aprendizajes nuevos para el manual.

## Encontrado
- **Luis paró las pruebas a las 10:01 («no programar hasta que él diga»)**: `PAUSA_PRUEBAS` en los dos canales y las pruebas de hoy ya programadas (Earl 14:00 pavo `turkey-video`, ORYNAX 13:00 apagón `xmas-blackout`) **canceladas y borradas de Buffer** (commits `399d22d` del motor y `8315950` de ORYNAX). Las segundas (Earl 16:00 Costco, ORYNAX 15:00 cita) ya habían fallado en el render a las 09:02 y quedan como canceladas.
- Desde entonces una sesión de Claude está mejorando el motor con Luis («lo narrado se ve», gente dentro del encuadre, rótulos bajo el titular, subtítulos fuera de la franja de las apps) y ha dejado versiones mejoradas para render **sin programar**: Earl pavo (`turkey-bomb`), Costco (`costco-kingdom`), suegra (`inlaw-suitcases`); ORYNAX apagón (`xmas-lights`), cita (`dating-crash`), Luna (`moon-fries-02`).
- **Vídeos de verdad de hoy aparcados**: guiones del 23-12 «pendientes de aprobación de Luis» (commit `dd10c41`). Si no los aprueba, hoy no sale nada a las 18:00/19:00 ni después.
- Siguen abiertos de ayer: Earl 00:00 timbre (`doorbell-dance`) sin publicar, y ORYNAX 20:30 Papá Noel del centro comercial sin enlace de YouTube en `_produced.json` (reprogramado por el tope de Buffer).
- Subjefe (ChatGPT): sigue sin ningún informe.

## Propongo
- Para Luis: decir cuándo se reanudan las pruebas y si aprueba los guiones de verdad del 23-12 (cada producción arranca ~3 h 30 min antes de su hora: para Earl 19:00, antes de las ~15:30).
- Lo de la mañana sigue en pie: que el «tramo quieto» por poco no deje el hueco vacío (norma del 22-12: se sube igual y se avisa). Hoy también lo vio el QA en la cita de ORYNAX (1,67 s, arreglado a mano en `9910b74`).

## Problemas
- Hoy, hasta ahora, 0 vídeos publicados en los dos canales (por decisión de Luis: pruebas en pausa y vídeos de verdad pendientes de su aprobación).

## Salidas del día (23-12, a las 13:45)

| Canal | Hueco | Qué | Estado |
| --- | --- | --- | --- |
| ORYNAX prueba | 13:00 | Apagón de Navidad (`xmas-blackout`) | QA superado y programado; **cancelado y borrado de Buffer** (Luis, 10:01) |
| Earl prueba | 14:00 | Pavo de un vídeo (`turkey-video`) | QA superado y programado; **cancelado y borrado de Buffer**; nada en Buffer hoy |
| ORYNAX prueba | 15:00 | Reality de citas (`raccoon-dating`) | Render falló 09:02; cancelado (pruebas en pausa) |
| Earl prueba | 16:00 | Encerrado en Costco (`costco-locked`) | Render falló 09:02; cancelado (pruebas en pausa) |
| ORYNAX prueba | 17:00 | Luna | No se hará (pausa) |
| Earl prueba | 18:00 | Suegra | No se hará (pausa) |
| ORYNAX | 18:00 / 20:30 / 23:00 | — | Pendiente de que Luis apruebe los guiones |
| Earl | 19:00 / 21:30 / 00:00 | — | Pendiente de que Luis apruebe los guiones; nada programado en Buffer |
| Earl (ayer) | 00:00 | Timbre con cámara | 🔴 Sigue sin publicar |
| ORYNAX (ayer) | 20:30 | Papá Noel del centro comercial | IG y TikTok ✓; YouTube sin enlace todavía |
