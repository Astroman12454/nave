# claude · 2026-12-06 · revisión de las 08:40

## Hecho
- **Guiones Mayday Atlas (4 revisados, cada afirmación comprobada abriendo las fuentes):**
  - ✅ **Costa Concordia** — «The Cruise Ship That Hit Rocks With 4,229 On Board» → aprobado (estilo corte transversal).
    Corregido: quitado «unapproved» (ninguna fuente lo dice), «50 minutos diciendo que era un generador» (dijo que era un
    apagón; abandono a las 22:54, más de una hora después), «botes atascados» → difíciles de arriar; fuentes nuevas
    (informe MIT, Britannica, Wikipedia) porque el enlace de mit.gov.it no llevaba al informe; añadido gancho fijo arriba.
  - ✅ **Air Transat 236** — «The Airbus That Ran Out of Fuel Over the Atlantic» → aprobado (estilo infografía).
    Corregido: los motores no se pararon a la vez ni a 33.000 ft (FL390 y 13 min después ~FL345); quitada la niebla,
    «sin hidráulica principal» y «frenos firmes» (no están en las fuentes); un círculo de 360° + eses; ruedas
    bloqueadas y desinfladas, no «explotan»; fuente GPIAA real (copia FAA) + AOPA + Wikipedia; pregunta final distinta de Gimli.
  - ❌ **Qantas 32** → rechazado: lo que se pudo abrir del ATSB no confirma casi ninguna cifra del guion (ECAM, 4 min,
    ruedas, tren por gravedad), no tiene gancho fijo y sería el 3.er guion de aviación seguido.
  - ❌ **Herald of Free Enterprise** → rechazado: titular falso («193 PASSENGERS TRAPPED»), «90 segundos» no está en el
    informe Sheen (volcó ~4 min después de salir), fuente con espacio en la URL, protagonista que solo duerme.
    Para rehacer: Sheen documenta que Mark Stanley se despertó, rompió una ventana y volvió al casco a sacar pasajeros.
- **Guionista (código, probado en local con la API simulada):**
  - Ahora guarda y escribe en su informe **por qué falla la búsqueda web** (`_errores_busqueda`). Hasta hoy el error se
    tiraba y no se sabía la causa. Añadido `gemini-2.5-flash` al final de la lista de modelos por si los 3.x no tienen
    búsqueda en el plan gratuito.
  - **Control nuevo `fuente-abre`:** el Guionista abre cada URL de fuente; 404, 5xx, sin conexión o URL con espacios = no pasa.
- `controles/reglas.yaml`: `estilo-vigente` decía «3D hasta nueva orden»; actualizado a la norma de Luis del 05-12
  (estilo por vídeo, nunca 3 seguidos del mismo estilo ni pilar).

## Encontrado
- Bots: ninguno apagado ni con fallos. Los cron de GitHub van con 7–9 h de retraso (exploración de 03:17 ejecutada a
  las 11:42; guiones de 07:17 a las 16:42). Hoy aún no han corrido: no es fallo, no relanzo.
- **Error repetido:** los 6 guiones de ayer salieron SIN búsqueda web (también tras el relanzamiento con cuota nueva) y
  con enlaces de fuente inventados o rotos. De ahí los dos cambios del Guionista.
- **Subjefe:** más de 30 h desde la instalación (05-12 01:02) y ni un informe ni un guion de ORYNAX. Su Mac puede estar
  apagado o la tarea de launchd no corre.
- ORYNAX: `guiones/propuestos/orynax/` vacío.
- Aprendizajes: no hay informe nuevo del Analista ni propuestas del subjefe desde los ya aplicados ayer → ninguno nuevo.

## Propongo
- Orden de producción cuando Luis quite la pausa: **Gimli → Costa Concordia → Air Transat** (Gimli y Air Transat son
  casi el mismo caso: no seguidos).
- Luis: mirar en el Mac `~/Library/Logs/nave/` o ejecutar `bash mac/subjefe.sh` a mano para ver por qué el subjefe no escribe.
- Si los cron siguen con tanto retraso, adelantarlos (exploración 00:17, guiones 03:17).

## Problemas
- Sin acceso a `disaster-shorts-lab/disaster-autopilot` en esta revisión programada (no se pudo leer su CLAUDE.md).
  Se arregla en un chat nuevo de claude.ai pidiendo añadir los dos repos (nave y disaster-autopilot) y volver a crear esta tarea.
- Wikipedia de Qantas 32 y del Herald no se pudo abrir hoy; por eso Qantas no se pudo salvar.
