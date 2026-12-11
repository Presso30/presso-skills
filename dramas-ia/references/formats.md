# Les gabarits exacts des fichiers

Le vérificateur (`scripts/verifier.py`) lit ces fichiers : garde les titres, les séparateurs « · » et les deux-points tels quels. Ce qui est entre crochets se remplace.

## `SERIE.md`

```
# [TITRE COURT]

## Fiche
Titre-promesse : [le titre long, comme sur les applis de dramas]
Titre court : [2 à 4 mots]
Titre intrigant : [une question ou une image]
Logline : [un personnage rabaissé + l'injustice ou le secret + le retournement promis]
Type : [type]   ·   Épisodes : [N]   ·   Décor : [pays, ville ou époque]
Image-affiche : [la seule image qui vend la série]

## Réglages
- Langue des répliques : anglais
- Format : 9:16
- Durée visée d'un épisode : 70 s
- Durée max d'un clip : 8 s
- Ingrédients max par clip : 3
- Modèle Flow : Veo 3.1 Fast

## Moteur
Échelle de statut : [qui est en haut, qui est en bas, dans quel ordre ça se retourne]
Secret et calendrier : [le secret ; épisode où l'apprennent le spectateur, le héros, le méchant, tout le monde]
Carnet de dettes : [qui doit quoi à qui]
Question de série : [celle à laquelle seul le dernier épisode répond]

## Époque
[seulement pour une histoire d'époque : voir references/personnages-lieux.md]

## Personnages
[une fiche par personnage, au format de references/personnages-lieux.md, avec la ligne Profil Flow]

## Lieux
[par lieu récurrent : nom stable, fonction, prompt d'ancrage en anglais (80 à 150 mots), puis :]
Profil Flow : @loc_[lieu]

## Objets
[par objet qui compte : qui l'a, depuis quand, comment il circule ; son verrou]

## Verrous
- {look} : [phrase en anglais]
- {voix} : [phrase en anglais]
- {sans_texte} : No subtitles, no captions, no on-screen text, no watermark.
- {[nom]} : [phrase en anglais]
```

Les sections « Réglages » et « Verrous » sont obligatoires. Une ligne de verrou commence par `- {nom} :`. Tout `@nom` cité dans un épisode doit apparaître dans `SERIE.md`.

## `CARTE.md`

```
# Carte des épisodes

| # | Titre | Balise | Hook : la rupture visible | Ce qui change (dette ouverte ou payée) | Personnages (4 max) | Lieu | Cliffhanger : la dernière image |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Titre] | [Balise] | [...] | [...] | [...] | [...] | [...] |

## Note de continuité · épisodes 1 à 10
Qui sait quoi : [...]
Dettes ouvertes : [...]   ·   Dettes payées : [...]
Graines plantées pas encore payées : [...]
Objets en jeu : [où ils sont, qui les a]
Tenues et blessures : [...]
```

Une ligne par épisode, avec **exactement** le même titre que dans le fichier de l'épisode. Au-delà de 30 épisodes : la carte complète du bloc en cours, puis une ligne par bloc pour la suite.

## `REGLES.md`

```
# Règles de production

## Règles de la série
- [règle permanente, par exemple : Khady ne porte jamais de rouge]

## Corrections datées
- [AAAA-MM-JJ] · E[NN] clip [NN] · [le problème] → [la règle qui l'évite]
```

Relis ce fichier avant d'écrire les clips d'un nouvel épisode.

## `episodes/E01.md`

````
# ÉPISODE 1 · « [Titre] » · [durée totale] s · [Balise]
Personnages ([nombre]) : [NOMS EN MAJUSCULES, séparés par des virgules]
Lieu : [lieu (moment)] ; [tenues si elles changent]
Reprise : [la dernière image de l'épisode précédent, en une ligne ; pour l'épisode 1 : aucune (ouverture de série)]

## Script

HOOK (0:00 à 0:03)
  État ordinaire : [...]
  Rupture : [...]
  Question : [ce que le spectateur se demande à la seconde 3] ?
  Variantes (épisode 1 seulement) : B. [...] · C. [...]

SCÈNE
  [0:03] [CADRE]. [Action visible, au présent.]
  [0:07] [CADRE]. [PERSONNAGE] ([intention]) : « [Réplique dans la langue des dialogues.] »

BASCULE (vers [0:48])
  [...]

CLIFFHANGER ([0:56] à [1:04]) · type : [type]
  Dernière image : [...]
  Question qui fait enchaîner : [...] ?

Phrase qui gifle : « [...] »
Graines plantées : [...]
Dettes : ouvertes [...] · payées [...]

## Clips

| Clip | Dernière image | Première image du suivant | À vérifier après génération |
| --- | --- | --- | --- |
| 01 | [...] | [...] | [...] |

### Clip 01 · 0:00–0:08 · 8 s
Ingrédients : @char_[prenom], @loc_[lieu]
Répliques : [NOM] « [réplique] »

```text
[le prompt du clip en anglais, avec ses {verrous}]
```

### Clip 02 · 0:08–0:16 · 8 s
...
````

Règles de format :
- Le script est écrit dans la langue de l'utilisateur, les répliques entre « » dans la langue des dialogues.
- Les clips se suivent sans trou ; chaque clip dure au plus la « Durée max d'un clip » des réglages ; la fin du dernier clip est égale à la durée totale de l'en-tête.
- La ligne « Ingrédients » liste au plus « Ingrédients max par clip » références, toutes présentes dans `SERIE.md`. « Ingrédients : aucun » est permis.
- La ligne « Répliques » reprend mot pour mot les répliques du clip (ou « Répliques : aucune »).
- Le prompt de chaque clip contient `{sans_texte}` ; s'il y a des répliques, il contient `{voix}`.
- Le prompt du dernier clip contient « THE VERY LAST FRAME OF THE CLIP IS THIS: ».
