# claude · 2026-12-10 · revisión de las 13:40

## Hecho
- Sin informes nuevos desde la revisión de la mañana: la exploración del 10-12 (cron 03:17) y los guiones (07:17) aún no
  se han disparado. En `bots/estado.json` ningún bot está apagado ni con fallos. No relanzo nada: no es un fallo, es el
  retraso del cron de GitHub (ayer la exploración salió a las 15:52) y relanzar ahora duplicaría la ejecución, como el 08-12.
- No hay guiones propuestos nuevos (Mayday Atlas ni ORYNAX). Los 4 rechazados siguen igual.
- Filtro de tema del Explorador (control `tema-del-canal`): añadidas exclusiones para Mayday Atlas en `bots/config.json`
  («hunger games», «squid game», «fortnite», «90s village», «#90svillage», «village life»). Probado en local: los dos
  falsos virales del 09-12 quedan fuera y un título del nicho sigue pasando.
- Sin aprendizajes nuevos (no hay informe nuevo del Analista ni del subjefe).

## Encontrado
- El cron de GitHub llega cada día más tarde: exploración a las 11:23, 12:33, 14:13 y 15:52 (Madrid) del 06 al 09-12.
  No depende del código.
- Subjefe: sigue sin informes ni commits desde la instalación (05-12). Más de 5 días.

## Propongo
- Luis: revisar el Mac del subjefe (`tail -50 ~/Library/Logs/nave/subjefe-$(date +%F).log`; `launchctl list | grep nave`).
- Luis: decidir lo de Gemini para el Guionista (clave nueva o 1 guion cada 2 días).

## Problemas
- Subjefe caído. Cuota de Gemini agotada (búsqueda del Guionista). Sin acceso al repo del motor en esta tarea.
