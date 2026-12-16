# Encargo de Luis (14-12-2026): vídeos de prueba en TikTok e Instagram

**Decisión de Luis:**
- Vídeos de prueba solo en **TikTok e Instagram** (no YouTube) a las **13:00, 15:00 y 17:00** (Madrid; en EE. UU. amanece
  hacia las 13:00), en **los dos canales por igual** (What If Earl y ORYNAX/Rocco). Las salidas normales siguen igual
  (Earl 19:00, 21:30 y 00:00; ORYNAX 18:00, 20:30 y 23:00).
- Sirven para probar ideas y estilos nuevos; lo que mejor funcione se rehace bien para YouTube.
- **Sin gastar uso de Claude:** todo lo hace el motor en GitHub (idea → guion → escenarios → render → QA → Buffer).
- Si una prueba del día no llega a subirse a su hora, se sube en cuanto esté (p. ej. a las 14:00), solo esa.

> **Horas actuales (Luis, 15-12-2026: «una hora cada uno»): Earl 14:00, 16:00 y 18:00 · ORYNAX 13:00, 15:00 y 17:00.** El sistema ya está construido y
> funcionando (`pruebas-auto.yml` y `motor-pruebas-auto.yml`); lo de abajo queda como referencia del encargo.

**Qué falta construir** (necesita una sesión con acceso a disaster-shorts-lab/disaster-autopilot y
Astroman12454/YouTube-autopilot; esta revisión no lo tiene):
1. Un flujo de GitHub por canal (`pruebas-auto.yml`, cron ~2 h 30 min antes de cada hora, teniendo en cuenta el retraso
   de los crons de GitHub) que:
   - elija una premisa de `nave/guiones/propuestos/<canal>-humor/` o un borrador de la sala de guionistas
     (`bots/guionista_humor.py`, IAs gratuitas) con `experiments plan`, sin repetir lo ya producido;
   - escriba el episodio con IAs gratuitas (`bots/ia.py`) y lo valide (`validate`, `release_rules`, `preflight`,
     `check_sets`); **solo escenarios ya existentes o generados por el motor**, porque sin Claude no hay escenarios a mano.
     La calidad de vídeo y audio no baja (norma de Luis): si el QA no pasa, no se publica;
   - renderice y programe en Buffer **solo Instagram y TikTok** a la hora del hueco; si llega tarde, `mode=now`.
2. Marcar estos vídeos como `"prueba": true` en `_produced.json` y `_performance.json` para que el análisis los compare aparte.
3. Avisar a Luis solo si una prueba falla (QA, render o Buffer).

**Límites a tener en cuenta:** Buffer gratis de Earl = 10 publicaciones programadas a la vez y 3 canales; las pruebas usan 2
por vídeo. Con 6 vídeos al día de Earl en Buffer: 3 pruebas × 2 + 3 normales × 3 = 15 posts al día, pero nunca más de 10 a la vez
si se programan cerca de su hora.
