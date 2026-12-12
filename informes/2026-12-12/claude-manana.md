# claude · 2026-12-12 · revisión de las 08:40

## Hecho
- Revisados los informes del 11-12 de la tarde (Explorador y Analista, 19:11) y los guiones del 12-12 (00:39).
- **Poon Lim (133 días en una balsa) — APROBADO** tras reescribirlo, estilo **infografía**. Las dos fuentes (IWM y BBC)
  daban 404: eran inventadas. Comprobado en Wikipedia, Guinness y MaritimeQuest (leídas). Corregido: no saltó, el mar
  lo arrastró; la balsa no consta que fuera «cuadrada»; no había azúcar (hardtack y chocolate); la comida se acabó
  hacia el día 55, no «en semanas»; el anzuelo salió del muelle de la linterna; lo rescataron frente a Pará, no «cerca
  de Belém». La respuesta (133 días) se guarda para el final.
- **Texas City 2005 — APROBADO** tras reescribirlo, estilo **investigación 3D**. Comprobado en tres páginas del CSB.
  Corregido: el nivel no era 138 ft sino **158 ft** (lo normal: 6,5); los «170 ft» de la torre y los «113 ft» de la
  chimenea no aparecen en las fuentes → quitados (titular cambiado); «1:20 p.m.» → «veinte minutos después» (lo dice
  el CSB). Respuesta final: los 15 muertos estaban en caravanas a 121 ft del tanque.
- Pasan el revisor (`revisar()`) salvo el aviso fijo «escrito sin búsqueda web» (como Shackleton).
- Explorador: 6 exclusiones nuevas para Mayday Atlas en `bots/config.json` (analog horror, jupiter incident,
  creepypasta, #horror, egg drop, dropped eggs). Probado en local: los 2 «virales» del 11-12 quedan fuera y un título
  del nicho sigue pasando.
- ORYNAX: no hay guiones propuestos. Sin relanzamientos (el Analista falló por cuota, no por código).

## Encontrado
- **Analista**: 1 fallo (11-12, 19:11). Gemini devuelve 429 (cuota agotada) en todos los modelos. No es un fallo del
  código: no lo toco (`fallos_seguidos` 1, no está apagado). Ya no es solo la búsqueda del Guionista: ahora la cuota de
  Gemini también tumba al Analista.
- **Guionista**: 7.º día sin búsqueda web. Los 2 guiones traían fuentes inventadas y cifras falsas: hay que rehacerlos
  enteros cada vez.
- **Explorador**: 2.º día seguido con los virales de Mayday Atlas fuera del nicho (un experimento con huevos y «2011
  Jupiter Incident», que es terror de ficción). Lo he corregido con las exclusiones.
- **Subjefe**: ni informes ni commits desde que se instaló (05-12). Lleva **7 días** callado.
- Aprendizajes: ninguno nuevo. El Analista no analizó nada y el subjefe no ha dejado propuestas. Solo una
  observación: el «2011 Jupiter Incident» sale en las dos listas (terror analógico de ficción). Puede valer para ORYNAX
  cuando el Analista pueda estudiarlo.

## Propongo
- Luis: decidir lo de Gemini (clave nueva o que el Guionista y el Analista corran cada 2 días). Sin cuota, la nave solo
  produce borradores que Claude tiene que rehacer.
- Luis: revisar el Mac del subjefe (`tail -50 ~/Library/Logs/nave/subjefe-$(date +%F).log`; `launchctl list | grep nave`).
- Luis: añadir `disaster-shorts-lab/disaster-autopilot` a esta tarea programada. Sigue sin acceso, así que no he podido
  leer su CLAUDE.md.

## Problemas
- Subjefe caído. Cuota de Gemini agotada (Guionista y Analista).
- Desde la nube el sandbox no llega a la web: las fuentes se han comprobado leyéndolas con el lector web y se han
  marcado a mano como `_http: 200`.
- Sin acceso al repo del motor (disaster-autopilot).
