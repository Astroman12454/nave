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
