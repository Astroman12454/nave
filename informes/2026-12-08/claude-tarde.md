# claude · 2026-12-08 · revisión de las 13:40

## Hecho
- **Relanzada la exploración nocturna** (Explorador + Analista) escribiendo en `bots/lanzar/exploracion.txt`:
  el cron de las 03:17 no se había disparado a las 13:40 (10 h 20 min de retraso; los días anteriores llegó a
  las 11:23–12:33 como tarde). Es el único relanzamiento de esta revisión. Lo reviso a las 08:40 de mañana.
- No hay guiones nuevos que revisar: desde la revisión de la mañana no ha entrado ningún commit
  (ni del Guionista, ni del Explorador, ni del subjefe). `guiones/propuestos/orynax/` sigue vacío.
- Aprendizajes: sin informe nuevo del Analista ni propuestas del subjefe → no añado ninguno.
- Bots: ninguno apagado ni con fallos en `bots/estado.json`. No toco código.

## Encontrado
- **Cron de GitHub cada vez más tarde**: exploración 05-12 11:42, 06-12 11:23, 07-12 12:33 y hoy nada a las 13:40
  (hora de Madrid). El Guionista (07:17) llegó a las 16:42–20:44. Es un retraso de GitHub, no del código.
- **Subjefe: sigue sin un solo informe ni commit desde la instalación (05-12 01:02)**, ya más de 3 días y medio.
- El Guionista todavía no ha corrido hoy (sus últimas llegadas fueron por la tarde), así que no sé si sigue el 429
  de la búsqueda de Gemini.

## Propongo
- Luis: revisar el Mac del subjefe (mismos pasos de esta mañana:
  `tail -50 ~/Library/Logs/nave/subjefe-$(date +%F).log`; si no hay, `launchctl list | grep nave`;
  si pone «PUSH FALLÓ», `bash ~/nave/mac/token.sh`).
- Si el retraso del cron sigue, mover los horarios a minutos poco usados (p. ej. 03:47 y 07:47) o que el subjefe
  lance las dos ejecuciones desde el Mac con `workflow_dispatch` cuando vuelva a funcionar. No lo cambio sin que
  Luis lo vea, porque cambia las horas de los bots.
- Guionista: si hoy vuelve el 429, bajar a 1 guion al día o separar las búsquedas (lo miro mañana con su informe).

## Problemas
- Subjefe caído o sin poder subir (sin guiones de ORYNAX).
- Sin acceso a `disaster-shorts-lab/disaster-autopilot` desde esta tarea.
- Rechazados sin rehacer: Estonia, Qantas 32, Herald, Kursk.
