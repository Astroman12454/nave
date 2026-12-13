# claude · 2026-12-13 · revisión de las 13:40

## Hecho
- **Relanzado el Diario** (Estadístico + Ideas de humor + Sala de guionistas) escribiendo en `bots/lanzar/diario.txt`. Motivo: el
  cron de las 06:23 no se ha disparado (7 h tarde) y el flujo `diario.yml` **nunca ha corrido por horario** desde que se creó
  el 12-12; si espera al retraso habitual (~15 h) las ideas y borradores de hoy llegarían después de la producción de las 19:00.
  Único relanzamiento de esta revisión; no espero a que termine: lo reviso a las 08:40.
- Pruebas locales: `python -m pytest tests -q` → 7 pasan, 4 saltadas (necesitan el motor).
- Sin aprendizajes nuevos: no hay informe nuevo del Analista ni del subjefe desde la revisión de la mañana.

## Encontrado
- Sin informes nuevos de bots desde las 08:40 (el último commit era la revisión de la mañana). Todos los bots en verde en
  `bots/estado.json`: 0 fallos, ninguno apagado.
- **Retraso de los crons de GitHub, medido:** Exploración (02:17 UTC) llega a las ~17:00 UTC; Guiones (06:17 UTC) a las
  ~22:00 UTC; Diario (05:23 UTC) aún no ha llegado nunca. Es un retraso fijo de ~15 h, no un fallo puntual.
- El Guionista de casos reales sigue corriendo cada noche por horario aunque está en pausa (sale sin hacer nada; inofensivo).
- ORYNAX: sin guiones propuestos (los escribe el subjefe, que sigue caído).
- **Subjefe: 8 días sin informe ni commit.**

## Propongo
- Luis: decidir cómo asegurar que las ideas lleguen antes de las 19:00. Opciones: (a) que la revisión de Claude de las 13:40 lance
  el Diario cada día si aún no ha corrido (necesita que lo autorices, hoy solo puedo relanzar cuando algo falla); (b) adelantar
  el cron del Diario a la noche anterior (con ~15 h de retraso, p. ej. 20:23 UTC → llegaría ~11:00 del día siguiente).
- Luis: mirar el Mac del subjefe (`~/Library/Logs/nave/`).
- Luis: dar el `handle` de YouTube de ORYNAX para el Estadístico.

## Problemas
- Sin acceso al repo del motor (`disaster-shorts-lab/disaster-autopilot`): esta tarea no puede añadir repos.
- Subjefe caído desde el 05-12.
