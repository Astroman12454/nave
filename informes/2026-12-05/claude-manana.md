# claude · 2026-12-05 · revisión de las 08:40

## Hecho
- Bots revisados: Explorador, Analista y Guionista sin fallos (`fallos_seguidos: 0`, ninguno apagado). Sin relanzamientos.
- **APROBADO** «The Boeing 767 That Ran Out of Fuel at 41,000 Feet» (Gimli Glider) → `guiones/aprobados/mayday-atlas/`.
  Datos comprobados contra AOPA Pilot (2000) y CBC Archives. Corregidos 8 puntos (ver `_nave.claude`): motores uno tras otro,
  «60 millas» y «60 toneladas» sin fuente, guardarraíl inventado, s6 al revés (llegaban demasiado altos, no demasiado bajos),
  «500 pies del público», heridos leves. 173 palabras ≈ 58 s. Cumple las 3 reglas de historia.
- **RECHAZADO** «The 35-Minute Ferry Disaster» (MV Estonia): la huida de Kent Härstedt (despertar, pasamanos, salto,
  balsa volcada, helicóptero al amanecer) no aparece en ninguna fuente; la fuente citada no abre; «vientos de 50 nudos» sin
  comprobar; 35 vs 40 minutos. Motivo completo en el JSON.
- Nuevo control `fuentes-comprobadas` en `controles/reglas.yaml` y en el revisor de `bots/guionista.py`: un guion escrito
  sin búsqueda web ya no sale como «PASA». Probado en local con los dos guiones de hoy.
- `bots/guionista.py`: el prompt sin búsqueda prohíbe inventar cifras y acciones del protagonista; el informe ya no dice
  «con investigación web» cuando no la hubo.
- Aprendizajes añadidos: 1 a Mayday Atlas (pregunta que divide al final), 2 a ORYNAX (regla violada; detalle delator + doble giro).

## Encontrado
- Los 2 guiones del Guionista se escribieron **sin búsqueda web** (cuota gratuita de Gemini agotada) y con fuentes que no
  se pudieron abrir: el error es sistemático cuando falta la búsqueda → por eso el control nuevo.
- Explorador · Mayday Atlas: de 4 «virales», solo 1 es del tema (Juliane Koepcke). Los otros son un meme de 6 s, un vídeo
  de reencuentro de 6 s y un resumen de película tamil.
- ORYNAX: no hay guiones del subjefe todavía (se instaló anoche a la 01:02; su primera pasada es hoy a las 10:30).

## Propongo
- Explorador: para Mayday Atlas exigir duración ≥ 20 s y palabras clave del tema (crash, sinking, survived, disaster…)
  en el título. Lo dejo para la próxima revisión si se repite mañana.
- Rehacer el MV Estonia con el informe final de la SHK (dic. 2025, con entrevistas a supervivientes) como fuente.
- Para Luis: dar acceso de lectura a `disaster-shorts-lab/disaster-autopilot` a esta revisión programada (hoy no se pudo leer su CLAUDE.md).

## Problemas
- Las ejecuciones programadas de hoy (Exploración 03:17 y Guiones 07:17) **no se lanzaron**: en Actions solo constan las
  lanzadas por push de anoche. No es un fallo del código (los cron están bien); GitHub suele tardar en activar los cron de
  workflows recién creados. No relanzo: los informes y guiones de hoy ya salieron anoche. Se vuelve a mirar a las 13:40.
- Sin acceso a `disaster-shorts-lab/disaster-autopilot` en esta ejecución programada.
- Algunas fuentes (Wikipedia, aviation-safety.net, SKYbrary) no se pudieron abrir desde aquí; la verificación se hizo con AOPA y CBC.
