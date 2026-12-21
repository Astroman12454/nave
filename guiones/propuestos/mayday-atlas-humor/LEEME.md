# Aquí ya no hay ideas ni guiones de las IAs gratuitas

**Norma de Luis (21-12-2026): «a partir de ahora los guiones los generas tú (Claude); las IAs gratis no hacen buenos guiones».**

- La idea, la premisa y el guion de cada vídeo los escribe **Claude** en la propia producción (vídeos de verdad) y en la tarea diaria
  «Guiones de las pruebas» (pruebas de TikTok e Instagram, cola `episodes/cola/` de cada canal). No busques aquí una premisa: escríbela tú
  con lo que Luis quiere (principio del `CLAUDE.md` del motor, «Humor de Earl» y «Qué ideas elige Luis para el humor»).
- Lo que propusieron los bots y ChatGPT hasta el 21-12-2026 está en `guiones/archivo/` (solo para no repetir temas).
- Los bots Ideas de humor y Sala de guionistas están en pausa, y el subjefe ya no propone guiones.
- `foco-us_satire.json` (banco «What if…» escrito por Claude y aprobado por Luis el 14-12-2026) sí vale como lista de ideas.

---

## Antes del 21-12-2026 (archivo)

# Ideas y borradores de Earl (para las producciones «Mayday Atlas – humor»)

- `AAAA-MM-DD.json`: 6 premisas al día del bot **Ideas de humor**.
- `borradores/AAAA-MM-DD/*.json`: hasta 3 **guiones completos** de la **sala de guionistas** (juez + guionista + revisor con IAs
  gratuitas), ya en el formato del motor, con:
  - `episode`: el episodio listo para `episodes/` (falta construir sus escenarios nuevos).
  - `sets_nuevos`: cada escenario 3D nuevo descrito entero (paredes, techo, exteriores) para construirlo en el motor.
  - `errores`: lo que aún dice el validador real del motor (los escenarios nuevos «no existe» ya están descontados).
  - `estado`: «listo para Claude» · «falta fuente» (solo fallan los datos citados) · «revisar humor» · «con errores».
  - `revisor`: nota del humor (1–10), problemas y arreglos.

**Producción: parte de un borrador si hay uno bueno.** Elige el mejor (estado y nota), arregla sus errores y fuentes, sube el nivel
del humor si hace falta, construye sus `sets_nuevos` y añade `"usado_por": "<episode_id>"` al JSON del borrador para que otra
producción no lo repita. Si ninguno vale, elige una premisa como siempre. Las normas del motor y de Luis mandan sobre el borrador.
