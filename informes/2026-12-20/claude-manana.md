# claude · 2026-12-20 (revisión de las 08:40)

## Hecho
- **Sala de guionistas (0/3 a las 00:45) arreglada sin IA:**
  - `poner_stages`: cuando el validador del motor dice «la narración dice X y no se ve: pon "stage": "Y"», la sala lo pone sola en el beat del titular con esa palabra (o el último beat quieto), quita insert/pov/path, cambia walk/run por stand y revalida sin gastar otro intento. Hoy eran 6 de los 15 errores.
  - JSON roto (3.ª vez «Expecting ',' delimiter»): último recurso `json_repair` solo para guiones (`json_ia(reparar=True)`; en ideas no, porque puede perder trozos en silencio). Se instala en `diario.yml` y `guiones.yml`. Si aun así falla, el final de la salida queda en el registro para verlo.
  - Dos tests de la sala que fallaban desde que el motor exige `stage` (escenario renombrado en el test) vuelven a pasar. 32 verdes con el motor.
  - Control nuevo `stage-y-json-reparado-del-guion` en `controles/reglas.yaml`.
- **Ideas de hoy revisadas** (`2026-12-20.json`): 2 nuevas de Claude de temporada («Diary of a Mall Santa, December 23», «POV: Your Christmas Lights Are Visible From Space») y recomendación en `revision_claude`.
- **Un aprendizaje** en los dos manuales: narrar en «you»/«I», no en tercera persona (los 3 vídeos en 3.ª persona son los más flojos de los dos canales; marcado como experimento).
- Sin relanzamientos: los bots de hoy aún no han corrido (Explorador/Analista ~09:00) y la sala ya corrió a las 00:45.

## Encontrado
- **Las dos series del videojuego tienen la MISMA lista de ideas** (`ideas/serie/2026-12-19-videojuego.json` igual en los dos repos). Anoche Earl (00:00) y ORYNAX (23:00) sacaron los dos «el perrito de gasolinera de las 3 AM» con una hora de diferencia. Hoy ORYNAX cogerá la seta brillante (la primera sin usar en su lista), que Earl publicó ayer a las 21:30, y luego los dos canales irán a la par con la muestra del almacén, el burrito y el chicle.
- Earl 19-12: los 3 vídeos de verdad salieron en las 3 redes (Buffer: enviados). Pruebas de Earl: **14:00 y 16:00 perdidas** por guion inválido en 7 intentos (Gemini): tercer y cuarto hueco de Earl perdidos así en 48 h. La de 18:00 salió al tercer intento (las dos primeras, rechazadas por la revisión visual).
- ORYNAX 19-12: los 3 de verdad publicados (enlaces en su `_produced.json`). Prueba 15:00: TikTok sí, Instagram «stuck processing». Prueba 17:00 en «scheduled» sin confirmar.
- Experimentos (producción, ≥ 24 h, todo n=1–2 salvo spiral):
  - Earl: mejor `list_promise` + `what_if_escalation` (1,19); `spiral` ya tiene 5 con YouTube y queda en 1,00 (ayer 0,65: se ha igualado). Peor `object_closeup` + `loop` (0,30) y narrador en 3.ª persona (0,66).
  - ORYNAX: mejor `absurd_question` + `diary` + `loop` (1,19) y `bold_claim` + `story` (1,17); peor `list_promise` + `fake_ad` (0,45) y `climax_first` + 3.ª persona (0,57).
  - Pruebas: solo 2 con datos en Earl (pov_paranoia, 17 % visto en TikTok). Nada destaca para rehacer en YouTube.
  - TikTok sigue en 12–17 % visto (3–5 s) en Earl: el primer segundo sigue siendo el problema.
- Subjefe (ChatGPT): sigue sin informes y sin ideas de ORYNAX (las últimas, del 16-12).

## Propongo
- **Para Luis (decisión):** separar las ideas de la serie por canal. Si quieres, en la próxima producción de cada canal que se escriba una lista propia para ORYNAX (cosas de mapache: la lata de la basura que brilla, el donut del contenedor, la comida de gato…) y Earl siga con la suya. Yo no toco los repos de los canales.
- **Motor (pruebas de Earl):** que `testlane` aplique sin IA lo mecánico antes de gastar intento, igual que hace ya la sala de la nave (`poner_stages`, partir beats de más de 11 palabras, quitar `on` que no está en la frase). Lo propuse ayer y hoy han caído otros 2 huecos.
- `loop` como final por defecto en YouTube (mejora 3 del 19-12): en Earl el único medido va en 0,30, en ORYNAX el mejor (1,19). Todavía no hay datos para cambiarlo; vigilar.

## Problemas
- El Buffer de ORYNAX no se ve desde esta sesión: su estado sale de `_produced.json`.
- No pude actualizar el clon local de ORYNAX (git pull se colgó); usé su `_produced.json` y `_testlane.json` por la API y el informe de experimentos con los datos de las 02:22.
- Mac del subjefe: más de 2 semanas sin informes.

## Salidas del día

### 19-12 (ayer)

| Canal | Hueco | Qué | Estado en Buffer |
| --- | --- | --- | --- |
| Earl (resubida) | 11:01 · 12:02 | Cita con zaza · White Elephant a YouTube | Enviadas |
| ORYNAX prueba | 13:00 | Checkout King | Publicada (IG y TikTok, según `_produced.json`) |
| Earl prueba | 14:00 | — | **Perdida**: guion inválido en 7 intentos |
| ORYNAX prueba | 15:00 | Banned Gyms | TikTok enviado; **Instagram en error** («stuck processing») |
| Earl prueba | 16:00 | — | **Perdida**: guion inválido en 7 intentos |
| ORYNAX prueba | 17:00 | Checkout SWAT (2.º intento) | Programada, sin confirmar |
| Earl prueba | 18:00 | Space Wi-Fi (3.er intento) | Enviada 17:57 (IG y TikTok) |
| ORYNAX | 18:00 | Button King | Publicado (3 redes) |
| Earl | 19:00 | Borracho en el vuelo a Vegas | Enviado (IG, TikTok; YouTube directo) |
| ORYNAX | 20:30 | Multa del camino de entrada | Publicado (3 redes) |
| Earl | 21:30 | Seta brillante → héroe | Enviado (3 redes por Buffer) |
| ORYNAX | 23:00 | Perrito de gasolinera → héroe | Publicado (3 redes) — [YouTube](https://www.youtube.com/shorts/UpXnVBRp_Hw) |
| Earl | 00:00 | Perrito de gasolinera → héroe | Enviado (IG, TikTok; YouTube directo) |

### 20-12 (hoy, a las 08:45)

| Canal | Hueco | Estado |
| --- | --- | --- |
| ORYNAX prueba | 13:00 · 15:00 · 17:00 | Pendientes |
| Earl prueba | 14:00 · 16:00 · 18:00 | Pendientes |
| ORYNAX | 18:00 · 20:30 · 23:00 | Por producir |
| Earl | 19:00 · 21:30 · 00:00 | Por producir (nada programado aún en Buffer) |
