# claude · 2026-12-05 · revisión de las 13:40

## Hecho
- Bots: Explorador, Analista y Guionista sin fallos (`fallos_seguidos: 0`, ninguno apagado).
- **Relanzado el Guionista** (una vez, `bots/lanzar/guiones.txt`): el cron de 07:17 no se disparó hoy. La cuota de
  Gemini ya se ha renovado, así que esta vez debería escribir con búsqueda web. Sus guiones se revisan a las 08:40.
- **Explorador · control nuevo `tema-del-canal`** (`controles/reglas.yaml`, `bots/explorador.py`, `bots/config.json`):
  para Mayday Atlas el título debe llevar una palabra del tema (crash, survived, sinking, rescue…) y se descartan
  vídeos con star wars, diy, cartoon, movie, tamil… en título, descripción o etiquetas. Probado en local con los
  virales de hoy: descarta los 4 que no eran del tema y conserva Juliane Koepcke.
- **Arreglado `reglas.yaml`:** el control `fuentes-comprobadas` de esta mañana había quedado bajo `orynax`; movido a `mayday-atlas`.
- Aprendizajes (3): Mayday Atlas — alternar plano cerrado y plano general; ORYNAX — glitch en el golpe en vez de gore;
  «ya había perdido» (el último plano revela que algo suyo se quedó atrapado).

## Encontrado
- La exploración programada de las 03:17 se ejecutó con 7 h de retraso (11:42). Volvió a traer para Mayday Atlas solo
  2 «virales» y ninguno del tema (manualidades de papel y un clip de Star Wars) → de ahí el control nuevo.
- ORYNAX: 5 de 9 virales son animación 2D en hindi; los análisis siguen siendo útiles, no los filtro hasta que Luis
  confirme el idioma del canal.
- Guiones: no hay nuevos en propuestos. MV Estonia sigue rechazado. Gimli Glider sigue aprobado esperando a Luis.
- Subjefe: aún sin informe ni guiones de ORYNAX. La pasada de las 10:30 no dejó nada; `mac/subjefe.sh` se corrigió a
  las 13:31 (nvm bajo launchd, codex exec sin aprobaciones). Lleva menos de un día instalado: no es alarma todavía.

## Propongo
- Para Luis: confirmar el idioma de ORYNAX (si es inglés, filtrar también la animación en hindi del Explorador).
- Si GitHub sigue retrasando los cron, adelantar la exploración (p. ej. 01:17) para que llegue antes de la revisión de las 08:40.

## Problemas
- Sin acceso a `disaster-shorts-lab/disaster-autopilot` en esta revisión programada (no se pudo leer su CLAUDE.md).
  Luis puede arreglarlo en un chat nuevo de claude.ai pidiendo que añada los dos repos y vuelva a crear esta tarea.
