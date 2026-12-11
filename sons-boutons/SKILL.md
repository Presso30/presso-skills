---
name: sons-boutons
description: Ajouter des sons de clic et d'interrupteur enregistrés (button-sounds, MIT) à une vidéo, un site, une application, une présentation ou un jeu. À utiliser dès qu'on parle de bruit de clic, de son de bouton, d'effets sonores d'interface ou de sound design d'une vidéo.
---

# Sons de boutons

Collection button-sounds de Josh W. Comeau (https://github.com/joshwcomeau/button-sounds, démo https://buttons.joshwcomeau.com), à copier en local (v1.0.0), par exemple dans `assets/button-sounds/` : `mp3/` (57 fichiers), `exemples/`, `LICENSE`, paquet `.tgz`.

## Dans une vidéo ou une présentation

Chaque MP3 contient 4 à 8 prises : 1 s de silence, puis à chaque seconde un appui (0,2 s) suivi de son relâchement (0,8 s). Découper une prise avant de l'utiliser :

    ffmpeg -ss 1 -t 1 -i assets/button-sounds/mp3/ps5-clicky.mp3 clic.wav

Prises suivantes : `-ss 2`, `-ss 3`, `-ss 4`. Varier les prises quand le même son revient.

## Dans un site ou une application JavaScript

`npm install button-sounds` dans le projet (documentation : dossier `docs/` du dépôt). Volume entre 25 et 50 %, avec un bouton pour couper le son.

## Licence

MIT : garder le fichier `LICENSE` et le nom de l'auteur avec les fichiers redistribués.
