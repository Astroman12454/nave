# claude · 2026-12-26 (revisión de las 13:40)

## Hecho
- Bots: todos OK en `bots/estado.json` (Explorador 09:39 con 20 virales, Analista 09:41 con 6 vídeos, Estadístico 01:16). Ninguno apagado ni con fallos. Sin relanzamientos.
- Buffer de Earl leído con el conector (solo lectura, organización «My organization»). ORYNAX: `motor/episodes/_produced.json` y los registros de sus flujos de hoy.
- Ideas: nada nuevo en `guiones/propuestos/` (los guiones los escribe Claude desde el 21-12). Experimentos: sin cifras nuevas desde la mañana (se refrescan a las 15:23 UTC); siguen en CIFRA PLANA, no añado aprendizajes.

## Encontrado
- **Los 12 huecos de hoy están programados** (6 por canal). Todos los vídeos duran 51–55 s, en la franja de la norma §18 de Luis (40–60 s).
- El lote de las 09:03 no salió a la primera: 4 producciones de Earl y 4 de ORYNAX se pararon en el control previo («el render guardado no es del commit aprobado») y varias repeticiones fallaron en las pruebas del motor. Se relanzaron y todas acabaron con el QA pasado y programadas en Buffer. En Earl, una tuvo que esperar a la hoja de planos aprobada. Buffer no dio 401 hoy.
- Earl: YouTube va por la API directa (`youtube_via: direct`), por eso en Buffer solo están IG y TikTok (12 posts `scheduled`, sin errores). ORYNAX: YouTube por Buffer.
- ⚠️ **El motor no se actualizó hoy en ORYNAX**: `motor-sync` falló a las 12:14 (Madrid) porque un test (`test_viral_rules::test_all_releases_pass`) rechaza el episodio `2026-12-26-trash-christmas-01-en` de ORYNAX por su `hashtag_set` (la regla de no repetir lo del otro canal). ORYNAX sigue con el motor de ayer. Lo de hoy no se ve afectado, pero mañana habrá que corregir el episodio o la regla.
- Subjefe (ChatGPT): sigue sin ningún informe.

## Propongo
- Para Luis o la próxima sesión del motor: arreglar el `hashtag_set` del episodio de la basura de ORYNAX (o el test) para que `motor-sync` vuelva a pasar.
- Siguen en pie: API de YouTube para ORYNAX y averiguar por qué el lote de las 09:03 choca con el control «render del commit aprobado» (dos días seguidos con relanzamientos).

## Problemas
- Nada roto en la nave. En los canales (solo lectura): `motor-sync` de ORYNAX en rojo y primeros intentos del lote fallidos (ya resuelto con relanzamientos).

## Salidas del día (26-12, comprobado a las 13:50)

| Canal | Hueco | Qué | Estado |
| --- | --- | --- | --- |
| ORYNAX prueba | 13:00 | Villano de dos pies | programada IG + TikTok para las 12:57 (envío sin confirmar: el Buffer de ORYNAX no está en el conector) |
| Earl prueba | 14:00 | ¿Qué día es? | programada IG + TikTok (13:57) |
| ORYNAX prueba | 15:00 | A prueba de mapaches | programada IG + TikTok |
| Earl prueba | 16:00 | Sin ticket | programada IG + TikTok (15:58) |
| ORYNAX prueba | 17:00 | Mapache de oficina | programada IG + TikTok (16:57) |
| Earl prueba | 18:00 | Otra vez quince | programada IG + TikTok (17:57) |
| ORYNAX | 18:00 | Navidad en la basura | programado en 3 redes |
| Earl | 19:00 | Línea recta (parte 2) | IG + TikTok programados (19:02) · YouTube por API |
| ORYNAX | 20:30 | Perro del refugio | programado en 3 redes |
| Earl | 21:30 | La caja de la otra madre (parte 2) | IG + TikTok programados (21:27) · YouTube por API |
| ORYNAX | 23:00 | Algodón de azúcar | programado en 3 redes (22:57) |
| Earl | 00:00 | El carrito abandonado | IG + TikTok programados (23:57) · YouTube por API |
