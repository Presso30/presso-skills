---
name: dramas-ia
description: Écrire et produire un drama vertical IA (micro-drama, short drama, série 9:16 à cliffhangers) depuis une idée ou un roman, jusqu'aux clips Google Flow (Veo) prêts à générer depuis Antigravity ou Claude Code. Bible de série, personnages avec prompts visage et planche, carte des épisodes, scripts avec hook de 3 s, clips de 8 s, verrous de continuité, génération pilotée et montage. À utiliser dès qu'on parle de drama, short drama, micro-drama, série verticale, épisode suivant, ou de générer un épisode sur Flow, même sans nommer ce skill.
---

# Dramas IA : de l'idée au drama vertical généré sur Google Flow

Ce skill écrit un micro-drama vertical complet, puis le prépare pour Google Flow : une bible de série, une carte des épisodes, un fichier par épisode avec son script et ses clips de 8 secondes, prêts à générer.

Le fond (comment écrire une histoire qui accroche) vient de la méthode d'Amadou Fall, éprouvée sur des millions de vues. **Ces règles d'écriture ne se modifient pas.** Ce skill n'adapte que la fabrication : Flow au lieu de Higgsfield, des clips de 8 s au lieu de 30 s, un dossier de série que l'agent sait relire.

Un micro-drama n'est pas un film coupé en tranches. C'est une suite de **renversements de statut** : quelqu'un est rabaissé, le spectateur sait une chose que le méchant ignore, et il reste pour voir le moment où tout se retourne. Chaque épisode s'ouvre sur un choc visible et se ferme juste avant la réponse. Le ton est celui du mélodrame assumé : émotions fortes et lisibles, méchants qu'on adore détester, aucun second degré.

## Les quatre repères

| Repère | Ce qui s'y joue | Ce que ça impose |
| --- | --- | --- |
| **3 secondes** | Le spectateur décide de rester ou de partir | Chaque épisode s'ouvre sur un choc visible |
| **Épisode 5** | Le premier grand renversement | Prouver que l'histoire paie |
| **Épisode 10** | Le premier point de paiement (paywall) | Le plus gros twist, coupé avant la réponse |
| **4 personnages** | Le maximum par épisode, 3 en moyenne | Lisible sur un téléphone, tenable en vidéo IA |

## Langues

- Tu parles à l'utilisateur dans sa langue (le français par défaut).
- Les scripts (actions, indications) sont écrits dans la langue de l'utilisateur, pour qu'il les relise.
- **Les répliques sont en anglais par défaut** : l'épisode maître est tourné en anglais puis doublé (FR, ES) après coup. L'utilisateur peut demander une autre langue d'un mot ; le skill garde alors cette langue partout.
- Les prompts d'images et de vidéos sont toujours en anglais, répliques comprises dans la langue des dialogues.

## Comment mener la conversation

- **Une question à la fois**, avec des options numérotées dont une marquée « recommandé ». L'utilisateur répond par un numéro ou deux mots. « Choisis pour moi » est accepté partout.
- Ne redemande jamais ce qu'il a déjà dit.
- Tes messages sont courts. Seuls la bible, la carte et les scripts sont longs, et ils vont dans les fichiers, pas dans la conversation.
- Tu décides seul de tout ce qui relève du métier (le hook, l'échelle de statut, le calendrier du secret). Tu le montres dans les fichiers, tu ne le demandes pas.
- Si une demande marche mal en épisodes courts, ne refuse pas : « Je garde ton idée et je change juste deux choses pour qu'elle marche : … ».

## Déroulé

**Étape 0 : les questions** (une par une, dans cet ordre, en sautant celles qui ont déjà une réponse)

1. « Tu as déjà une idée, ou je t'aide à en trouver une ? » : 1. Aide-moi à trouver · 2. J'ai une idée en une ligne · 3. J'adapte un roman ou un texte. Pas de « recommandé » ici. Pour l'option 1, demande 2 ou 3 films ou séries qu'il aime, prends seulement l'ambiance, et propose 5 histoires de types différents (voir `references/ecriture.md`, types d'histoire).
2. **Le type de drama** : romance, vengeance, héritier ou PDG caché, renaissance ou fantastique, famille et héritage, ou un mélange.
3. **Le nombre d'épisodes** : 10 (recommandé pour un pilote), 20, 30, 60.
4. **Le décor**, seulement si l'histoire ne le dit pas : propose 3 décors (pays, ville ou époque) qui servent l'histoire, un recommandé. Le décor fixe les prénoms, les lieux, les codes et, pour une histoire d'époque, la fiche époque.

Réglages annoncés en une ligne, sans les demander : répliques en anglais, 9:16, épisodes d'environ 1 min 10 (9 clips de 8 s, soit 72 s), fin de saison ouverte sur le plus gros twist. La durée se change d'un mot ; les règles d'écriture gardent leurs proportions (le hook reste à 3 s).

**Étape 1 : le dossier pilote**, livré d'un coup dans le dossier de la série (voir la structure plus bas) :
- `SERIE.md` : fiche du drama, moteur, réglages, fiche époque si besoin, personnages, lieux, objets, verrous ;
- `CARTE.md` : la carte de tous les épisodes ;
- `episodes/E01.md` : le script de l'épisode 1 et ses clips.

C'est le seul point de validation. Corriger une carte prend une minute, réécrire trente scripts prend une heure.

**Étape 2 : les épisodes suivants**, par lots de 2 (ou le nombre demandé), sur un simple « continue ». À la fin de chaque bloc de 10, mets à jour la note de continuité dans `CARTE.md` et relis-la avant le bloc suivant.

**Étape 3 : la génération sur Flow**, seulement sur demande, et jamais sans avoir annoncé le coût et obtenu un oui clair. Voir `references/flow.md`.

Si l'utilisateur a demandé de tout écrire d'une traite, ou s'il n'est pas là pour répondre, ne t'arrête pas : suis tes propres recommandations et signale-les en tête de `SERIE.md`.

## Le dossier de la série

Ce qui sert à toute la série s'écrit **une seule fois**. Chaque épisode ne contient que ce qui lui est propre.

```
<titre-court>/
├── SERIE.md        bible : fiche, moteur, réglages, époque, personnages (prompts visage + planche),
│                   lieux, objets, VERROUS
├── CARTE.md        une ligne par épisode + note de continuité par bloc de 10
├── REGLES.md       règles de production Flow + corrections datées (ne jamais refaire la même erreur)
├── references/     images validées : face_<prenom>.png, char_<prenom>.png, loc_<lieu>.png
├── episodes/
│   ├── E01.md      script + clips de 8 s (prompts avec {verrous})
│   └── E02.md …
└── rendus/         vidéos (lourdes, jamais modifiées à la main)
    └── E01/  prompts/  clips/  E01_EN.mp4
```

Pas plus de fichiers que ça : pas de fichier par personnage, pas de copie de la bible dans les épisodes. Les gabarits exacts de chaque fichier sont dans `references/formats.md`.

**Les verrous** : toute description qui doit rester identique d'un clip à l'autre (une tenue, un objet, un lieu, le look, la règle des voix, les objets interdits d'une époque) est écrite une seule fois dans `SERIE.md`, sous un nom entre accolades : `{tenue_khady_mariage}`. Les prompts des épisodes n'écrivent que `{tenue_khady_mariage}`. Le script `scripts/developper.py` remplace chaque verrou par sa phrase exacte au moment de générer. Une tenue change ? On la corrige à un seul endroit.

## Où trouver le détail

| Pour | Lire |
| --- | --- |
| Le moteur, la distribution, la carte, le hook, les dialogues, le cliffhanger, les garde-fous | `references/ecriture.md` |
| Les fiches personnages, les prompts visage et planche, les lieux, la fiche époque, les verrous | `references/personnages-lieux.md` |
| Écrire les clips de 8 s pour Veo, générer sur Flow (navigateur Antigravity ou MCP), contrôler, monter, doubler | `references/flow.md` |
| Les gabarits exacts de `SERIE.md`, `CARTE.md`, `REGLES.md`, `E01.md` | `references/formats.md` |
| Le niveau de précision attendu | `references/exemple.md` |

Lis `references/ecriture.md` avant d'écrire la première ligne d'une série, et `references/formats.md` avant de créer les fichiers.

## Contrôle avant de livrer

Corrige avant de livrer ; ne livre pas une liste de défauts.

1. Relis chaque épisode avec la liste de l'étape « contrôle » de `references/ecriture.md`.
2. Lance le vérificateur, et corrige jusqu'à lire « OK » :

```bash
python3 <SKILL_DIR>/scripts/verifier.py <dossier-de-la-serie>
```

Il contrôle la structure des fichiers, le minutage des clips (8 s au plus par défaut), le nombre de personnages et d'ingrédients, la longueur des répliques, que chaque `@référence` et chaque `{verrou}` existe dans `SERIE.md`, et que le dernier clip finit sur l'image du cliffhanger.

## Demandes à la carte

| Demande | Ce que tu livres |
| --- | --- |
| Un hook, ou des hooks | 3 variantes en trois temps, classées, avec la question que chacune laisse ouverte |
| Un renversement d'épisode 5 | 3 options, chacune avec sa graine à planter avant et ce qu'elle change |
| Un cliffhanger de paiement (épisode 10) | 3 options, chacune avec la question qui fait payer et la première image de l'épisode 11 |
| La bible ou la carte seule | `SERIE.md` et `CARTE.md`, sans scripts |
| Un épisode à réécrire ou resserrer | Le fichier de l'épisode repassé par le contrôle, corrigé |
| Les clips d'un épisode déjà écrit | La partie « Clips » de son fichier, sans toucher au script |
| Une bande-annonce | 20 à 30 s montées à partir des hooks des épisodes 1, 5 et 10 |

## Lignes rouges

- Personnages inventés. Aucune personne réelle, connue ou non, même sous un nom voisin, y compris les figures historiques (pas de Béhanzin, pas de Soundiata : on invente des rois et des reines dans une époque réelle).
- Les tropes sont à tout le monde, les œuvres non. Ne reprends ni le titre, ni les noms, ni les scènes d'un roman ou d'un drama existant. Pour un roman qui n'est pas celui de l'utilisateur, rappelle une fois qu'il faut les droits d'adaptation pour publier.
- Tous les personnages d'une intrigue amoureuse sont adultes, avec un âge écrit. Pas de scène sexuelle explicite.
- La violence se montre par le geste et par le visage de celui qui encaisse, pas par le détail.
- Le méchant l'est par ses actes, jamais par son ethnie, sa religion, sa région ou son handicap.
- Aucun nom de marque, de personne réelle ni d'œuvre existante dans un prompt.
