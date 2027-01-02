# Manual · Mayday Atlas

Shorts en **inglés**. Público objetivo: **Estados Unidos**.

> **Formato vigente (Luis, 12-12-2026): SOLO HUMOR con Earl**, caricatura de paleto estadounidense, en vídeos «What if…»
> (p. ej. «What if you were born in Ohio?»): parodia exagerada y malhablada, animación de personaje al estilo de @elrizoloco.
> Nada de desastres ni supervivencias reales hasta nuevo aviso. Los bots analizan y copian **humor animado y formatos «what if»**.
> Lo de abajo sobre casos reales está en pausa.
>
> **Norma de Luis (12-12-2026): copiar solo lo que encaja con NUESTRO estilo.** De un viral se copia una técnica cuando sirve a
> los vídeos de Earl tal como los hacemos (gancho, ritmo, tipo de chiste, estructura), nunca un rasgo suelto solo porque
> otro canal lo usa (p. ej. numerar episodios porque otro numera). Cada «Qué copiar» debe decir por qué encaja con Earl.

## Cuentas

- YouTube [@Whatiifearl](https://www.youtube.com/@Whatiifearl) («What If Earl», antes @MaydayAtlasHQ) · TikTok @mayday.atlas · Instagram @mayday.atlas
- Publicación por Buffer (cuenta gratuita propia del canal)
- Motor: [disaster-shorts-lab/disaster-autopilot](https://github.com/disaster-shorts-lab/disaster-autopilot)

## Calendario (Luis, 12-12-2026: máquina en automático)

- **Solo humor con Earl** hasta nuevo aviso. **3 vídeos al día**, salidas a las **19:00, 21:30 y 00:00** (Madrid).
- Producción: la hace Claude (tareas programadas «Mayday Atlas – humor»), ~2 h 30 min antes de cada salida, con idea y guion escritos por Claude (Luis, 21-12-2026: «los guiones los generas tú»;
  las ideas de las IAs gratuitas de `guiones/propuestos/mayday-atlas-humor/` ya no son el punto de partida) y con escenarios 3D nuevos para cada historia.
- **Aprobación por defecto:** cada vídeo se programa a su hora y se avisa a Luis al móvil; si responde «no» antes de la hora, no sale.
- YouTube: Buffer gratis sube 2 Shorts al día; el 3.º va por la API de YouTube (privado hasta que Google audite el proyecto).

## Estilo vigente (casos reales, en pausa mientras dure «solo humor»)

- **Norma de Luis (5-12-2026):** el estilo depende de cada vídeo (corte transversal, infografía o 3D de investigación) y cada vídeo prueba algo distinto.
  **Nunca 3 vídeos seguidos del mismo tema (pilar) ni del mismo estilo.** Claude decide el estilo. Cada episodio dice qué prueba (`experiment`).
- Narración a ritmo intermedio: **~3 palabras por segundo**.

## Las 3 reglas de historia (fijas)

1. Algo pasando, con riesgo, en los **primeros 5 segundos**.
2. Un **protagonista con nombre** y una meta.
3. La **respuesta guardada hasta el final**.

## Primer fotograma (5-12-2026)

- TikTok: mediana ~4 s vistos en todos los estilos. El primer fotograma tiene que decir qué desastre es SIN sonido.
- Corte transversal: **gancho fijo arriba** (`hook.header` + `hook.header_hi`, ≤24 caracteres cada uno) desde el fotograma 0 y todo el vídeo.
- 3D: el titular del primer beat ya está entero en el fotograma 0.
- La primera frase: el desastre ocurriendo, ≤10 palabras, nunca una pregunta. Última frase: la pregunta para comentarios, en voz alta.

## Datos medidos (corregidos el 5-12-2026, medianas, ≥3 días de vida; muestras pequeñas)

- YouTube visitas: corte transversal 1.235 · infografía 124 · 3D 114 (n=2).
- Instagram % visto: corte 34 % · infografía 32 % · 3D 23 % (n=2).
- Lo que despega: caso famoso en EE. UU. + suceso físico enorme + personas atrapadas o rescatadas, y título con el suceso + las personas.
- Fuente de cifras: Buffer.

## Ideas aplazadas

- Serie recopilatoria tipo «Every Way…»: aplazada, primero se amplía el motor.

## Aprendizajes de virales

- 2026-12-05 · **Cierre con pregunta que divide** (¿habilidad o suerte?, ¿tú qué habrías hecho?) para disparar
  comentarios; visto en [Juliane Koepcke, 75 k vistas](https://www.youtube.com/shorts/77dCz78u8mM) y en terror
  ([doppelganger, 694 k](https://www.youtube.com/shorts/Qj0OSXDROx8)). La pregunta sale después de la respuesta, nunca la sustituye.
- 2026-12-05 · **Alternar plano cerrado y plano general:** mandos, caras o instrumentos en peligro ↔ el avión o barco
  visto desde fuera, cambiando cada 1–2 s; mantiene la tensión sin repetir imagen (encaja con «plano-es-imagen-nueva»).
  [75 k vistas](https://www.youtube.com/shorts/cQWaB06iyGY)
- 2026-12-07 · **Contador en pantalla para el tiempo que se agota:** un reloj o medidor grande que avanza
  (12 h → 60 h → 127 h; minutos en el aire; combustible u oxígeno) marca la escalada sin gastar narración. Solo con
  cifras comprobadas en la fuente. [The Canyon Boulder Disaster, 51 k vistas](https://www.youtube.com/shorts/GGakB5AhPKs)
- 2026-12-10 · **Señal que marca la trampa:** un círculo o resplandor amarillo sobre el punto exacto del peligro
  (el brazo atrapado, la válvula, el mando) mantiene la mirada donde está la tensión sin gastar narración; solo sobre
  lo que cuenta la fuente. [The Canyon Boulder Disaster, 51 k vistas](https://www.youtube.com/shorts/GGakB5AhPKs)

### Humor con Earl (desde 12-12-2026)

- 2026-12-13 · **Rótulos de reacción de 1–3 palabras** («HE'S COOKED», «YOU AGAIN!», «I GOT THIS») que rematan el chiste
  visual sin gastar narración. Encaja con Earl porque sus vídeos van de tú, con karaoke y titulares por beat: el rótulo va en el
  titular del beat del remate, en inglés de calle de EE. UU. Visto en los dos virales del día del mismo canal.
  [3,2 M vistas, 63 k/h](https://www.youtube.com/shorts/Dkr4IBDQdmE) · [148 k vistas, 44 k/h](https://www.youtube.com/shorts/0G9eKQGSbvE)
- 2026-12-13 · **Dos fuerzas opuestas se disputan a Earl** dentro del mismo vídeo (la Parca contra el ángel, el burócrata contra
  la Muerte): cada peligro es un asalto que gana el bando absurdo y la escalada sale sola. Encaja porque el «What if» ya pone a
  Earl en un lío; el rival le da a cada beat un remate. No es un personaje fijo ni una serie numerada (eso no se copia).
  [3,2 M vistas](https://www.youtube.com/shorts/Dkr4IBDQdmE)
- 2026-12-14 · **Gancho de prohibición («Why you should NEVER…»)**: el primer fotograma y la primera frase prohíben algo
  cotidiano y el vídeo enseña por qué, con un giro de excepción al final («…except on Tuesdays»). Encaja con Earl como
  experimento del formato *tutorial falso* (Earl da el consejo y lo incumple él mismo); no se copia el tono educativo ni el
  metraje real. Una sola muestra: probarlo y medirlo antes de repetirlo.
  [168 k vistas, 4,7 k/h](https://www.youtube.com/shorts/Rec4KtkRBkE)
- 2026-12-15 · **Una máquina conocida a pantalla llena en el primer fotograma** (la casilla del CAPTCHA, la pantalla del autopago):
  se entiende sin sonido. Son nuestros dos mejores vídeos en Instagram: CAPTCHA 1.330 visitas y 49 % visto, autopago 437 y 54 %,
  con una mediana de ~150 visitas. Solo son dos vídeos: sirve para decidir la apertura (`object_closeup`), no para hacer siempre
  «máquina contra Earl». [CAPTCHA](https://www.youtube.com/shorts/Jgx79MyJ-vA) · [autopago](https://youtube.com/shorts/qvVCDbPaDVc)
- 2026-12-15 · **Leyenda urbana tratada como una molestia cotidiana:** el monstruo aparece y el protagonista no huye, reacciona con
  una tontería (la invita a salir, le pide que pague alquiler). Dos virales del mismo día con esa mecánica. Encaja con Earl porque el
  ridículo lo hace él; probarlo con leyendas de EE. UU. (Bigfoot, Mothman) como giro dentro de la sátira, sin tono de terror ni sexual.
  [Bloody Mary, 901 k vistas, 39 likes por mil](https://www.youtube.com/shorts/RzfMaePfiJM) ·
  [Kuchisake-onna, 117 k](https://www.youtube.com/shorts/-23ccbXJMn0)
- 2026-12-15 · **Gesto mínimo → consecuencia enorme, en UNA sola frase de apertura** («Say bless you once, and you start a cult»).
  Los tres vídeos de Earl que abren así son los tres con más segundos vistos en TikTok: bless you 7,7 s (23,8 %), CAPTCHA 5,9 s
  (17,4 %) y propina 3,9 s (13,1 %). Los siete que abren de otra forma, casi todos con dos frases («Your HOA paved your lawn. Now you pay to park there»),
  se quedan en 3,1–3,6 s. Son pocos vídeos y cambian también el tema y el día: usarlo cuando la entrada del experimento lo permita y medirlo.
  [Bless you](https://www.youtube.com/shorts/iKD_Ix33gtE) · [CAPTCHA](https://www.youtube.com/shorts/Jgx79MyJ-vA)
- 2026-12-16 · **«Gesto mínimo → consecuencia enorme» también arranca más rápido en YouTube.** «One free meatball» llegó a 999 visitas en 3,5 h;
  a esa edad, los otros dos vídeos de Earl con cifra llevaban 730 (césped asfaltado) y 248 (megadiscoteca). En ORYNAX, «Hold one door open» sumó 850 en unas 5 h.
  Los dos duran 15 s, así que puede ser la frase o la duración: probar la frase también en vídeos de 25–30 s.
  [Albóndiga](https://youtube.com/shorts/EGwq9LaKSG4) · [Puerta](https://www.youtube.com/shorts/JjsPol_2U18)
- 2026-12-16 · **Pasar de 35 s está saliendo caro en YouTube.** De los vídeos de humor con cifra desde el 13-12, los dos únicos de más de 35 s
  son los dos peores: megadiscoteca (35 s) 303 visitas y mamá contra la app (37 s, ORYNAX) 334 en sus primeras horas; los de 15 a 32 s están entre 712 y 1.188.
  Son dos vídeos y los dos llevan música `club`. La duración sigue siendo un experimento (15–45 s): pasar de 32 s solo a propósito y medirlo.
  **Superado el 25-12-2026 por la norma de Luis (NORMAS.md §18 del motor): 40–60 s (100–160 palabras); los que saltan duran 34–61 s.**
  [Megadiscoteca](https://www.youtube.com/shorts/UHlrVjuIQNI)
- 2026-12-16 · **Lógica de tacaño con final circular:** por no pagar una tarifa pequeña, el protagonista sufre una odisea de años y al final le
  cobran la misma tarifa. El primer fotograma es la cifra (la báscula marcando 51 lb). Encaja con la sátira de EE. UU. y con Earl, que pierde por
  cabezota; no se copian ni los tacos en pantalla ni el personaje. Una sola muestra: hay una idea lista (parquímetro) en `2026-12-16.json`.
  [Semigenius, 400 k vistas, 41 likes por mil](https://www.youtube.com/shorts/6KV6XoLZRL4)
- 2026-12-16 · **En TikTok, comparar por SEGUNDOS vistos, no por porcentaje** (vale para los dos canales). El porcentaje sube solo con acortar el vídeo: en ORYNAX, ovni (16 s),
  guerra de nieve (23 s) y cubo de basura (30 s) retienen lo mismo, 5,3–5,6 s, y marcan 33 %, 24 % y 19 %. En Earl, lo que pasa de 5 s es
  «bless you» 7,7, CAPTCHA 6,4, la prueba de Walmart 5,8 (solo 65 visitas) y pedidas de matrimonio 5,3; la megadiscoteca se queda en 2,3, la peor.
  [Guerra de nieve](https://www.youtube.com/shorts/wW3rNJkVeyU) · [Megadiscoteca](https://www.youtube.com/shorts/UHlrVjuIQNI)
- 2026-12-18 · **El antagonista sufre su propio plan, con rótulos de reacción de 1–3 palabras.** El viral del día (7,9 M visitas, 119.700/h,
  25 s) repite un patrón fijo: el malo prepara la trampa («HE'S FINISHED»), la trampa le cae a él y remata con un rótulo corto («I HATE THIS JOB»);
  cortes cada 1,5–2,5 s. Para nosotros: Gary (o el vecino) prepara la jugada contra Earl y le sale a él, con rótulos de 1–3 palabras en el remate,
  no frases. No se copian personajes ni metraje real. Una muestra fuerte (y el episodio 97 del mismo canal, 298 k): experimento, no norma.
  [Grim Reaper Vs The Angel 96](https://www.youtube.com/shorts/-HuLvbMtxo8)
- 2026-12-20 · **Narrar en «you» o «I», no en tercera persona («Earl does…»):** los 3 vídeos de humor en tercera persona son los
  más flojos de su canal (Earl: índice 0,66 con 2 vídeos, ~670 visitas en YouTube y 9 % visto en TikTok, frente a 1,00 en segunda y 1,10 en
  primera; ORYNAX: 0,57). Pocos vídeos y mezclado con la duración: se mantiene como experimento, no como norma.
  [Megaclub](https://youtube.com/shorts/UHlrVjuIQNI) · [Playhouse](https://www.youtube.com/shorts/qxZ27-BE2kQ)
- 2026-12-27 · **Los de 40–60 s ya rinden más en Instagram (confirma la norma §18 de Luis, no la cambia):** en el informe de experimentos
  de Earl la banda `xlong` saca índice 1,26 (n=12) y una mediana de **1.415 visitas en Instagram** frente a 157 de los cortos (n=7), con
  21,8 s vistos frente a 8,2. En TikTok el % baja (13,7 %) pero los segundos vistos suben (5,4 s): medir por segundos. Abrir en plena acción
  (`mid_action`) sigue arriba en los dos canales (Earl 1,25 con 16 vídeos; ORYNAX 1,37 con 10). Lo peor medido: `object_closeup` (0,51) y el avance `teaser` (0,65).
  [Borracho a la carrera, 2.645 en YouTube y 1.550 en IG](https://youtube.com/shorts/rTFtda57wnk) · [Móvil perdido](https://youtube.com/shorts/uhfMi1Oem_Y)
- 2026-12-29 · **Las ideas que da Luis rompen el techo de YouTube (×5–10 la base de ~1.000):** «The Cookout» (idea de Luis del 26-12,
  historia por días con vecinos con cara propia) lleva **10.488 visitas** y 187 likes en ~2 días; «La ex y el castillo» (recreación del
  vídeo que pasó Luis el 28-12) **6.781** en un día; «The Quarter» (recreación de otro vídeo de Luis) **4.947**. Los tres parten de algo que
  le pasa a todo el mundo (mudarse, la ex que vuelve, perder una moneda) y llevan un detalle para comentar dentro (sudadera en el porche,
  moneda en la gorra). Va en la línea de §18 (premisa reconocible + segunda parte de lo que salte): las producciones ya preparan las segundas
  partes de la ex y de la barbacoa (guiones del 30-12). Seguir con recreaciones de los vídeos que mande Luis.
  [The Cookout](https://youtube.com/shorts/u9rxqy8L13k) · [La ex y el castillo](https://youtube.com/shorts/j5DUW3gAFTk) · [The Quarter](https://www.youtube.com/shorts/CL8E1yY88xI)
- 2026-12-30 · **«La ex y el castillo» es el primer vídeo que salta de verdad: 25.720 visitas y 421 likes en YouTube en ~1,5 días**
  (6.781 → 25.720 en 15 h; luego se para, como The Cookout a los ~10.700). El salto llega entre las 12 y las 36 h, no en la primera hora: no
  juzgar un vídeo de YouTube antes de las 36 h. En Instagram y TikTok el mismo vídeo saca lo de siempre (1.637 y 341), así que lo que pega es
  la premisa en YouTube, no el montaje. Las segundas partes de la ex (30-12: catapulta, «le dio like», el club de los ex en ORYNAX) son la
  prueba buena de §18: si una sigue por encima de 5.000, la ex es serie. [La ex y el castillo](https://youtube.com/shorts/j5DUW3gAFTk)
- 2026-12-30 · **Escalada «cada vez el doble» con un contador fijo en pantalla:** dos de los cuatro virales del día en EE. UU. son la misma
  máquina: algo se duplica en cada plano (2 FT → 4 → 8 … → 1.024; cada ficha de dominó ×2 hasta la Luna) y un número grande arriba marca el
  paso sin gastar narración; el sitio cambia con la escala (piscina → parking → el pueblo desde el aire) y un secundario suelta una norma
  ridícula en pleno caos («No running!»). Para Earl, solo sobre una molestia cotidiana (la factura, la cola, la propina, la lista de la
  compra que se duplica) y con el contador como rótulo, nunca en POV continuo. [Olas ×2, 1,07 M](https://www.youtube.com/shorts/PjJSBR2DSpg) ·
  [Dominó ×2, 621 k](https://www.youtube.com/shorts/qsBb_BZs_Cg)
- 2026-12-31 · **«Cada vez más grande» con un objeto que cambia en cada plano también pega en YouTube sin la ex:** «El vecino y la escalera»
  (pide la escalera, luego la parrilla, el sofá, el perro, la casa) lleva 6.473 visitas en YouTube unas 8 h después de subirse por la API,
  ya más que cualquier vídeo de Earl que no sea de la ex o The Cookout. Encaja con los experimentos: escalada es la mecánica que más
  retiene (índice 1,49, n=24) y los de más de 60 s van primero en duración (1,41, n=27). Repetir la estructura «una cosa más cada plano»
  sobre algo del barrio o de la familia, con el objeto nuevo siempre a la vista. [El vecino y la escalera](https://youtube.com/shorts/jk-kfhNIsWY)
- 2027-01-01 · **Confirmado: «alguien de tu vida se pasa de la raya» + escalada es lo único que rompe el techo de YouTube:** «El vecino y
  la escalera» pasa de 6.473 a 18.175 visitas en un día (~1,5 días desde la subida) y se pone con «La ex y el castillo» (25.673, 421 likes):
  son los dos únicos vídeos de Earl por encima de 11.000 y el canal gana +22.596 visitas en un día (143.726). Los dos son una persona
  reconocible (la ex, el vecino que pide prestado) que sube la apuesta en cada plano. Encaja con la norma §18 de Luis (1 de cada 3 sobre un
  tipo de persona que se comparte); no la cambia: de esos, elegir primero los que permiten escalada con objeto a la vista (el suegro, la
  compañera de piso, el jefe…). [El vecino y la escalera](https://youtube.com/shorts/jk-kfhNIsWY) · [La ex y el castillo](https://youtube.com/shorts/j5DUW3gAFTk)
- 2027-01-01 (tarde) · **La pregunta absurda como entrada se queda corta frente a empezar en plena acción, ya con volumen:** en producción,
  `mid_action` 1,18 de índice con 36 vídeos (TikTok ~12 s vistos, IG 51 % visto) frente a `absurd_question` 0,72 con 12 vídeos (TikTok ~4 s,
  IG 38 %). La pregunta «What if…» puede ir en el TÍTULO, pero el fotograma 0 enseña la situación ya en marcha (encaja con NORMAS §2 de Luis).
  Fuente: `python -m cutaway.engine.experiments report` del 1-01, cifras de las 06:23 UTC.
- 2027-01-02 · **Música `comedy` frente a `stadium`/`club`, ya con volumen:** en producción, `comedy` saca 1,52 de índice con 24 vídeos
  (TikTok ~17 s vistos y 31 % visto) y `mystery` 0,98 (10), mientras `stadium` se queda en 0,72 (12) y `club` en 0,75 (7), con TikTok en ~4 s.
  Ojo: va muy junto con la escalada (los de escalada llevan casi todos `comedy`), así que no está separado del todo. Mientras tanto, `comedy`
  como música por defecto y `club`/`stadium` solo cuando el sitio lo pida (discoteca, estadio). Fuente: `experiments report` del 2-01.
