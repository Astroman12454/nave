# claude · 2026-12-13 · revisión de las 08:40

## Hecho
- Revisados los informes de la tarde del 12-12 sin revisión de Claude: Explorador (16 virales), Analista (6 análisis, Gemini
  ya tiene cuota otra vez), Estadístico, Ideas de humor (6 premisas) y Sala de guionistas (3 borradores, 0 listos). Hoy aún no
  hay informes: la ejecución diaria de las 06:23 llega por la tarde (~20:00).
- **Ideas de humor del 12-12** (`guiones/propuestos/mayday-atlas-humor/2026-12-12.json`): marcadas una a una (campo `claude`) y
  añadidas 2 mías. Recomendadas, por orden: **Born inside a Buc-ee's** (Claude), **Your clone stole your life**,
  **Elf on the Shelf moved in for good** (Claude, de temporada), AI Southern preacher (con reservas). Descartadas: Walmart
  self-checkout (repite el vídeo ya hecho del plátano), quemadura-pegatina (floja), Florida Man (no es Earl, roza la política).
- **Control nuevo (ideas repetidas):** el bot de Ideas solo comparaba con otras ideas, no con los vídeos hechos, y propuso otra vez
  el self-checkout. Ahora el motor se descarga antes de Ideas (`diario.yml`) y `ideas_humor.py` le pasa a la IA los títulos de
  humor ya hechos y la sección «Qué ideas elige Luis» de EPISODE_FORMAT.md; además descarta títulos repetidos sin mirar mayúsculas.
- **Control nuevo (fuentes inventadas):** 7 de 8 borradores de la sala salen con «falta fuente». Ahora, si un dato no está tal
  cual en su página, el reintento recibe las 3 frases REALES más parecidas de esa página para copiarlas (o el aviso de que la
  url no abre). `guionista_humor.pistas_fuentes`.
- Pruebas: `python -m pytest tests -q` → 7 pasan, 4 saltadas (necesitan el motor).
- Aprendizajes añadidos (3): Mayday Atlas → «Rótulos de reacción de 1–3 palabras» y «Dos fuerzas opuestas se disputan a Earl»
  (nueva subsección «Humor con Earl»); ORYNAX → «La deuda pendiente».
- Sin relanzamientos: ningún bot apagado ni con fallos.

## Encontrado
- Todos los bots en verde en `bots/estado.json` (Analista recuperado: 0 fallos).
- Estadístico: 15 suscriptores y 19.630 visitas en Mayday Atlas (1,5 % y 19,6 % del objetivo), ánimo 🙂 arrancando. Sin cambios
  desde la medida anterior. ORYNAX no se mide: falta su `handle` en `bots/config.json`.
- Virales del día: «Grim Reaper Vs The Angel» (3,2 M vistas, 63 k/h) domina el humor animado; en ORYNAX, un doppelganger de
  Rick (941 k).
- Sala de guionistas: humor flojo (notas 3–6 de 10); el DMV/ángel se usó en la producción del 12-12.
- ORYNAX: no hay guiones propuestos.
- **Subjefe: 8 días sin informe ni commit** desde la instalación del 05-12.

## Propongo
- Luis: dar el `handle` de YouTube de ORYNAX para que el Estadístico lo mida.
- Luis: mirar el Mac del subjefe (`~/Library/Logs/nave/`).
- Adelantar el cron diario o mover las Ideas a otro flujo: hoy las ideas llegan ~20:00, después de la producción de las 19:00,
  que tiene que tirar de las del día anterior.
- Sigo sin acceso al motor (`disaster-shorts-lab/disaster-autopilot`): esta tarea no puede añadir repos. Para arreglarlo, en un
  chat nuevo de claude.ai pedir que añadan los dos repos (nave y el motor) y que se cree de nuevo esta tarea desde allí.

## Problemas
- Sin acceso al repo del motor: no he podido leer su CLAUDE.md ni EPISODE_FORMAT.md; las ideas las he juzgado con el manual y
  con las notas del revisor.
- Subjefe caído.
