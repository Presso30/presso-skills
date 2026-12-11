# Google Flow : écrire les clips, générer, contrôler, monter, doubler

Les règles d'écriture des prompts viennent du skill d'Amadou Fall (prompts complets, minutés à la seconde, voix qui disent les bons mots, références nommées). Ce qui change : Flow génère des **clips de 8 secondes au plus** avec Veo 3.1 (4 à 10 s avec Omni Flash), pas des clips de 30 s comme Seedance.

## 1. Ce qu'il faut savoir de Flow (vérifié fin novembre 2026, à revérifier sur le compte)

| Point | Valeur |
| --- | --- |
| Modèles vidéo | Veo 3.1 Lite, Fast, Quality (clips de 8 s) ; Omni Flash (4 à 10 s, 360p ou 720p) |
| Formats | 16:9 et 9:16 |
| Crédits | 50 gratuits par jour ; environ 1 000 par mois avec Google AI Pro, sans report d'un mois sur l'autre |
| Coût d'un clip de 8 s | environ 10 crédits (Lite), 20 (Fast), 100 (Quality) : les chiffres bougent, lis le prix que Flow affiche avant de valider |
| Cohérence | profils de personnages (visage, corps, voix) ; jusqu'à 3 ingrédients (images de référence) par clip |
| Sortie | 1 ou plusieurs vidéos par prompt : **règle toujours la sortie sur 1**, sinon la dépense double |

Les réglages de la série (`## Réglages` dans `SERIE.md`) fixent la durée maximale d'un clip, le nombre maximal d'ingrédients et le modèle. Le vérificateur les lit.

## 2. Découper un épisode en clips

- La durée visée d'un épisode est un réglage de `SERIE.md` (70 s par défaut) : **9 clips de 8 s**, soit 72 s. Pour 60 s, 7 à 8 clips. La durée de l'épisode est la somme de ses clips.
- **Un plan par clip par défaut, deux au plus** (un champ et son contrechamp, par exemple). Veo tient mal trois coupes en 8 secondes.
- Le clip 1 contient le hook (0 à 3 s) et le début de la situation.
- Le **dernier clip** finit sur la dernière image du script : « THE VERY LAST FRAME OF THE CLIP IS THIS: … », tenue une seconde, sans réponse, ni mot, ni sourire après.
- **Une seconde sans parole à la fin de chaque clip** : les répliques arrivent souvent un peu plus tard qu'écrit, et sans cette marge la dernière est coupée.
- **Budget de mots par clip** : 2,5 mots par seconde au plus, sur la durée du clip moins 1,5 s. Pour 8 s, cela fait **16 mots au plus**, toutes répliques comprises. Le vérificateur le contrôle.
- **Les raccords** : les clips se posent bout à bout au montage. Le clip suivant s'ouvre sur un autre cadre que la dernière image du précédent : ça se monte comme une coupe normale. Même lieu et même moment : mêmes verrous, même ligne de chaque personnage, même ambiance. Suis chaque objet : là où il est à la fin d'un clip, il y est au début du suivant.

Sous la section « Clips » de chaque épisode, mets un tableau des raccords : la dernière image de chaque clip, la première du suivant, et ce qu'il faut vérifier après génération.

## 3. Écrire le prompt d'un clip

Chaque prompt se colle seul. Il ne dit jamais « comme avant ». Après une correction, redonne le prompt entier. Les descriptions qui reviennent s'écrivent avec des verrous (`{look}`, `{voix}`, `{tenue_khady_mariage}`) : voir `references/personnages-lieux.md`.

**L'ordre du prompt :**

1. Une phrase qui résume le clip : durée, format, ce qui arrive. À partir du clip 2 : « Opens mid-situation: » suivi de l'état exact où le clip précédent s'arrête.
2. **REFERENCES** : un ingrédient par ligne (`@char_khady`, `@loc_cour_rama`), avec ce qu'il faut en prendre et ce qu'il faut ignorer : le visage dans la vue de gauche de la planche, la tenue dans les deux autres, jamais le visage flouté ni le fond gris. Si la tenue du clip n'est pas celle de la planche, écris-le avec son verrou. Si un visage dérive d'un clip à l'autre, joins plutôt la photo d'identité (`@face_khady`) et écris que le visage vient d'elle.
3. **LOOK** : `{look}`, puis l'objectif (50mm en gros plan, 35mm en plan moyen).
4. **CHARACTERS** : le caractère et la manière de parler de chacun, en une ligne.
5. **WHERE EVERYONE IS** : qui est où, de quel côté de la caméra, ce qu'il y a derrière chacun.
6. **SHOTS** : pour chaque plan, dans cet ordre : le temps (« 0.0–4.5s »), le cadre et l'objectif, qui est à l'image, les gestes minutés (« At 1.2s… »), la réplique minutée, BACKGROUND (ce qu'on voit derrière), « Hard cut. » entre deux plans.
7. **SOUND** : « No music and no score. » (une seule musique se pose sur tout l'épisode au montage) ; l'ambiance ; `{voix}` ; la liste des répliques avec leur temps et qui parle, chacune dite une seule fois : « Lines, each spoken exactly once and nothing else: 1.6s Rama "…" ». « No added words, interjections or laughter. »
8. **KEEP CONSISTENT** : 5 à 8 lignes sur ce que le modèle casse souvent (le visage, la tenue, les places, l'objet qui doit rester au sol, qui ne parle pas), puis `{sans_texte}` et, pour une série d'époque, `{interdits_epoque}`.

**Les voix qui disent les bons mots.** Écris des phrases complètes avec des mots courants. Ne demande jamais d'accent. Un mot mal dit deux fois ne se retente pas : il se remplace par un mot plus courant ou une autre tournure, et la correction s'écrit dans `REGLES.md`.

**Texte à l'écran** : jamais généré. Ce qui doit se lire (un écran de téléphone, une date, « 3 ANS APRÈS ») s'ajoute au montage. Filme surtout le visage de celui qui lit.

## 4. Générer : la marche à suivre

Les règles communes aux deux modes :

1. **Le volume d'abord** : nombre de clips × prix d'un clip × 1,5 à 2 pour les prises ratées. Annonce ce chiffre en crédits Flow et obtiens un **oui clair** avant toute génération. Rappelle le solde de crédits du mois s'il est visible.
2. **L'utilisateur se connecte lui-même à Google.** L'agent ne tape jamais de mot de passe. Le mode turbo et « toujours approuver » restent désactivés.
3. **Les ancres** : pour chaque personnage, la photo d'identité (prompt 1), à faire valider ; puis la planche (prompt 2), générée avec cette photo en référence ; puis le profil Flow avec sa voix. Une image par lieu récurrent, puis son profil. Les images validées vont dans `references/` sous leur nom stable. **Rien ne part en vidéo tant que les ancres ne sont pas validées.**
4. **Le pilote d'abord** : l'épisode 1 seul, clip par clip. Écoute chaque réplique mot par mot. Ne lance la suite qu'après validation.
5. **Tester avant de payer cher** : on peut roder un prompt en Veo 3.1 Lite. Mais un clip Lite **ne se « convertit » pas** en Quality : relancer en Quality redonne un autre clip. Choisis le modèle final dès que le prompt tient.
6. **Avant un gros lot**, lance 2 ou 3 prompts à la main dans Flow : ça évite les blocages « unusual activity ».
7. Les prompts développés (verrous remplacés) se produisent avec :

```bash
python3 <SKILL_DIR>/scripts/developper.py <dossier-de-la-serie> E01
```

Ils sont écrits dans `rendus/E01/prompts/clipNN.txt`, avec un fichier `rendus/E01/prompts/ingredients.tsv` qui liste, par clip, la durée et les ingrédients à joindre.

### Mode A : le navigateur intégré d'Antigravity (par défaut)

Antigravity ouvre Flow dans son navigateur, et l'utilisateur se connecte. L'agent crée le projet Flow (9:16, sortie à 1 vidéo, modèle choisi), crée les profils à partir de `references/`, puis, clip par clip : colle le prompt développé, joint les ingrédients listés, lit le prix affiché, attend l'accord si le lot n'a pas été validé, génère, regarde le clip, le télécharge dans `rendus/EXX/clips/clipNN.mp4`. Plus lent, mais l'utilisateur voit tout.

### Mode B : un serveur MCP Flow (plus automatique)

Des serveurs MCP **non officiels** pilotent Flow dans un Chrome connecté au compte de l'utilisateur, sans clé API. Recommandé : `RohaanA/google-flow-mcp` (profils personnages avec voix, ingrédients, prix lu avant chaque génération, plafond de crédits, mode `dry_run`). Pour Antigravity : `miyakejima/google-flow-mcp`.

À dire à l'utilisateur avant la première utilisation : automatiser le site de Flow peut aller contre les conditions de Google, et ces projets peuvent casser quand Flow change. Avec ce mode : fixe un plafond de crédits par lot, fais un `dry_run` (ou lis le prix) avant chaque lot, et garde la même discipline (ancres validées, pilote d'abord, un clip raté se refait seul).

## 5. Contrôler chaque clip

- **Planche contact** : une image par seconde, pour voir d'un coup d'œil si un visage, une tenue ou un objet a changé :

```bash
ffmpeg -loglevel error -i rendus/E01/clips/clip03.mp4 -vf "fps=1,scale=240:-1,tile=8x1" -frames:v 1 rendus/E01/clips/clip03_planche.png
```

- **Les répliques** : écoute chaque mot. Un mot mal dit → remplace-le dans `E01.md`, redéveloppe, régénère ce clip seul.
- **Les raccords** : compare la dernière image d'un clip et la première du suivant (lumière, tenues, objets, places). Utilise le tableau des raccords de l'épisode.
- **Sous-titres incrustés** : Veo en ajoute parfois. Le clip est à refaire ; renforce `{sans_texte}`.
- **Chaque problème trouvé** devient une ligne datée dans `REGLES.md` (le problème, la règle qui l'évite). Relis `REGLES.md` avant d'écrire les clips de l'épisode suivant.

## 6. Monter l'épisode maître

Les clips d'un même projet Flow ont le même format, ils se collent sans réencodage :

```bash
cd rendus/E01/clips && ls clip*.mp4 | grep -v planche | sort | sed "s/^/file '/; s/$/'/" > liste.txt
ffmpeg -loglevel error -f concat -safe 0 -i liste.txt -c copy ../E01_EN.mp4
```

Si les clips refusent de se coller (formats différents), réencode : remplace `-c copy` par `-c:v libx264 -crf 18 -c:a aac`. Ensuite, si l'utilisateur le demande : une musique de fond unique, baissée sous les voix ; le texte « à ajouter au montage » ; la carte de fin (« La suite sur … »). L'épisode maître reste **sans sous-titres incrustés**, pour pouvoir le doubler proprement.

## 7. Doubler (après un pilote validé)

L'épisode maître en anglais se décline en français et en espagnol, en local : `jianchang512/pyvideotrans` (transcription, séparation des voix et des bruitages, traduction, clonage de voix rôle par rôle), avec un modèle de voix comme Chatterbox, puis un lip-sync comme MuseTalk sur les gros plans. Les sous-titres de chaque langue s'ajoutent en tout dernier, sur chaque version doublée. Les règles d'écriture qui rendent ça possible : une seule voix à la fois, le visage de celui qui parle bien visible sur les répliques importantes, aucun texte généré dans l'image.
