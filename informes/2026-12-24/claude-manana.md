# claude · 2026-12-24 (revisión de las 08:40)

## Hecho
- Bots: todos OK en `bots/estado.json` (ninguno apagado ni con fallos). Estadístico 01:31 (ánimo 😊 26,9 %); Explorador y Analista corren hacia las 09:47. Sin relanzamientos.
- Pasos 5 y 6: no aplican (los guiones los escribe Claude desde el 21-12; `guiones/propuestos/orynax/` solo tiene el LEEME). El subjefe no ha escrito nada.
- Buffer de Earl leído con el conector (solo lectura, organización «My organization»; API 1.798/día). ORYNAX (otra cuenta de Buffer) por los registros de `motor-buffer-status` / `motor-publish` de GitHub.
- Experimentos leídos en los dos canales (solo lectura): **CIFRA PLANA** en los dos (Earl: índice 0,94–1,12 es ruido, 9 vídeos con retención; ORYNAX: 0,89–1,09, 13 vídeos; pruebas de ORYNAX: 0,82–1,07). Ningún aprendizaje nuevo cumple el listón (todo n=1): no toco los manuales.

## Encontrado
- **Ayer, al final, salieron los 12 huecos de Earl y ORYNAX** pese a la pausa de las 10:01: se relanzaron a mano las versiones mejoradas (pruebas y vídeos de verdad). `PAUSA_PRUEBAS` sigue puesta en los dos canales: hoy no habrá pruebas automáticas salvo que se lancen a mano.
- Earl: las 3 pruebas (pavo `turkey-bomb`, Costco `costco-kingdom`, suegra `inlaw-suitcases`) enviadas en IG y TikTok a su hora; los 3 de verdad (Nochebuena casa equivocada, abuela con moto de agua, galletas gigante) enviados en las 3 redes.
- ⚠️ El de las 19:00 de Earl (`wrong-house`) volvió a salir con los hashtags viejos `#DisasterStory #Documentary` en IG, TikTok y YouTube (los de 21:30 y 00:00 ya no). Algo en la ruta de esa publicación sigue usando la plantilla antigua.
- ORYNAX: 3 pruebas IG+TikTok publicadas (xmas-lights, dating-crash, moon-fries-02); de verdad: árbol hijo enviado **18:59 (~1 h tarde)**, tiburón enviado 20:29, coro con alarma programado 22:59 sin confirmar. **Ninguno de los 6 de ORYNAX del 23-12 está registrado en `motor/episodes/_produced.json`**: `auto-confirm` no los vigila ni guarda enlaces, y las cifras diarias no los medirán.
- Earl 24-12 ya tiene hojas de planos aprobadas: borracho a la carrera (19:00) y móvil perdido (21:30). Aún nada programado en Buffer.
- Siguen abiertos: Earl 22-12 00:00 timbre sin publicar; ORYNAX 22-12 20:30 Papá Noel del centro comercial sin enlace de YouTube.
- Subjefe (ChatGPT): sigue sin ningún informe.

## Propongo
- Registrar en `_produced.json` de ORYNAX los 6 episodios del 23-12 para que se confirmen y se midan.
- Revisar de dónde salen los hashtags `#DisasterStory #Documentary` en la publicación de Earl de las 19:00.
- Para Luis: decir si se quita `PAUSA_PRUEBAS` o si las pruebas siguen a mano.

## Problemas
- Nada roto en la nave. Los fallos están en los canales (solo lectura): registro de ORYNAX y hashtags de Earl.

## Salidas del día (23-12, comprobado el 24-12 a las 08:50)

| Canal | Hueco | Qué | Estado |
| --- | --- | --- | --- |
| ORYNAX prueba | ~13:00 | Luces de Navidad (`xmas-lights`) | IG + TikTok OK (motor-publish) |
| Earl prueba | 14:00 | Pavo (`turkey-bomb`) | ✓ enviado IG y TikTok |
| ORYNAX prueba | ~15:00 | Reality de citas (`dating-crash`) | IG + TikTok OK |
| Earl prueba | 16:00 | Rey del Costco (`costco-kingdom`) | ✓ enviado IG y TikTok |
| ORYNAX prueba | ~17:00 | Luna y patatas (`moon-fries-02`) | IG + TikTok OK |
| Earl prueba | 18:00 | Maletas de la suegra (`inlaw-suitcases`) | ✓ enviado IG y TikTok |
| ORYNAX | 18:00 | Árbol hijo (`tree-son`) | ✓ enviado **18:59** (tarde): [IG](https://www.instagram.com/reel/DhTOFGkB07r/) · [TikTok](https://tiktok.com/@orynaxx/video/7722560644247014695) · [YouTube](https://www.youtube.com/shorts/3lZU3F2Qfjc) |
| Earl | 19:00 | Nochebuena en la casa equivocada (`wrong-house`) | ✓ 3 redes · [YouTube](https://www.youtube.com/shorts/09qjLn-7_6s) · ⚠️ hashtags viejos |
| ORYNAX | 20:30 | Tiburón del lago (`ice-shark`) | ✓ enviado 20:29: [IG](https://www.instagram.com/reel/DhTYaIGM4f7/) · [TikTok](https://tiktok.com/@orynaxx/video/7722583914732162343) · [YouTube](https://www.youtube.com/shorts/2SwWjwXG9jg) |
| Earl | 21:30 | Abuela con moto de agua (`grandma-jetski`) | ✓ 3 redes · [YouTube](https://www.youtube.com/shorts/-1B66Jgbf0o) |
| ORYNAX | 23:00 | Coro con alarma (`car-alarm-choir`) | Programado 22:59 (3 redes OK); sin confirmar |
| Earl | 00:00 | Galletas: gigante (`giant-cookies`) | ✓ 3 redes · [YouTube](https://www.youtube.com/shorts/b5_GPw9hQMU) |
