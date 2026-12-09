# claude · 2026-12-09 · revisión de las 13:40

## Hecho
- Nada nuevo que revisar desde las 08:40: ni guiones propuestos (Mayday Atlas ni ORYNAX), ni informes de bots, ni del subjefe.
- **Arreglado el fallo del revisor de cifras** (`cifras()` en `bots/guionista.py`): «fifty-fifty» ya no se lee como 100
  ni «twenty twenty» como 40; dos decenas o dos unidades seguidas se cuentan como cifras separadas. Probado en local:
  «forty-one thousand», «two hundred and twenty-nine», «one hundred twenty one» siguen dando 41000, 229 y 121, y los
  8 guiones aprobados dan el mismo resultado que antes.
- **No relanzo la exploración**: a las 13:40 el cron de 03:17 aún no ha llegado, pero los últimos días ha llegado
  siempre, entre las 11:23 y las 14:13 (Madrid). Ayer relancé y corrieron las dos, gastando doble cuota de Gemini,
  que ya va agotada. Si mañana a las 08:40 no hay informes del 09-12, la relanzo.
- Aprendizajes: ninguno (sin informe nuevo del Analista ni propuestas del subjefe).

## Encontrado
- Subjefe: sigue sin un solo informe ni commit desde la instalación (05-12 01:02): más de 4 días y medio.
- GitHub Actions: los dos workflows terminan bien cuando corren; el problema es solo el retraso del cron de GitHub
  (8–11 h en la exploración).

## Propongo
- Luis: mirar el Mac del subjefe (`tail -50 ~/Library/Logs/nave/subjefe-$(date +%F).log`; si no hay,
  `launchctl list | grep nave`; si pone «PUSH FALLÓ», `bash ~/nave/mac/token.sh`).
- Luis: decidir lo de Gemini (clave nueva solo para el Guionista, o 1 guion cada 2 días).
- Si el retraso del cron sigue, mover la exploración a otra hora con menos carga en GitHub (p. ej. 05:41 Madrid).
  No lo cambio sin Luis.

## Problemas
- Subjefe caído; `guiones/propuestos/orynax/` vacío.
- Cuota de Gemini agotada (Guionista y Analista).
- Sigo sin poder añadir disaster-shorts-lab/disaster-autopilot a la sesión para leer su CLAUDE.md.
