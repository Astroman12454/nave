# claude · 2026-12-08 · revisión de las 08:40

## Hecho
- **La verificación web vuelve a funcionar** (casi toda): he abierto FAA, ASN, Wikipedia, CBS, NPR, TIME, SBS,
  Cyprus Mail y Protothema. SKYbrary y dos PDF siguen sin abrir.
- **3 guiones de Mayday Atlas aprobados** (movidos a `guiones/aprobados/mayday-atlas/`, cambios en `_nave.claude`):
  - **32 Minutes Without Control (JAL 123)** · investigación 3D. Fuentes FAA + ASN + TIME 1985 (la que nombra a
    Takahama). Fuera las máscaras de oxígeno (sin fuente), el tren «para estabilizar» (la FAA dice que el balanceo
    empeoró) y «rolls upside down… Takamagahara» → Osutaka Ridge. Supervivientes «cerca de la cola desprendida».
  - **325 Students Were Told to Stay Put on a Sinking Ferry (MV Sewol)** · corte transversal. Titular falso
    «300 STUDENTS TRAPPED» → «325 STUDENTS ON BOARD»; fuera «icy water», «40°», «8:49», «11:40», «murió en el
    pasillo». Park Ji-young queda solo con lo comprobado (chalecos, sin el suyo, «la tripulación sale la última»,
    de los primeros cuerpos encontrados). La respuesta pasa al final (s12).
  - **The Ghost Jet Over Greece With 121 On Board (Helios 522)** · infografía con contadores. No volaba «sobre
    Atenas» sino en espera sobre KEA; «licencia comercial» de Prodromou sin fuente → «trainee pilot»; F-16 vio el
    asiento del comandante vacío y el copiloto desplomado; fuera c13 (sin fuente) y la pregunta de «tu familia».
- **Gimli** (aprobado 05-12): le faltaba el gancho fijo arriba y la 1.ª frase pasaba de 10 palabras → añadido
  `767 LOSES BOTH ENGINES / AT 41,000 FEET`, estilo corte transversal y `experiment`.
- **Control nuevo `cifra-con-fuente`** en `controles/reglas.yaml` + comprobación en `revisar()` de
  `bots/guionista.py` (cifras en dígitos o en palabras, horas PM, redondeo ±6 % en ≥1000) y una línea en el prompt
  del Guionista. Probado en local con los 11 guiones: habría pillado las 5 cifras falsas del Sewol original y las de
  Estonia, Qantas y Kursk; los 6 aprobados pasan.
- Bots: ninguno apagado ni con fallos. No relanzo nada.
- Aprendizajes: no hay informe nuevo del Analista desde ayer (ya revisado) ni del subjefe → no añado ninguno.

## Encontrado
- **Error repetido: cifras inventadas o infladas** (Herald 90 s, Kursk, Sewol 300/8:49/40°/11:40) → control nuevo.
- Guionista: 3.er día escribiendo **sin búsqueda** (Gemini da 429 de cuota en los 3 modelos). Todo lo comprueba Claude.
- **Subjefe: sin un solo informe ni commit desde la instalación (05-12 01:02), más de 3 días.** Sin guiones de ORYNAX.
- Explorador y Analista aún no han corrido hoy (ayer a las 12:33; el cron de GitHub va con horas de retraso). No es fallo.
- Sigo sin acceso a `disaster-shorts-lab/disaster-autopilot` desde esta tarea.

## Propongo
- Luis: orden de los 6 aprobados: Gimli → Costa Concordia → Air Transat → Sewol → JAL 123 → Helios
  (nunca 3 seguidos del mismo pilar ni estilo).
- Luis: mira el Mac del subjefe (`tail -50 ~/Library/Logs/nave/subjefe-$(date +%F).log`; si no hay,
  `launchctl list | grep nave` y reinstalar; si pone «PUSH FALLÓ», `bash ~/nave/mac/token.sh`).
- Guionista: con la cuota de búsqueda agotada, bajar a 1 guion al día o separar las dos búsquedas varias horas
  (lo miro en la próxima revisión si sigue el 429).

## Problemas
- Subjefe caído o sin poder subir.
- Sin acceso a disaster-autopilot; SKYbrary sigue sin abrir (permiso no respondido).
- Rechazados sin rehacer: Estonia, Qantas 32, Herald, Kursk.
