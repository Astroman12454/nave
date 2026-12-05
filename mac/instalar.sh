#!/bin/bash
# Instala el subjefe de la nave en el Mac de Luis. Se puede ejecutar varias veces sin romper nada.
set -e
NAVE="$HOME/nave"
REPO="https://github.com/Astroman12454/nave.git"
PLIST="$HOME/Library/LaunchAgents/com.nave.subjefe.plist"
export PATH="/usr/local/bin:/opt/homebrew/bin:$HOME/.npm-global/bin:$PATH"

paso() { printf '\n\033[1m▶ %s\033[0m\n' "$1"; }

paso "1/5 Comprobando git"
command -v git >/dev/null || { echo "Falta git: ejecuta  xcode-select --install  y vuelve a lanzar esto."; exit 1; }
git config --global credential.helper osxkeychain

paso "2/5 Comprobando Codex"
if ! command -v codex >/dev/null; then
  if command -v npm >/dev/null; then
    npm install -g @openai/codex || { mkdir -p "$HOME/.npm-global"; npm config set prefix "$HOME/.npm-global"; npm install -g @openai/codex; }
  else
    echo "Falta Node.js. Instálalo desde https://nodejs.org (botón LTS) y vuelve a lanzar esto."; exit 1
  fi
fi
codex --version
if ! codex login status >/dev/null 2>&1; then
  echo "Inicia sesión con tu cuenta de ChatGPT en la ventana del navegador que se abre:"
  codex login
fi

paso "3/5 Descargando la nave en $NAVE"
if [ -d "$NAVE/.git" ]; then git -C "$NAVE" pull -q; else git clone -q "$REPO" "$NAVE"; fi

paso "4/5 Comprobando permiso para subir a GitHub"
if ! GIT_TERMINAL_PROMPT=0 git -C "$NAVE" push --dry-run -q 2>/dev/null; then
  echo "Hace falta un token de GitHub (ver instrucciones de Claude). Pégalo aquí (no se verá) y pulsa Enter:"
  read -rs TOKEN </dev/tty
  printf 'protocol=https\nhost=github.com\nusername=Astroman12454\npassword=%s\n\n' "$TOKEN" | git credential-osxkeychain store
  unset TOKEN
  git -C "$NAVE" push --dry-run -q && echo "Permiso OK."
fi

paso "5/5 Programando las pasadas (10:30, 15:30, 20:30 y 23:30)"
chmod +x "$NAVE/mac/subjefe.sh"
mkdir -p "$HOME/Library/LaunchAgents"
cat > "$PLIST" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>com.nave.subjefe</string>
  <key>ProgramArguments</key><array><string>/bin/bash</string><string>$NAVE/mac/subjefe.sh</string></array>
  <key>StartCalendarInterval</key><array>
    <dict><key>Hour</key><integer>10</integer><key>Minute</key><integer>30</integer></dict>
    <dict><key>Hour</key><integer>15</integer><key>Minute</key><integer>30</integer></dict>
    <dict><key>Hour</key><integer>20</integer><key>Minute</key><integer>30</integer></dict>
    <dict><key>Hour</key><integer>23</integer><key>Minute</key><integer>30</integer></dict>
  </array>
  <key>StandardOutPath</key><string>$HOME/Library/Logs/nave/launchd.log</string>
  <key>StandardErrorPath</key><string>$HOME/Library/Logs/nave/launchd.log</string>
</dict></plist>
EOF
mkdir -p "$HOME/Library/Logs/nave"
launchctl unload "$PLIST" 2>/dev/null || true
launchctl load "$PLIST"

printf '\n\033[1;32m✓ Subjefe instalado.\033[0m Lanzando una primera pasada de prueba (tarda unos minutos)...\n'
/bin/bash "$NAVE/mac/subjefe.sh"
tail -n 5 "$HOME/Library/Logs/nave/subjefe-$(date +%F).log"
echo "Listo. Puedes cerrar esta ventana."
