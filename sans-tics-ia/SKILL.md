---
name: sans-tics-ia
description: Écrire, relire ou réécrire un texte (français ou anglais) sans les tics qui trahissent une IA, et construire des pages web sans les marqueurs visuels « fait par IA ». Fusionne avoid-ai-writing, beautiful-prose, humanizer et stop-slop, d'après les listes de Wikipédia. Utilise ce skill pour tout texte destiné à d'autres lecteurs (CV, lettre de motivation, dossier de bourse, post LinkedIn, page de site, rapport, e-mail, README, message de commit) et pour toute création ou retouche de site, ainsi que dès que l'utilisateur dit « ça sent l'IA », « enlève les tics », « humanise », « rends ça naturel », « sans tirets », « pas d'emojis », même s'il ne nomme pas ce skill.
---

# Sans tics IA

Un lecteur qui repère un texte « écrit par une IA » cesse de croire le reste. Un modèle de langage choisit par défaut la formulation qui convient au plus grand nombre de lecteurs ; une personne écrit pour un lecteur et un sujet précis, avec des choix inégaux et concrets. Chaque tic ci-dessous est une de ces formulations par défaut. Le but : un texte où chaque phrase apporte quelque chose que le lecteur n'avait pas.

Catalogue complet avec exemples avant/après et listes de mots : `references/tics.md`. Le lire pour un audit approfondi ou en cas de doute sur un motif.

Pour la relecture de la langue (orthographe, accords, typographie française) : `references/relecture-fr.md`. Le lire quand l'utilisateur demande une correction, pas seulement une réécriture de ton.

## Méthode

1. Repérer. Lire tout le texte et marquer les tics, des plus sûrs aux plus faibles (niveaux ci-dessous). Regarder aussi la forme des paragraphes : trois exemples parallèles ou la même phrase de chute après chaque section sont le même tic à plus grande échelle.
2. Réécrire. Garder chaque fait, nom, chiffre, date et citation. Raccourcir, fusionner, changer la structure si besoin. Écrire chaque idée directement au lieu de rapiécer les mots signalés un par un.
3. Vérifier que la réécriture n'a perdu ou changé aucun fait. Puis relire à voix haute. Les tics qui survivent le plus souvent : contraste « pas X mais Y », phrase de chute, triplet, tiret, libellé en gras.
4. Lancer le vérificateur sur le fichier :
   ```bash
   python3 ~/.claude/skills/sans-tics-ia/scripts/verifier.py <fichier> [...]
   ```
   Formats : txt, md, html, css, tex, docx, pdf. Il trouve ce qui se repère mécaniquement (tirets, emojis, mots, tournures, marqueurs visuels). Le rythme, les triplets et le ton restent à juger soi-même.

Si l'utilisateur fournit un texte à lui comme modèle, son style prime : s'il met des tirets, on en garde autant. Un texte personnel garde ses opinions, ses doutes et ses apartés ; un texte technique ou administratif reste neutre et simple.

## Ce qu'on n'ajoute jamais en réécrivant

Le piège de l'« humanisation » est de remplacer un style IA par un autre. Ne jamais introduire :
- un fait, un chiffre, un nom ou un outil absent de la source (signaler le manque à l'utilisateur au lieu de l'inventer) ;
- une expérience ou une opinion que l'auteur n'a pas exprimée (« d'après mon expérience », « je l'avoue ») ;
- de fausses confidences (« soyons honnêtes », « voici le truc ») ou un faux contradicteur (« tout le monde pense X, à tort ») ;
- des phrases hachées en fragments pour créer du rythme.

## Les tics, par niveau de certitude

Niveau 1, signes quasi certains : corriger dès la première occurrence.
- Restes de conversation : « Bien sûr ! », « Excellente question », « J'espère que cela vous aide », « N'hésitez pas à », « Voici une version améliorée », « Tout à fait », « Absolument ».
- Mentions des limites du modèle : « selon mes dernières données », « je n'ai pas accès à ».
- Contraste mis en scène : « ce n'est pas X, c'est Y », « non seulement X mais aussi Y », « pas de X, pas de Y, juste Z », « X plutôt que Y » quand personne n'a dit X.
- Phrase de chute ou fragment théâtral : « Et ça compte. », « Rapide. Simple. », « C'est là que tout change. »
- Échauffement avant l'idée : « Voici l'essentiel », « Soyons clairs », « Parlons de », « Plongeons dans ».
- Aphorisme creux : « Moins un marteau, plus un scalpel », « La donnée est le nouveau pétrole ».
- Réponse à une objection que personne n'a faite.

Niveau 2, signes forts : corriger avant tout envoi.
- Importance gonflée : « joue un rôle crucial », « marque un tournant », « témoigne de », « ouvre la voie », « s'inscrit dans une dynamique », « impact durable ». Garder le fait, retirer l'importance.
- Commentaire creux en fin de phrase : « …, contribuant ainsi à », « …, soulignant », « …, renforçant ».
- Ton publicitaire : « incontournable », « de pointe », « révolutionnaire », « niché au cœur de », « riche patrimoine ».
- Autorité vague : « les experts estiment », « de nombreux observateurs », « selon plusieurs sources ».
- Lien vague : « associé à », « en lien avec », sans dire quel lien.
- Détour autour de « être » et « avoir » : « se positionne comme », « constitue », « représente », « fait office de », « dispose de ».
- Vocabulaire IA en grappe (trois mots ou plus dans un paragraphe) : crucial, essentiel, primordial, clé, pivot, robuste, holistique, synergie, levier, tirer parti, favoriser, paysage, écosystème, dynamique, approfondi, exhaustif ; en anglais delve, tapestry, testament, pivotal, underscore, showcase, leverage, vibrant, intricate, landscape, seamless.
- Ouverture creuse : « Il est important de noter que », « Il convient de souligner », « Dans un monde en constante évolution », « À l'ère du numérique ».
- Conclusion qui résume : « En résumé », « En conclusion », « Au final », section « Défis et perspectives ». S'arrêter au dernier fait concret.
- Gras décoratif et listes à libellé en gras (« **Expertise :** … »). Transformer en phrase si le libellé n'apporte rien.
- Titres décoratifs : majuscule à chaque mot, emojis, flèches (→), titre en question, titre répété par la première phrase.
- Emojis dans un texte professionnel.

Niveau 3, signes faibles seuls : agir quand ils s'accumulent.
- Tirets cadratins et demi-cadratins (— –). Rares en français courant. Dates : « 2019 à 2025 » ; incise : virgules ou parenthèses ; puces : point.
- Triplets systématiques (trois adjectifs, trois exemples, trois puces). Garder le nombre réel d'éléments.
- Phrases de même longueur à la suite, paragraphes tous de même taille, plusieurs phrases qui commencent par le même mot.
- Transitions en série : « En outre », « De plus », « Par ailleurs », « Néanmoins », « Ainsi » ; en anglais Moreover, Furthermore, Additionally.
- Quantificateurs vagues et précautions empilées : « divers », « nombreux », « particulièrement », « pourrait potentiellement ».
- Fourchettes de convenance (« de 5 à 10 minutes ») là où un chiffre existe.
- Synonymes qui tournent pour éviter de répéter un nom.
- Apostrophes et guillemets droits et courbes mélangés dans un même document.

## Pages web

En plus des règles de texte, une page ne doit pas avoir :
- de faux avis, faux logos clients ou chiffres inventés (« +50 000 utilisateurs ») ;
- de dégradé violet, de bouton pilule (rayon d'arrondi énorme), de titre en italique avec un mot mis en relief ;
- d'image générée par IA (préférer de vraies photos ou captures, ou rien) ;
- de fausse barre de navigateur, de faux cadre de téléphone ou de fausse fenêtre de code dessinés à la main ;
- trop d'animations (une ou deux discrètes, avec `prefers-reduced-motion`) ;
- de badge ou balise IA (« Built with… », `<meta name="generator">`, « généré par IA ») ;
- d'adresse d'hébergeur gratuit quand le site sert à vendre ou à postuler : prendre un vrai nom de domaine.

Pour un audit de design complet (typographie, couleurs, mise en page), utiliser le skill `impeccable` (`/impeccable audit`).

## Quand ne pas corriger

Un tic isolé peut être un choix délibéré. Laisser un mot signalé dans une citation, un titre d'œuvre, un nom propre (Jean-Baptiste), un sens technique (clé d'API, test robuste) ou un passage qui parle du mot lui-même. Les formules de politesse d'une lettre existaient avant les chatbots. Garder ce qui porte la voix de l'auteur : un détail inattendu, une hésitation, un aparté. Plusieurs signes ensemble font la preuve, un seul ne la fait pas.

Si le texte est déjà bon, le dire et ne faire que les coupes nécessaires.

## Rendu

- Texte collé : la version réécrite, puis la liste courte des tics retirés.
- Fichier : relire le fichier entier, ne modifier que la prose (pas le code, les chemins, les données ni les liens), lancer le vérificateur, puis résumer ce qui a changé.
- Usage interne (CV, commit, document produit dans une autre tâche) : appliquer les règles en silence et livrer le texte final.

## Sources

[WP:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) ; [Aide:Identifier l'usage d'une IA générative](https://fr.wikipedia.org/wiki/Aide:Identifier_l'usage_d'une_IA_g%C3%A9n%C3%A9rative) ; [blader/humanizer](https://github.com/blader/humanizer) ; [hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop) ; [conorbronsdon/avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing) ; [sam-paech/slop-forensics](https://github.com/sam-paech/slop-forensics) ; skill local beautiful-prose ; articles français cités dans `references/tics.md`. Consultés le 15/11/2026.
