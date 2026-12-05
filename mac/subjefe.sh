#!/bin/bash
# Pasada del subjefe (ChatGPT vía Codex) en el Mac. La lanza launchd varias veces al día.
set -u
NAVE="$HOME/nave"
LOGS="$HOME/Library/Logs/nave"
mkdir -p "$LOGS"
LOG="$LOGS/subjefe-$(date +%F).log"
exec >>"$LOG" 2>&1
echo "=== $(date '+%F %T') pasada del subjefe ==="
export PATH="/usr/local/bin:/opt/homebrew/bin:$HOME/.npm-global/bin:$PATH"
# launchd no carga el perfil del Terminal: Node y Codex instalados con nvm hay que cargarlos a mano.
export NVM_DIR="$HOME/.nvm"
set +u; [ -s "$NVM_DIR/nvm.sh" ] && . "$NVM_DIR/nvm.sh" >/dev/null 2>&1; set -u

cd "$NAVE" || { echo "No existe $NAVE"; exit 1; }
git config core.fileMode false
git pull --rebase --autostash -q || { echo "git pull falló"; exit 1; }
[ -f PARAR ] && { echo "PARAR presente: nave detenida"; exit 0; }
command -v codex >/dev/null || { echo "codex no está instalado"; exit 1; }

FECHA=$(TZ=Europe/Madrid date +%F)
HORA=$(TZ=Europe/Madrid date +%H:%M)
PROMPT=$(sed -e "s/{FECHA}/$FECHA/g" -e "s/{HORA}/$HORA/g" -e "s/{HORA_ARCHIVO}/${HORA/:/}/g" mac/subjefe_prompt.md)

# workspace-write: Codex solo puede escribir dentro del repo y sin red.
if ! codex exec --sandbox workspace-write -c approval_policy='"never"' "$PROMPT"; then
  echo "codex exec falló"
  mkdir -p "informes/$FECHA"
  printf '# subjefe · %s\n\n## Problemas\n- La pasada de las %s falló en el Mac (ver ~/Library/Logs/nave).\n' "$FECHA" "$HORA" \
    > "informes/$FECHA/subjefe-${HORA/:/}.md"
fi

# Solo se suben las carpetas que el subjefe puede tocar; el resto se descarta.
git add informes guiones/propuestos bandeja 2>/dev/null
git checkout -- manuales controles bots mac panel .github 2>/dev/null
if ! git diff --cached --quiet; then
  git -c user.name="ChatGPT subjefe" -c user.email="nave-subjefe@users.noreply.github.com" \
    commit -q -m "Subjefe $FECHA $HORA"
  git pull --rebase --autostash -q
fi
# Sube también pasadas anteriores que no se pudieron subir.
if [ -n "$(git log origin/main..HEAD --oneline 2>/dev/null)" ]; then
  git push -q && echo "Subido." || echo "PUSH FALLÓ: revisa el token (bash ~/nave/mac/token.sh)"
fi
git clean -fdq -- manuales controles bots mac panel .github 2>/dev/null
echo "=== fin ==="
