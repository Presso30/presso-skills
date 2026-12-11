---
name: chrome-cdp
description: Piloter un vrai Chrome (sessions connectées gardées) par des scripts Node + Playwright branchés en CDP, pour automatiser un site ou tester une interface sans dépenser de jetons à chaque clic. À utiliser dès qu'il faut cliquer, remplir, lire une page ou télécharger dans un navigateur de façon répétée, tester une extension Chrome, ou que l'utilisateur parle de CDP, connectOverCDP, Chrome dédié, « 0 token ».
---

# Chrome pilotable (CDP) : l'IA écrit le script une fois, Node fait les clics

Principe : un Chrome **dédié** (son propre profil, ses sessions) écoute sur un port local. Un script Node + Playwright s'y
branche (`connectOverCDP`) et fait toute la boucle (clics, attentes, reprises, téléchargements) sans rappeler l'IA.
L'IA n'intervient qu'au début : explorer 2 ou 3 sélecteurs, écrire le script. Ensuite, une seule commande.

## Outils (globaux)

- Lancer : `scripts/chrome-cdp.sh [nom_profil] [port] [adresse]` (défaut : profil `cdp`, port 9223).
  Profil dans `~/.config/chrome-<nom_profil>` : on s'y connecte une fois à la main, la session reste.
  Profil existant : `playwright-flow` (Google Flow, projet drama, port 9223).
- Explorer : `node scripts/cdp-explorer.mjs` (onglets) puis `node scripts/cdp-explorer.mjs <morceau_d_url>`
  (boutons, liens, champs avec rôle, aria-label et texte). Sortie courte : c'est ce qu'on lit pour écrire le script.
- Playwright : `npm install playwright` dans le dossier du script (ou un Playwright déjà installé).

## Écrire le script

```js
const { chromium } = require(`${process.env.HOME}/.agents/skills/playwright-skill/node_modules/playwright`);
const browser = await chromium.connectOverCDP("http://127.0.0.1:9223");
const page = browser.contexts().flatMap((c) => c.pages()).find((p) => p.url().includes("morceau-de-l-adresse"));
await page.getByRole("button", { name: "Envoyer" }).click();               // cibler par rôle / aria-label
const dl = await Promise.all([page.waitForEvent("download"), page.click('[aria-label="Télécharger"]')]).then(([d]) => d);
await dl.saveAs("/chemin/voulu/fichier.ext");                               // pas dans ~/Téléchargements
await browser.close();                                                      // se détache ; Chrome reste ouvert
```

- Sélecteurs stables : rôle et nom accessible (`getByRole`), `aria-label`, `[role=tab]`, `[role=menuitem]`, `input[type=…]` ;
  jamais les classes CSS générées.
- Lire la page sans capture : `page.evaluate(() => …)` renvoie seulement ce qu'il faut (texte, %, erreurs).
- Le script affiche un résumé court (compteurs, erreurs) : c'est la seule sortie que l'IA relit.
- Exemple complet : un script qui ouvre Google Flow dans le Chrome dédié, remplit les prompts d'un épisode et télécharge les clips.

## Extension Chrome à tester

Ajouter au lancement `--load-extension=<dossier>` (dossier non empaqueté) ; les pages de l'extension sont des onglets
`chrome-extension://<id>/…` visibles par `connectOverCDP` (ouvrir sa page en onglet pour la piloter).

## Limites et sécurité

- Le port n'écoute que sur 127.0.0.1, mais tout programme du poste peut piloter ce Chrome et ses sessions : fermer ce Chrome
  après usage, ne pas y garder de session sensible inutile.
- Respecter les règles de chaque projet : un site que l'utilisateur interdit de toucher (ex. une production) ne se pilote
  jamais, même en lecture ; demander avant toute action qui écrit, publie ou envoie.
- Fermer un Chrome dédié : fermer sa fenêtre, ou `pkill` avec un motif précis sur son `--user-data-dir` qui ne correspond pas
  à la commande en cours.
