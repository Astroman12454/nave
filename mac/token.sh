#!/bin/bash
# Guarda (o sustituye) el token de GitHub del subjefe en el llavero del Mac y lo comprueba.
cd "$HOME/nave" || exit 1
git config core.fileMode false
printf 'protocol=https\nhost=github.com\n\n' | git credential-osxkeychain erase 2>/dev/null
echo "Pega el token de GitHub (empieza por github_pat_; no se verá) y pulsa Enter:"
read -rs TOKEN </dev/tty
TOKEN=$(printf '%s' "$TOKEN" | tr -d '[:space:]')
case "$TOKEN" in github_pat_*|ghp_*) ;; *) echo "Eso no parece un token de GitHub. Vuelve a lanzar esto."; exit 1;; esac
printf 'protocol=https\nhost=github.com\nusername=Astroman12454\npassword=%s\n\n' "$TOKEN" | git credential-osxkeychain store
unset TOKEN
git pull --rebase --autostash -q
if GIT_TERMINAL_PROMPT=0 git push -q 2>&1; then
  echo "✓ Token correcto. Pasadas pendientes subidas."
else
  echo "✗ GitHub rechaza el token: revisa que tenga acceso al repo nave con Contents: Read and write."
fi
