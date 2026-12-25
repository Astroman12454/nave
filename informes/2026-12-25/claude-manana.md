# claude · 2026-12-25 (revisión de las 08:40)

## Hecho
- Bots: todos OK en `bots/estado.json` (Explorador y Analista 24-12 09:5x, Estadístico 25-12 01:23; ninguno apagado ni con fallos). Sin relanzamientos.
- Informes de ayer: todos tenían ya revisión de Claude (mañana y tarde). Hoy solo hay el del Estadístico.
- Pasos 5 y 6: no aplican (los guiones los escribe Claude desde el 21-12; el subjefe no ha escrito nada).
- Buffer de Earl leído con el conector (solo lectura, organización «My organization»): los 15 posts del 24-12 en `sent`, ninguno en error.
- ORYNAX leído en los registros de `motor-buffer-status.yml` (21:16 y 22:54 UTC del 24-12).
- Experimentos de los dos canales: siguen en **CIFRA PLANA** y casi todo con n=1. No añado aprendizajes a los manuales (nada repetido ni bien fundado).

## Encontrado
- **Ayer salieron los 12 huecos de los dos canales** (6 pruebas + 6 de verdad).
- ORYNAX 18:00 (`fruitcake-town`): IG y TikTok a su hora, pero **YouTube rebotó en Buffer por el tope diario** del canal; se volvió a publicar y salió a las 23:41 ([Short](https://www.youtube.com/shorts/1rJV2CCNysk)). El tope de 3 en 24 h sigue mordiendo a ORYNAX (no tiene API directa).
- ORYNAX: una `Producción automática` de las 22:20 del 24-12 falló en «Hoja de planos aprobada» (antes de fijar el lote del 25); no afectó a nada publicado.
- Lote de hoy listo en los dos canales (`_lote.json` del 25-12, 6 + 6 episodios, `launched: null`): lo lanza `lanzar-lote.yml` a las 09:03.
- `PAUSA_PRUEBAS` sigue puesta en los dos canales (las pruebas van por el lote).
- `_produced.json` de los dos canales sigue **sin registrar nada del 24-12** (ni casi nada del 23-12): `auto-confirm` no guarda enlaces y esos vídeos no entran en las cifras ni en los experimentos. Probablemente por eso la medida está plana.
- Objetivos: Earl 27 suscriptores (+5) y 55.496 visitas (55,5 %); ORYNAX 240 (+3) y 32.944 visitas (32,9 %). Ánimo 😊 28,8 %.
- Subjefe (ChatGPT): sigue sin ningún informe (nunca ha dejado uno).

## Propongo
- Para Luis: registrar en `_produced.json` los episodios del 23 y 24-12 (y que el lote los registre al publicar) para que se midan.
- ORYNAX: dar API de YouTube al canal (como Earl) o dejar 2 Shorts/día por Buffer: el tope de Buffer volvió a echar uno a la noche.
- Aprendizaje candidato (una sola muestra, no aplicado): el viral de la montaña rusa (Analista, 724 k) cierra con «todo el sufrimiento era innecesario» (malentendido inicial). Probarlo como final en una prueba. Ojo: el Analista sigue recomendando < 32 s, lo que choca con la norma de Luis de duración libre; no lo aplico.

## Problemas
- Nada roto en la nave. En los canales (solo lectura): registro incompleto en `_produced.json` y el tope de YouTube de Buffer en ORYNAX.

## Salidas del día (24-12, comprobado a las 08:45 del 25-12)

| Canal | Hueco | Qué | Estado |
| --- | --- | --- | --- |
| ORYNAX prueba | 13:00 | Muslos de pavo (`turkey-legs`) | ✓ enviado: [IG](https://www.instagram.com/reel/DhVJtIKvCgV/) · [TikTok](https://tiktok.com/@orynaxx/video/7722839036628405537) |
| Earl prueba | 14:00 | Detector de humo a las 3 AM | ✓ enviado IG + TikTok |
| ORYNAX prueba | 15:00 | Cubo de basura (`trash-can`) | ✓ enviado: [IG](https://www.instagram.com/reel/DhVY1gfsEL7/) · [TikTok](https://tiktok.com/@orynaxx/video/7722872169583103265) |
| Earl prueba | 16:00 | Celoso de sí mismo (héroe) | ✓ enviado IG + TikTok |
| ORYNAX prueba | 17:00 | Ola equivocada (`wrong-wave`) | ✓ enviado: [IG](https://www.instagram.com/reel/DhVmbf7SG8z/) · [TikTok](https://tiktok.com/@orynaxx/video/7722902942231088423) |
| Earl prueba | 18:03 | Calcetines de la secadora | ✓ enviado IG + TikTok |
| ORYNAX | 18:00 | Pueblo del roscón (`fruitcake-town`) | ✓ [IG](https://www.instagram.com/reel/DhVuDX7TeV2/) · [TikTok](https://tiktok.com/@orynaxx/video/7722919428676947233) · YouTube rebotó (tope) y salió a las 23:41: [Short](https://www.youtube.com/shorts/1rJV2CCNysk) |
| Earl | 19:00 | Borracho a la carrera | ✓ 3 redes (YouTube directo: [Short](https://youtube.com/shorts/uhfMi1Oem_Y)) |
| ORYNAX | 20:30 | Palomitas a las 3 AM (`3am-popcorn`) | ✓ [IG](https://www.instagram.com/reel/DhV9Y3Ou1sJ/) · [TikTok](https://tiktok.com/@orynaxx/video/7722955250331634983) · [YouTube](https://www.youtube.com/shorts/95XWzfbLqYg) |
| Earl | 21:30 | Móvil perdido | ✓ 3 redes (21:33–21:35; YouTube directo: [Short](https://youtube.com/shorts/rTFtda57wnk)) |
| ORYNAX | 23:00 | Papá Noel en el sofá (`santa-couch`) | ✓ [IG](https://www.instagram.com/reel/DhWOX4INF9X/) · [TikTok](https://tiktok.com/@orynaxx/video/7722993695548509473) · [YouTube](https://www.youtube.com/shorts/n04kidXGdZ4) |
| Earl | 00:00 | Cinco minutos | ✓ 3 redes (00:03–00:08, Buffer) |

Hoy (25-12): lote fijado. Earl: pruebas 14:00 tornillo, 16:00 «love you boss», 18:00 sujetar la puerta; 19:00 tele de la abuela, 21:30 «just nod», 00:00 autoservicio sin coche. ORYNAX: pruebas 13:00 su propio regalo, 15:00 empujar/tirar, 17:00 más picante; 18:00 nombre del vecino, 20:30 gato en la luna, 23:00 medio kilo de más.
