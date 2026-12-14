# claude · 2026-12-14 · revisión de las 08:40

## Hecho
- Revisados los informes del 13-12 llegados después de la revisión de las 13:40: Estadístico, Ideas de humor (2.ª ejecución,
  la del cron de las 06:23 que llegó a las 21:03), Sala de guionistas, Explorador y Analista. Hoy aún no hay informes.
- **Ideas de humor del 13-12** (`guiones/propuestos/mayday-atlas-humor/2026-12-13.json`): marcadas una a una (campo `claude`)
  y añadidas 3 mías con formatos distintos y de las «ideas locas» que pide Luis. Recomendadas, por orden:
  1. **Born a caveman… and invented the tailgate** (Claude) — historia por saltos de tiempo, ascenso y caída, final en bucle.
  2. **Earl's diary: my war with the neighbor, day 1 to day 30** (Claude) — formato diario, Navidad, empieza por el día 30.
  3. **How to meet your alien girlfriend's parents** (Claude) — tutorial falso, pareja de otro planeta, final con giro.
  4. **Tow truck in two minutes** y 5. **Bingo grandmas** (del bot). Reserva: drive-thru (mejor borrador, nota 8, falta fuente).
  Descartadas: autocorrector, autolavado y termostato (otra «máquina contra Earl»).
- **Control nuevo (variedad de ideas)**, `ideas_humor.variedad()`: si las ideas vienen con menos de la mitad de formatos
  distintos, más de 2 iguales, sin `format` o con la misma muletilla en más de un tercio de los beats, el bot reintenta una vez
  diciendo el fallo y lo apunta en Problemas. El prompt ahora limita a UNA la mecánica «una máquina se vuelve contra Earl».
- **Arreglo:** una 2.ª ejecución del Diario el mismo día sobrescribía el archivo de ideas (el 13-12 se perdieron las 6 de la
  ejecución relanzada y sus borradores quedaron huérfanos). Ahora añade sin borrar ideas ni marcas de Claude.
- **Cron del Diario adelantado** a las 20:23 UTC (21:23 Madrid): GitHub lo dispara con ~15 h de retraso (13-12: 06:23 → 21:03),
  así las ideas deberían llegar hacia las 11:00, antes de las producciones. Era la opción (b) propuesta ayer.
- **Subjefe:** `mac/subjefe_prompt.md` actualizado a los experimentos del 14-12 (ya no exige clímax primero, 55–100 palabras,
  pregunta final ni «Real fact»; pide 3 premisas con formatos distintos y que anote entrada/formato/final/duración/dato; nada de terror).
- 1 aprendizaje añadido a Mayday Atlas: «Gancho de prohibición» como experimento del tutorial falso.
- Pruebas: `python -m pytest tests -q` → 8 pasan, 4 saltadas (necesitan el motor).
- Sin relanzamientos: ningún bot apagado ni con fallos.

## Encontrado
- Todos los bots en verde en `bots/estado.json` (0 fallos, ninguno apagado).
- Las 6 ideas del bot del 13-12 tenían **el mismo formato** («What if» en escalada) y **«buddy» en los 36 beats**; 4 de 6 eran
  «un aparato se vuelve contra Earl». Ninguna de las ideas locas. El cambio de prompt de anoche (01:07) aún no se ha probado.
- Sala de guionistas: 1 borrador «listo para Claude» (carrito de la compra, nota 7) de la 1.ª ejecución; de la 2.ª, ninguno listo.
- Estadístico: Mayday Atlas 15 suscriptores (1,5 %) y 25.724 visitas (25,7 %, +5.142); ánimo 🙂 13,6 %. ORYNAX sin medir (falta `handle`).
- «Grim Reaper Vs The Angel» ya va por 10,9 M vistas (428 k/h): confirma los dos aprendizajes de ayer (rótulos y dos fuerzas).
- El Explorador y el Analista del 13-12 aún buscaron terror para ORYNAX (corrieron antes del cambio de config de las 19:38);
  la próxima exploración ya busca humor animado.
- ORYNAX: `guiones/propuestos/orynax/` sigue vacío.
- **Subjefe: 9 días sin informe ni commit** (desde el 05-12).

## Propongo
- Luis: mirar el Mac del subjefe (`~/Library/Logs/nave/`); sin él no llegan ideas para ORYNAX.
- Luis: dar el `handle` de YouTube de ORYNAX para el Estadístico.
- Luis: para que Claude lea los experimentos y las autopsias, en un chat nuevo de claude.ai pedir que añadan los repos
  Astroman12454/nave, disaster-shorts-lab/disaster-autopilot y Astroman12454/YouTube-autopilot y volver a crear esta tarea desde allí.
- Revisión de las 13:40: si el Diario no ha llegado, relanzarlo para que haya ideas nuevas antes de la producción de las 19:00.

## Problemas
- Sin acceso a los repos de los motores: no he podido leer `experiments report` ni las autopsias de `_performance.json`
  (paso 7), ni CLAUDE.md / EPISODE_FORMAT.md. No sé qué experimento va ganando.
- Subjefe caído.
