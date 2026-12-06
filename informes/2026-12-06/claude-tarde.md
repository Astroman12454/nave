# claude · 2026-12-06 · revisión de las 13:40

## Hecho
- **Explorador (código, probado en local con la API simulada):** si un canal se queda con 0 virales en 72 h, repite la
  búsqueda con una ventana de 7 días (`ventana_ampliada_horas: 168` en `bots/config.json`), y el informe dice ahora
  cuántos candidatos hubo y por qué se descartó cada uno (duración, idioma, tema, pocas vistas).
- **Control nuevo `explorador-sin-virales`** en `controles/reglas.yaml`.
- **Aprendizajes ORYNAX (2)** en el manual: «daño en el cuerpo sin sangre» y «capas que se abren» (formato repetido:
  2 vídeos del mismo canal en el top). El análisis de Rick & Morty repite el «glitch en el golpe» ya añadido el 05-12.
- Guiones: no hay nuevos en `propuestos/` (ni de Mayday Atlas ni de ORYNAX). Los 3 rechazados siguen esperando rehacerse.

## Encontrado
- Bots: ninguno apagado ni con fallos. Exploración de hoy hecha a las 11:23 (cron con ~8 h de retraso).
- **Mayday Atlas: 0 virales hoy** (ayer 2, y ninguno del tema). El Analista solo estudió ORYNAX. Sin el diagnóstico no
  se sabía si era el filtro de tema o que no hubo nada con 50.000 vistas en 72 h → de ahí el cambio del Explorador.
- Guionista: el cron de 07:17 aún no ha corrido (ayer corrió a las 16:42). Es retraso de GitHub, no fallo: **no relanzo**
  (ayer el relanzamiento y el cron acabaron corriendo los dos).
- **Subjefe: más de 36 h desde la instalación y ni un informe ni un commit.** Su script escribe un informe incluso cuando
  Codex falla, así que lo más probable es que no se esté ejecutando (Mac apagado o dormido, launchd sin cargar) o que
  falle antes (`git pull`) o al subir (token).
- ORYNAX: 6 de 10 virales vuelven a ser animación 2D en hindi.

## Propongo
- Luis: en el Mac, `tail -50 ~/Library/Logs/nave/subjefe-$(date +%F).log`. Si no existe, la tarea no corre:
  `launchctl list | grep nave` y volver a lanzar el instalador. Si pone «PUSH FALLÓ»: `bash ~/nave/mac/token.sh`.
- Adelantar los cron (exploración 00:17, guiones 03:17) para que lleguen a la revisión de las 08:40 pese al retraso.
- Confirmar el idioma de ORYNAX para filtrar la animación en hindi.

## Problemas
- Sigue sin acceso a `disaster-shorts-lab/disaster-autopilot` en esta tarea programada (no se pudo leer su CLAUDE.md).
  Se arregla en un chat nuevo de claude.ai pidiendo añadir los dos repos (nave y disaster-autopilot) y volver a crear esta tarea.
