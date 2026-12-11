#!/usr/bin/env bash
# Chrome dédié pilotable par les scripts locaux (CDP), sans toucher au Chrome personnel.
# Usage : chrome-cdp.sh [nom_profil] [port] [adresse]
#   nom_profil : dossier ~/.config/chrome-<nom_profil> (sessions et cookies gardés) ; défaut : cdp
#   port       : port local de pilotage (http://127.0.0.1:<port>) ; défaut : 9223
# Exemples : chrome-cdp.sh                      → profil « cdp », port 9223
#            chrome-cdp.sh playwright-flow 9223 https://flow.google.com   (profil Google Flow existant)
# Chrome refuse le pilotage sur le profil par défaut : un profil dédié est obligatoire.
NOM="${1:-cdp}"; PORT="${2:-9223}"; ADRESSE="${3:-about:blank}"
PROFIL="$HOME/.config/chrome-$NOM"
if curl -s "http://127.0.0.1:$PORT/json/version" >/dev/null 2>&1; then
  echo "Un Chrome pilotable tourne déjà sur le port $PORT." ; exit 0
fi
mkdir -p "$PROFIL"
nohup google-chrome --user-data-dir="$PROFIL" --remote-debugging-port="$PORT" --remote-debugging-address=127.0.0.1 \
  --no-first-run --no-default-browser-check "$ADRESSE" >/dev/null 2>&1 &
for _ in $(seq 1 20); do curl -s "http://127.0.0.1:$PORT/json/version" >/dev/null 2>&1 && { echo "Prêt : http://127.0.0.1:$PORT (profil $PROFIL)"; exit 0; }; sleep 0.5; done
echo "Chrome n'a pas répondu sur le port $PORT." >&2; exit 1
