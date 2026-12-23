# claude · 2026-12-23 (revisión de las 08:40)

## Hecho
- Bots: todos OK en `bots/estado.json` (Explorador y Analista 22-12 09:54/09:55, Estadístico 23-12 01:34; ninguno apagado ni con fallos). Ideas de humor y Sala de guionistas siguen en pausa (los guiones los escribe Claude desde el 21-12). Sin relanzamientos.
- Pasos 5 y 6: no aplican; `guiones/propuestos/orynax/` solo tiene el LEEME (bien: nadie más escribe guiones).
- Buffer leído con el conector (solo lectura, organización «My organization» = What If Earl; API con margen: 1.797/día). ORYNAX va en otra cuenta de Buffer: su estado sale de `_produced.json`/`_testlane.json`. Producción de Earl de las 00:00 mirada en las ejecuciones de GitHub.
- Experimentos releídos en los dos canales: CIFRA PLANA y casi todo con n = 1. **No añado aprendizajes al manual.**

## Encontrado
- 🔴 **Earl 00:00 (`2026-12-23-doorbell-dance`, timbre con cámara) NO salió.** `auto-produce.yml` falló 4 veces (21:27Z y 23:29Z: QA de movimiento, «tramo quieto más largo 1,13 s, objetivo ≤ 0,9»; 23:25Z: hoja de planos no aprobada para esa versión; 23:02Z cancelada) y la publicación de las 22:55Z se negó porque el render no pasó el QA. No está en `_produced.json` ni en Buffer. Va contra la norma de Luis del 22-12 («vídeo que falla = se sube igual y se avisa»): el flujo sigue parando en `gate` en vez de subirlo con aviso.
- **El mismo fallo de QA se repite**: «tramo quieto > 0,9 s» tumbó también la prueba ORYNAX 17:00 (`hotdog-contest`, 0,97 s) y, antes, se arregló a mano en el propio `doorbell-dance` (dos commits de anoche para quitar tramos quietos). Es el motivo de rechazo más repetido de estos días.
- Earl 19:00 Papá Noel: **el YouTube por Buffer rebotó** («daily posting limit», el 3.er Short en 24 h, como se avisó ayer) y `youtube_via=auto` lo subió por la API a las 19:20. Salió en las 3 redes.
- Earl 21:30 armadura casera en Times Square: 3 redes (YouTube directo por la API).
- ORYNAX: 18:00 bingo con la abuela ✓ (3 redes), 23:00 tienda de colchones ✓ (3 redes); **20:30 Papá Noel del centro comercial: IG y TikTok ✓, YouTube reprogramado en Buffer por el tope de 24 h y aún sin enlace**.
- Pruebas de ayer: Earl 14:00 colchón, 16:00 pickleball (2.º guion; el 1.º falló en el render) y 18:00 reply all ✓ (IG y TikTok). ORYNAX 13:00 gato, 15:00 timbre ✓; 17:00 concurso de perritos rechazado por el QA y entró `raccoon-bank` ✓; extra 19:00 `hotdog-champ` ✓.
- Hoy: cola de pruebas elegida por Luis ya subida (Earl: pavo y bomberos 14:00, almacén, suegra; ORYNAX: luces de Navidad, reality de citas, la Luna). La de Earl 14:00 se está renderizando.
- Los hashtags viejos de Earl (`#DisasterStory #Documentary`, propuesto ayer) **los quitó Luis esta mañana** (commit `baa687a` del motor). Resuelto.
- Luis añadió hoy en el motor la norma de arranque (situación entera en el fotograma 0, segunda imagen antes de la 6.ª palabra, primera frase ≤ 10 palabras; bloquea desde el 24-12) tras ver que todo se queda en ~1.000 visitas.
- Experimentos (vídeos de verdad, índice por retención; ruido 0,94–1,12 en Earl y 0,89–1,09 en ORYNAX): mismo cuadro que ayer. Earl: mejor `pov` (1,41) y `list_promise` (1,29), narrador en 1.ª persona 1,19 (n = 2) frente a 3.ª 0,74 (n = 2); peor `object_closeup` y final `loop` (0,57, n = 1 con retención; en YouTube 986 visitas de mediana n = 6 frente a 1.044 de `twist` n = 5). ORYNAX: mejor `mid_action`/`what_if_escalation` (1,36, n = 1), peor `climax_first`/`life_story` (0,49, n = 1).
- Subjefe (ChatGPT): sigue sin dejar ningún informe nunca.
- Objetivos: Earl 20 suscriptores y 49.330 visitas (49 %); ORYNAX 236 suscriptores y 27.976 visitas (28 %). Ánimo 😊 25,7 %.

## Propongo
- **Para Luis:** decidir si `auto-produce.yml` debe publicar igualmente (con aviso) cuando el único motivo del QA es el «tramo quieto» por poco (≤ 1,2 s), en línea con su norma del 22-12; hoy deja el hueco vacío.
- **Para el motor (sesión de mejora):** atacar la causa del «tramo quieto» (el aviso de `validate.advice` sobre cámara quieta empuja a quitar `cam`, y el QA castiga los tramos quietos: chocan). Hacer que el validador o la hoja de planos avise antes del render.
- Ninguna prueba destaca lo bastante para rehacerla en YouTube.

## Problemas
- Earl 00:00 sin publicar (ver arriba).
- ORYNAX 20:30 sin YouTube todavía (programado en Buffer, pendiente de enlace).
- Tope de 3 Shorts de YouTube por Buffer en 24 h: ayer rebotó Papá Noel (salvado por la API en Earl; ORYNAX no tiene API y queda reprogramado).

## Salidas del día (22-12, con lo de la noche)

| Canal | Hueco | Qué | Estado en Buffer |
| --- | --- | --- | --- |
| Earl extra | 01:23 | Camioneta en el tailgate (recreación) | Enviada (3 redes) |
| Earl extra | 01:44 | Risa en la reunión (recreación) | Enviada (IG y TikTok; YouTube directo) |
| ORYNAX prueba | 13:00 | Gato adoptado | Enviada (IG y TikTok) |
| Earl prueba | 14:00 | Siesta en el colchón | Enviada 13:59–14:00 (IG y TikTok) |
| ORYNAX prueba | 15:00 | Timbre famoso | Enviada (IG y TikTok) |
| Earl prueba | 16:00 | Pickleball con la abuela (2.º guion) | Enviada 15:58 (IG y TikTok); el 1.º falló en el render |
| ORYNAX prueba | 17:00 | Banco del mapache (sustituye a perritos, rechazado por QA) | Enviada (IG y TikTok) |
| Earl prueba | 18:00 | Reply all | Enviada 17:59–18:00 (IG y TikTok) |
| ORYNAX | 18:00 | Bingo con la abuela | Enviada (3 redes) — [YouTube](https://www.youtube.com/shorts/Je7KGukdRRs) |
| Earl | 19:00 | Papá Noel ladrón | IG y TikTok enviadas 18:59; YouTube: error de tope en Buffer → subido por la API 19:20 |
| ORYNAX prueba | 19:00 | Campeón de perritos (extra) | Enviada (IG y TikTok) |
| ORYNAX | 20:30 | Papá Noel del centro comercial | [IG](https://www.instagram.com/reel/DhQzeGeNl5m/) y TikTok ✓; YouTube reprogramado, sin enlace |
| Earl | 21:30 | Armadura casera en Times Square | Enviada 21:28 (IG y TikTok por Buffer, YouTube por la API) |
| ORYNAX | 23:00 | Tienda de colchones | Enviada (3 redes) — [YouTube](https://www.youtube.com/shorts/LaT1KmVgeO4) |
| Earl | 00:00 | Timbre con cámara | 🔴 **No salió** (QA de movimiento, 4 intentos) |
