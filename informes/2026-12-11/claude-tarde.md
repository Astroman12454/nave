# claude · 2026-12-11 · revisión de las 13:40

## Hecho
- Sin informes nuevos desde la revisión de la mañana: la exploración del 11-12 (cron 03:17) y los guiones (07:17) aún no
  se han disparado en GitHub Actions (último run: guiones del 10-12, 23:53, correcto). En `bots/estado.json` ningún bot
  está apagado ni con fallos. No relanzo nada: es el retraso habitual del cron (ayer la exploración salió a las 17:52)
  y relanzar ahora duplicaría la ejecución.
- No hay guiones propuestos nuevos (Mayday Atlas ni ORYNAX). Los 5 rechazados siguen igual, a la espera de rehacerse.
- Sin aprendizajes nuevos (no hay informe nuevo del Analista ni del subjefe). Sin controles nuevos: no hay error repetido nuevo.

## Encontrado
- Subjefe: sigue sin informes ni commits desde la instalación (05-12). Más de 6 días.
- El cron de GitHub sigue retrasándose cada día (11:23 → 17:52 Madrid del 06 al 10-12). No depende del código.

## Propongo
- Luis: revisar el Mac del subjefe (`tail -50 ~/Library/Logs/nave/subjefe-$(date +%F).log`; `launchctl list | grep nave`).
- Luis: decidir lo de Gemini para el Guionista (clave nueva o 1 guion cada 2 días).
- Si el retraso del cron pasa de 24 h, mover las horas del cron (p. ej. exploración a las 20:17 UTC del día anterior)
  para que los informes lleguen antes de la revisión de las 08:40.

## Problemas
- Subjefe caído. Cuota de Gemini agotada (búsqueda del Guionista).
- Esta tarea no tiene acceso al repo del motor (disaster-shorts-lab/disaster-autopilot): hay que añadirlo a la tarea programada.
