# Manual · ORYNAX

**Desde el 13-12-2026 (Luis): Shorts de HUMOR en 3D de dibujos protagonizados por Rocco**, en inglés, para público de EE. UU.
El terror creepypasta queda archivado (abajo, solo como referencia).

## Reparto (Luis, 13-12-2026)

| Quién | Qué hace en ORYNAX |
| --- | --- |
| Luis | Aprueba. Con la aprobación por defecto, un vídeo sale salvo que diga «no» |
| Claude | **Produce**: elige la idea, escribe el episodio, construye escenarios, renderiza, revisa el QA, publica y avisa a Luis (como en Mayday Atlas) |
| ChatGPT (subjefe) | Desde el 21-12-2026 **ya no propone ideas ni guiones** (Luis: los guiones los escribe Claude, también los de las pruebas de TikTok e Instagram). Antes dejaba ideas y un guion en `guiones/propuestos/orynax/`. No escribe en el repo de ORYNAX, no renderiza ni publica |
| Bots | Explorador: virales de humor animado para ORYNAX. Analista y Estadístico: igual que en Mayday Atlas |

## Rocco

- Mapache caótico: sudadera turquesa, pañuelo naranja, cola anillada. Voz **Puck**. Narra de tú al espectador.
- No es Earl (Earl es de Mayday Atlas): ideas, historias y escenarios propios; nunca la misma idea en los dos canales.

## Cómo es un guion de ORYNAX

Mismas normas de humor que el motor común (CLAUDE.md y `cutaway/EPISODE_FORMAT.md` de disaster-shorts-lab/disaster-autopilot):
- Situación absurda y cotidiana en EE. UU. llevada al extremo («What if…», actualidad: Navidad, Super Bowl, Hacienda…).
- **Experimentos (Luis, 14-12-2026: «probar mil cosas para ver qué se hace viral»):** la entrada, el formato, el final, la duración (15–45 s)
  y si hay dato real o no los decide en cada vídeo `python -m cutaway.engine.experiments plan` del motor (`cutaway/experiments.json`).
  Ya no son obligatorios el clímax primero, los 55–100 palabras, la pregunta final ni el «Real fact». Las ideas propuestas deben ser
  variadas en formato y mecánica de chiste.
- **Duración (Luis, 25-12-2026, NORMAS.md §18 del motor; manda sobre los 15–45 s del 14-12):** 40–60 s (100–160 palabras), premisa que le
  pasa a todo el mundo y el absurdo como consecuencia, un motivo para comentar dentro del vídeo y nunca la misma premisa que Earl.
- Un remate en cada frase. Primera frase corta (≤12 palabras).
- Si lleva pregunta final: abierta, **nunca de dos opciones**. Si lleva dato real: con fuente y que tenga que ver con la historia.
- Escenarios 3D de dibujos hechos para la historia, completos (4 paredes, techo, exteriores), sin repetir los de los 3 vídeos de humor anteriores.
- Cámara dinámica por beat (whip, orbit, spin, track, crane, dutch, vertigo); tamaños reales, nada flota ni atraviesa nada.

## Producción

- Repo: Astroman12454/YouTube-autopilot, carpeta `motor/` (motor común; lo propio de ORYNAX es `motor/channel.json` y `motor/episodes/`).
- Render con `bash scripts/dev/launch_render.sh episodes/<id>.json` desde `motor/`; publicación con `motor-publish.yml` (Buffer de ORYNAX).
- Vídeo de prueba aprobado por Luis (13-12-2026, «My Trash Can Called the Cops on Me»). Desde el 14-12: **3 vídeos al día**, salidas
  **18:00, 20:30 y 23:00** (Madrid), con producciones programadas de Claude («ORYNAX – humor HH:MM») y aprobación por defecto.

## Aprendizajes de virales (humor, desde el 13-12-2026)

- 2026-12-15 · **Escala que se encoge (1.000 → 100 → 10 → 1 → 0):** cada cifra es un remate y el espectador se queda para oír la del
  cero, donde va el giro. Con Rocco, en gamberro y con un sitio por cifra, nunca tierno. Una sola muestra: es un experimento
  (hay una idea lista en `guiones/propuestos/orynax/2026-12-15.json`).
  [Tuck & Pocket, 184 k vistas, 74 likes por mil](https://www.youtube.com/shorts/J84Y1iTVCJg)
- 2026-12-16 · **Dos aprendizajes comunes con Earl** (detalle y cifras en `manuales/mayday-atlas.md`): abrir con «gesto mínimo → consecuencia enorme» en
  una frase ([puerta](https://www.youtube.com/shorts/JjsPol_2U18), 850 visitas en unas 5 h) y no pasar de ~32 s salvo experimento a propósito (**superado el 25-12-2026 por la norma de Luis: 40–60 s**)
  ([mamá contra la app](https://www.youtube.com/shorts/ceVKBRlgoys), 37 s, 334 visitas, la más floja del canal en humor).
- 2026-12-16 · **En TikTok, comparar por segundos vistos, no por porcentaje** (cifras en `manuales/mayday-atlas.md`): los vídeos de 16, 23 y 30 s
  retienen 5,3–5,6 s por igual. [Guerra de nieve](https://www.youtube.com/shorts/wW3rNJkVeyU)
- 2026-12-20 · **Narrar en «you» o «I», no en tercera persona** (común con Earl, cifras en `manuales/mayday-atlas.md`): el único de Rocco en
  tercera persona es el más flojo en índice (0,57; 6,9 % visto en TikTok). [Mamá contra la app](https://www.youtube.com/shorts/ceVKBRlgoys)
- 2026-12-31 · **Las pruebas de madrugada en Madrid triplican TikTok (a vigilar, n=3):** las de las 03:00, 06:00 y 09:00 del 30-12
  (noche en EE. UU.) sacan 694–731 visitas en TikTok frente a las ~230–250 de siempre a media tarde, con Instagram igual (400–2.000).
  En Earl no se repite (TikTok a 0–56, otro problema), así que aún no es norma: si los próximos 3 de madrugada siguen por encima de 500,
  proponer a Luis mover una salida de TikTok de ORYNAX a esa franja. [Cat on you](https://www.instagram.com/reel/DhjiERihkKK/)
- 2027-01-01 · **La ex también es el mejor tema de Rocco, pero YouTube sigue en su techo de ~1.000:** «Exes club» es el vídeo de Rocco con
  más Instagram de la semana (2.338) y más YouTube (1.217); «Ex avocado», 982. En cambio, 8 de los 10 mejores de la semana en YouTube
  quedan en 980–1.220 y ninguno salta como los de Earl (la ex 25.673, el vecino 18.175), que además llevan escalada plano a plano.
  Probar en Rocco un tipo de persona que se comparte CON escalada (una cosa más cada plano), sin repetir la premisa de Earl (norma §18 de
  Luis: nunca la misma premisa en los dos canales). [Exes club](https://www.youtube.com/shorts/OyBfImWSTm4)

- 2027-01-02 · **Rocco: empezar en plena acción rinde más que el gesto grande del fotograma 0:** en producción, `mid_action` 1,51 de índice
  con 32 vídeos (TikTok ~17 s vistos) frente a `action_open` 0,91 con 15 (TikTok ~6 s); y los de más de 60 s (`xlong`) también 1,51 (n=26).
  Igual que en Earl: la situación entera ya en marcha desde el segundo 0 (NORMAS §2), no una pose de impacto suelta. Fuente: `experiments
  report` de ORYNAX del 2-01.

## Archivo: aprendizajes de virales de terror (hasta el 13-12-2026)

No se aplican al humor; se guardan por si Luis vuelve al terror.

- 2026-12-05 · **La regla violada:** una norma sencilla («no abras», «no contestes si te llaman por tu nombre») que el
  protagonista rompe y que atrae a la criatura. [1,85 M vistas](https://www.youtube.com/shorts/rstW1-_WmZE)
- 2026-12-05 · **El detalle delator + doble giro:** un objeto visible (venda, cicatriz) resuelve quién es quién; el
  espectador cree que debe elegir entre A y B y la respuesta es C, que tampoco está a salvo.
  [4,8 M vistas](https://www.youtube.com/shorts/hDHiFtHgLYc)
- 2026-12-05 · **Glitch en el golpe, no gore:** en el instante del ataque la imagen se rompe (distorsión, negativo rojo,
  temblor) en vez de enseñar la violencia; da más miedo y evita retiradas. [1,2 M vistas](https://www.youtube.com/shorts/Qj0OSXDROx8)
- 2026-12-05 · **Ya había perdido:** el protagonista cree que escapa y el último plano revela que algo suyo (su cara,
  su voz) se quedó atrapado en el lugar. [611 k vistas](https://www.youtube.com/shorts/TONqhoTHVj4)
- 2026-12-06 · **Daño en el cuerpo sin sangre:** al protagonista le falta algo (las orejas, un dedo, su reflejo) y no le
  duele; el mal rollo viene de lo imposible, no del gore. [120 k vistas, 13,5 k/h](https://www.youtube.com/shorts/qnUkVSkC77k)
- 2026-12-06 · **Capas que se abren:** un objeto cotidiano o infantil que se abre y dentro hay otro, cada uno más turbio
  (caja → joyero → un diente); mejor si se une a la regla violada («no abras el tercero»). El mismo canal metió dos
  vídeos así en el top del día. [325 k vistas](https://www.youtube.com/shorts/tqo9yzNxyjI) ·
  [124 k vistas](https://www.youtube.com/shorts/MF5QfTiGAxQ)
- 2026-12-10 · **Firma sonora de la criatura:** la amenaza tiene un sonido propio que se repite y sube según se acerca
  (un cántico, campanas que tintinean); el espectador la oye antes de verla. Visto en dos virales del mismo día.
  [671 k vistas](https://www.youtube.com/shorts/kGGRz4E7Y1s) · [388 k vistas](https://www.youtube.com/shorts/agkMzT3G030)
- 2026-12-10 · **Multiplicar lo imposible:** una cosa imposible (un cadáver con tu cara) y en el plano siguiente una
  fila entera de ellas; el miedo sube sin gore. Encaja con «Ya había perdido».
  [514 k vistas](https://www.youtube.com/shorts/pt2liFJxPhg)
- 2026-12-11 · **Escala en el gancho:** el primer plano pone al humano al lado de la criatura u objeto imposible
  (silueta pequeña frente a algo gigante con cara humana); se entiende la amenaza sin sonido. La misma serie metió dos
  capítulos en el top del día. [739 k vistas](https://www.youtube.com/shorts/kGGRz4E7Y1s) ·
  [184 k vistas](https://www.youtube.com/shorts/CfEBzNIxvKM)
- 2026-12-11 · **El impostor al lado:** el protagonista huye con un compañero y descubre que, si el compañero está a
  su lado, lo que le persigue (o lo que tiene al lado) es otra cosa; paranoia sin gore. Une con «El detalle delator» y
  termina en glitch o «Ya había perdido», nunca en broma. [677 k vistas](https://www.youtube.com/shorts/Cof1ddvh9-4)
- 2026-12-13 · **La deuda pendiente:** el protagonista cree que salva a otro (la mujer en las vías) y el giro revela que la
  aparición venía a por él, por algo que no hizo en el pasado («la última vez no me enseñaste la bandera roja»). Une la regla
  violada con «Ya había perdido» y cierra con destello o glitch, sin gore. En ORYNAX, en POV y 3D realista, no en 2D narrado.
  [199 k vistas](https://www.youtube.com/shorts/q1B3iHbDzzw)
