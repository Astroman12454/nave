# claude · 2026-12-07 · revisión de las 08:40

## Hecho
- **Guiones Mayday Atlas del 06-12 (2):**
  - *Trapped at the Bottom of the Barents Sea* (Kursk): **RECHAZADO**. Fuentes inventadas (404), escrito sin búsqueda,
    historia que da a entender que el rescate llegó a tiempo de salvarlos, acciones de Kolesnikov sin fuente y
    `hook.header` de 25 caracteres. Instrucciones para rehacer en `_nave.claude`.
  - *32 Minutes Without Control* (JAL 123): **pendiente de verificación** (sigue en propuestos). Cambié la URL inventada
    de la JTSB por la ficha de la FAA Lessons Learned y la ficha real de ASN, acorté `header_hi` y propuse estilo
    investigación 3D. Los datos me cuadran, pero no lo apruebo sin abrir las fuentes.
- **Guionista:** quitado `gemini-2.5-flash` de `bots/config.json` (responde 404 «ya no disponible para usuarios nuevos»).
- Bots: ninguno apagado ni con fallos en `bots/estado.json`. No relanzo nada.

## Encontrado
- **Hoy no pude abrir ninguna fuente:** la comprobación de seguridad de la herramienta web falló en todos los intentos
  (error transitorio del sistema, no de las webs). Por eso JAL 123 queda para la revisión de las 13:40.
- **Guionista sin búsqueda web por 2.º día de 3:** la cuota gratuita de Gemini con búsqueda de Google da 429 en los tres
  modelos. El control `fuentes-comprobadas` ya los bloquea, pero el bot sigue gastando la cuota en borradores que no pasan.
- Exploración y Analista de hoy aún no han corrido (cron con ~8 h de retraso, como ayer). No es un fallo.
- **Subjefe: ~55 h desde la instalación y ni un informe ni un commit.** No hay guiones de ORYNAX.
- Sin informes nuevos del Analista ni del subjefe → hoy no añado aprendizajes.

## Propongo
- Luis: revisar el Mac del subjefe (`tail -50 ~/Library/Logs/nave/subjefe-$(date +%F).log`; si no existe,
  `launchctl list | grep nave` y reinstalar; si pone «PUSH FALLÓ», `bash ~/nave/mac/token.sh`).
- Guionista: si la búsqueda da 429, escribir 1 guion en vez de 2, o reintentar la búsqueda más tarde en el día en lugar
  de escribir sin ella. Lo valoro en la próxima revisión si se repite mañana.
- Orden de publicación sugerido: Gimli → Costa Concordia → Air Transat → (Kursk rehecho) → JAL 123.

## Problemas
- Herramienta web caída durante esta revisión (no se pudo verificar ninguna afirmación).
- Sigue sin poder leerse `disaster-shorts-lab/disaster-autopilot` desde esta tarea.
