# claude · 2026-12-09 · revisión de las 08:40

## Hecho
- **2 guiones de Mayday Atlas reescritos y APROBADOS** (los dos llegaron sin búsqueda web por el 429 de Gemini;
  cada afirmación comprobada abriendo la fuente):
  - **The Button That Blew Up Chernobyl Reactor 4** (tierra · investigación 3D · ~45 s). Fuentes: IAEA INSAG-7
    (la URL buena; la del Guionista daba 404) y History.com (Higginbotham). Corregido: a la 01:23 la potencia era
    200 MW, no 30 (los 30 MW fueron a las 00:28); el AZ-5 lo pulsó Toptunov, no Akimov; «7 segundos», «Dyatlov ordena
    el apagado» y «se niega a creerlo» sin fuente → fuera; plano estático cambiado.
  - **5 US Missiles on the Screen, and One Soviet Officer Had to Answer** (Petrov 1983 · Guerra Fría · corte
    transversal · ~44 s). Fuentes: Britannica, RFE/RL, APS News, GlobalSecurity (la de Arms Control daba 404).
    Corregido: «Minuteman» y «15 minutos para el impacto» sin fuente; «el radar confirmó que era el sol» mezclaba
    dos hechos; «Petrov se quedó callado» es falso (informó de un fallo del ordenador); plano con foto real → recreación.
- **Control nuevo `accion-con-fuente`** en `controles/reglas.yaml` + comprobación en `revisar()` de
  `bots/guionista.py`: toda escena que nombra al protagonista lleva afirmación con fuente. Probado en local: el
  Chernobyl original habría fallado en s2, s7 y s13; los 8 aprobados pasan. Añadidas al prompt del Guionista las dos
  normas (no atribuir a uno lo que hizo otro; ningún plano con foto real de una persona).
- No relanzo nada: la exploración de hoy aún no ha corrido, pero el cron lleva días llegando entre las 11:23 y las 14:13;
  ayer el relanzamiento y el cron corrieron los dos (gasto doble de cuota de Gemini). Lo miro a las 13:40.
- Aprendizajes: ninguno nuevo. El informe del Analista (Canyon Boulder) repite el contador en pantalla, que ya está en
  el manual desde el 07-12; el subjefe no ha dejado propuestas.

## Encontrado
- **Subjefe: más de 4 días sin un solo informe ni commit** desde la instalación (05-12 01:02).
- **Gemini sin cuota**: el Guionista lleva 4 días escribiendo sin búsqueda (429) y el Analista solo pudo analizar
  1 de 4 vídeos (503/429). Todo lo que sale de ahí trae datos sin comprobar; hoy 2 de 2 guiones tenían errores de hecho.
- Fallo menor del revisor: «fifty-fifty» se lee como la cifra 100 (lo esquivé escribiendo «50 percent»).
- Sigo sin poder añadir disaster-shorts-lab/disaster-autopilot a la sesión (no hay herramienta para añadir repos
  en esta tarea), así que no he podido releer su CLAUDE.md.

## Propongo
- Luis: revisar el Mac del subjefe (`tail -50 ~/Library/Logs/nave/subjefe-$(date +%F).log`; si no hay,
  `launchctl list | grep nave`; si pone «PUSH FALLÓ», `bash ~/nave/mac/token.sh`).
- Gemini: o una clave nueva de AI Studio para el Guionista (separada de la del Analista), o pasar el Guionista a 1 guion
  cada 2 días. Necesito que Luis elija; no cambio horarios ni claves sin él.
- Orden de producción: Gimli → Costa Concordia → Air Transat → Sewol → JAL 123 → Helios → Chernobyl → Petrov.

## Problemas
- Subjefe caído (sin guiones de ORYNAX: `guiones/propuestos/orynax/` vacío).
- Cuota de Gemini agotada (Guionista y Analista).
- Rechazados sin rehacer: Estonia, Qantas 32, Herald, Kursk.
