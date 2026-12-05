# La Nave

Centro de operaciones de los canales **Mayday Atlas** y **ORYNAX**.
Los bots trabajan 24 h, ChatGPT hace de subjefe y Claude supervisa 1–2 veces al día.
Ningún vídeo se publica sin el «publica» de Luis.

## Jerarquía

| Nivel | Quién | Qué hace |
| --- | --- | --- |
| 1 | Luis | Aprobación final («publica» / «rechaza») desde el móvil |
| 2 | Claude | Cerebro: revisa informes, aprueba guiones, mantiene `manuales/` y `controles/` |
| 3 | ChatGPT (Codex, en el Mac) | Subjefe: reparte tareas, revisa a los bots entre revisiones de Claude, guiones de ORYNAX |
| 4 | Bots | Explorador, Analista, Guionista Mayday Atlas, Revisor de calidad, Productor, Estadístico |

## Estructura

```
manuales/    reglas de cada canal (solo las edita Claude)
controles/   comprobaciones automáticas que bloquean errores repetidos (solo Claude)
bots/        código y configuración de cada bot
bandeja/     tareas pendientes, una carpeta por bot
informes/    AAAA-MM-DD/<bot>.md — todo lo que hace cada bot queda escrito
guiones/     propuestos/ (bots y subjefe) y aprobados/ (Claude)
panel/       estado.md — estado de cada bot y vídeos esperando el «publica»
```

## Reglas de escritura

- Cada bot escribe solo en `informes/` y `guiones/propuestos/`.
- Solo Claude cambia `manuales/` y `controles/`.
- Solo Luis manda un vídeo a publicación.

## Seguridad

- El repo es **público**: ninguna clave en el código. Las claves van en GitHub Secrets o en el llavero del Mac.
- Ningún bot usa APIs de pago. Si se acaba el plan gratuito, el bot se para y lo anota.
- Tres fallos seguidos de un bot = el bot se apaga y lo marca en el panel.
- **Interruptor general:** si existe un archivo llamado `PARAR` en la raíz del repo, toda la nave se detiene.

## Subjefe en el Mac

Instalación (una vez, en el Terminal del Mac):

```bash
bash <(curl -fsSL https://raw.githubusercontent.com/Astroman12454/nave/main/mac/instalar.sh)
```

Pasadas a las 10:30, 15:30, 20:30 y 23:30 (si el Mac está dormido, se hace al despertar). Registros en `~/Library/Logs/nave/`.

## Repos de los canales

- Mayday Atlas: [disaster-shorts-lab/disaster-autopilot](https://github.com/disaster-shorts-lab/disaster-autopilot)
- ORYNAX: Astroman12454/YouTube-autopilot (privado)

## Fases

1. **Esqueleto** ✓
2. **Explorador + Analista** ✓ (en prueba)
3. **Guionista Mayday Atlas + revisiones de Claude** ✓ (en prueba)
4. **ChatGPT subjefe + ORYNAX** ← en curso
5. Unión con los motores: Productor y Revisor de calidad
6. Estadístico y ciclo de mejora
