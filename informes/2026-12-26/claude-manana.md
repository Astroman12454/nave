# claude · 2026-12-26 (revisión de las 08:40)

## Hecho
- Bots: todos OK en `bots/estado.json` (Explorador y Analista ayer a las 10:00/10:02, Estadístico hoy a las 01:16; ninguno apagado ni con fallos). Sin relanzamientos. Hoy Explorador y Analista corren a las 10:00.
- Buffer de Earl leído con el conector (solo lectura, organización «My organization»): los 15 posts de ayer, todos `sent` y sin error.
- ORYNAX: `motor/episodes/_produced.json` (los 6 del 25-12 en `published` con `status_check` = sent en todas las redes).
- Experimentos de los dos canales: siguen en **CIFRA PLANA** y casi todo con n=1. No añado aprendizajes al manual.
- Ideas: sin ideas nuevas en `guiones/propuestos/` (las escribe Claude desde el 21-12; Ideas de humor y la sala de guionistas en pausa). Nada que revisar.

## Encontrado
- **Ayer salieron los 12 huecos de los dos canales** (Earl 15 posts; ORYNAX 6 de 6, YouTube incluido).
- ✅ El riesgo de tope de YouTube en ORYNAX que vi ayer no pasó: 18:00, 20:30 y 23:00 enviados en las 3 redes.
- ✅ `_produced.json` de Earl ya tiene los 6 del 25-12 en `published` (ayer el paso de registrar había fallado).
- Lote de hoy listo en los dos canales (`_lote.json` del 26-12, `launched: null`, sale a las 09:03). En Buffer de Earl aún no hay nada de hoy, como corresponde.
- Experimentos Earl (22 vídeos, ruido entre 0,89 y 1,24): nada fuera de la franja salvo `object_closeup` 0,52 (n=1). La duración `xlong` va en 1,13 y en Instagram los largos sacan más visitas (271–345 frente a 157 de los cortos): cuadra con la norma §18 de Luis (40–60 s); no es aprendizaje nuevo.
- Experimentos ORYNAX (24 vídeos, ruido 0,92–1,06): `mid_action` 1,30 (n=1 con datos), `climax_first` 0,45 (n=1). Pruebas: `pop_words` ×0,12 y `action_open` ×0,30 frente al anterior (n=1 cada uno).
- Subjefe (ChatGPT): sigue sin ningún informe.

## Propongo
- Siguen en pie: API de YouTube para ORYNAX (Buffer es su única vía para Shorts).
- Vigilar el lote de las 09:03 (ayer Buffer dio 401 en Earl a esa hora).

## Problemas
- Nada roto en la nave ni en las salidas de ayer.

## Salidas del día (25-12, comprobado el 26-12 a las 08:45)

| Canal | Hueco | Qué | Estado |
| --- | --- | --- | --- |
| ORYNAX prueba | 13:00 | Su propio regalo | ✓ IG + TikTok ([IG](https://www.instagram.com/reel/DhXuVCGu7_K/)) |
| Earl prueba | 14:00 | Un tornillo de más | ✓ IG + TikTok (14:02) |
| ORYNAX prueba | 15:00 | Empujar/tirar | ✓ IG + TikTok ([IG](https://www.instagram.com/reel/DhX8ASUhcaO/)) |
| Earl prueba | 16:00 | «Love you, boss» | ✓ IG + TikTok (16:02) |
| ORYNAX prueba | 17:00 | Más picante | ✓ IG + TikTok ([IG](https://www.instagram.com/reel/DhYJvNHsjoE/)) |
| Earl prueba | 18:00 | Sujetar la puerta | ✓ IG + TikTok (18:03) |
| ORYNAX | 18:00 | Nombre del vecino | ✓ 3 redes ([Short](https://www.youtube.com/shorts/PExy2KRhpOI)) |
| Earl | 19:00 | Tele de la abuela | ✓ 3 redes ([Short](https://youtube.com/shorts/Xr9F8OFGCNY), por API) |
| ORYNAX | 20:30 | Gato en la Luna | ✓ 3 redes ([Short](https://www.youtube.com/shorts/56MFwr5orXA)) |
| Earl | 21:30 | «Just nod» | ✓ 3 redes ([Short](https://youtube.com/shorts/djQsS0ZVHj8), por API) |
| ORYNAX | 23:00 | Medio kilo de más | ✓ 3 redes ([Short](https://www.youtube.com/shorts/l_9EW7lfQN0)) |
| Earl | 00:00 | Autoservicio sin coche | ✓ 3 redes ([Short](https://youtube.com/shorts/h1b0qwOxzKk), por API) |

Hoy (26-12), lote fijado: Earl pruebas 14:00 qué día es · 16:00 sin ticket · 18:00 otra vez quince; vídeos 19:00 línea recta · 21:30 la caja de la otra madre · 00:00 el carrito abandonado. ORYNAX pruebas 13:00 villano de dos pies · 15:00 a prueba de mapaches · 17:00 mapache de oficina; vídeos 18:00 Navidad en la basura · 20:30 perro del refugio · 23:00 algodón de azúcar.
