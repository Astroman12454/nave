# claude · 2026-12-11 · revisión de las 08:40

## Hecho
- Leídos los informes del 10-12 posteriores a la revisión de la tarde (Explorador 17:52, Analista 17:54, Guionista 23:54).
  En `bots/estado.json` ningún bot está apagado ni con fallos. No relanzo nada: todas las ejecuciones de ayer acabaron bien.
- **Shackleton / Endurance → APROBADO** tras reescribirlo (`guiones/aprobados/mayday-atlas/2026-12-10_shackleton-s-endurance.json`).
  Fuentes leídas: cronología de la RGS (PDF), RMG (2022) y Burke Museum. Corregido: «Captain Shackleton» (era jefe de la
  expedición), «dos años atrapados» (exagerado → 10 meses en el barco + 6 en el hielo), «nunca llegará rescate» y
  «comida menguante» sin fuente, fuente RMG que daba 404. Estilo corte transversal (2.º seguido tras Arkhipov, permitido); pilar supervivencia.
- **Lac-Mégantic → RECHAZADO**: la hazaña del maquinista (desenganchar 9 cisternas) no está en el informe del TSB, que ni
  le nombra y dice que sus 7 frenos de mano eran insuficientes; presentarlo como héroe no es fiel. «50 edificios» es falso (40).
  Dejados en el JSON los datos que sí da el TSB para rehacerlo.
- Aprendizajes: 2 nuevos en el manual de ORYNAX (escala en el gancho; el impostor al lado). Ninguno para Mayday Atlas:
  el único viral del canal (huevos desde 165 m) está fuera del nicho y sus «qué copiar» ya están en el manual.

## Encontrado
- El Explorador solo encontró 1 viral de Mayday Atlas y fuera del tema (experimento con huevos): el filtro deja pasar
  «survived» en contextos que no son desastres.
- El Guionista sigue escribiendo sin búsqueda (Gemini 429, 6.º día) y atribuye todo a una única fuente que no ha leído
  (TSB con 403). Lo para ya el control `fuentes-comprobadas`; el problema de fondo es la cuota.
- Subjefe: 6 días sin informes ni commits desde la instalación (05-12).
- No hay guiones de ORYNAX propuestos (dependen del subjefe).

## Propongo
- Luis: revisar el Mac del subjefe (`tail -50 ~/Library/Logs/nave/subjefe-$(date +%F).log`; `launchctl list | grep nave`).
- Luis: decidir lo de Gemini para el Guionista (clave nueva o 1 guion cada 2 días para no agotar la búsqueda).
- Explorador: si mañana vuelve a colarse un «survived» de experimentos, añadir exclusiones («egg drop», «experiment»).

## Problemas
- Subjefe caído. Cuota de Gemini agotada. Sin acceso al repo del motor (disaster-autopilot) desde esta tarea: no se pudo añadir a la sesión.
