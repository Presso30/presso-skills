# Personnages, lieux, époque et verrous

Tout ce fichier s'écrit dans `SERIE.md`, une seule fois pour toute la série. Les fiches et les deux prompts par personnage reprennent mot pour mot la méthode d'Amadou Fall : elle a été rodée pour garder le même visage d'un plan à l'autre.

## Les personnages

Une fiche par personnage :

```
PRÉNOM NOM, âge · fonction
Veut : …   Cache : …   Faille : …
Statut : au départ → à la fin
Voix : deux traits et une tournure qui n'appartient qu'à lui
Signature visuelle : UN élément constant (coiffure, couleur, accessoire) qui le fait reconnaître en une demi-seconde
Prompt 1, le visage (anglais, 90 à 130 mots) : une photo d'identité, avec l'origine précise et l'âge, le visage trait par trait, la carnation nommée avec précision, la texture réelle de la peau, la coiffure
Prompt 2, la planche (anglais, 110 à 150 mots) : les trois vues dans une seule image, générée avec la photo du visage jointe en référence, avec la morphologie et la tenue de la tête aux pieds
```

- Prénoms du marché visé, tous différents à l'oreille et à l'initiale (pas d'Awa et d'Aïda dans la même série). Aucun nom de personne réelle : vérifie que l'association prénom et nom n'est pas celle d'une personnalité connue du marché visé.
- Dans ces deux prompts, chaque personnage reçoit une carnation et une morphologie différentes, et la mention « no skin smoothing, no skin lightening ». Sinon le modèle rend deux fois le même visage, lissé et éclairci.
- **Deux prompts séparés par personnage, à lancer dans cet ordre.** Le prompt 1 donne le visage seul, en photo d'identité : de face, tête droite, expression neutre, fond gris clair uni, lumière douce de face. On le fait valider et on l'enregistre sous `face_prenom`. Le prompt 2 donne la planche, générée avec cette photo jointe en référence et enregistrée sous `char_prenom` : une seule image à trois vues côte à côte sur fond gris neutre, à gauche le visage en gros plan, net ; au centre le personnage debout de face, en pied, le visage flouté ; à droite le personnage debout de dos, en pied. Le visage se décrit dans le prompt 1, la morphologie et la tenue dans le prompt 2. Une photo d'identité est neutre : le sourire en coin ou le regard dur se jouent dans les prompts vidéo, pas ici.
  - Le prompt 1 commence par « Photorealistic passport-style identity photo of [origine, âge]. Head and shoulders, facing the camera straight on, head level, neutral expression, mouth closed, eyes open looking into the lens. » et se termine par « Plain light grey background, even soft frontal light, no shadow on the face or on the background, sharp focus on the eyes, 85mm lens look. No text, no border, no watermark, no document or card around the photo. »
  - Le prompt 2 commence par « Photorealistic character sheet of the [man ou woman] in the attached identity photo: same face, same skin tone, same hair, unchanged. One image with three panels side by side on a plain neutral grey studio background. » et se termine par « Left panel: close-up head-and-shoulders portrait, face sharp and fully visible, identical to the identity photo. Center panel: full-body standing front view from head to feet, face deliberately blurred, outfit sharp. Right panel: full-body standing back view from head to feet. Same person, same outfit and same soft directional light in all three panels, 85mm lens look. Visible natural skin texture, no skin smoothing, no skin lightening. No text, no labels. »
- Aucun personnage ne disparaît plus de 5 épisodes sans qu'une réplique ou un message dise où il est.

**Les lieux** suivent la même économie : 1 lieu par épisode, 2 au maximum ; 4 à 6 lieux récurrents pour 10 épisodes, 8 à 10 pour une série longue. Chaque lieu a une fonction (la maison où l'on humilie, le bureau où l'on décide, la rue où l'on est seul) et un nom stable. Chaque lieu récurrent reçoit aussi son prompt d'ancrage (anglais, 80 à 150 mots) : le lieu vide de personnes, en angle trois quarts, avec ses matières, sa lumière et les objets que les scènes attendent. Personnages et lieux ont chacun un nom de fichier stable, noté sur la fiche et repris dans tous les prompts : `@char_khady`, `@loc_cour_rama`.


## Ce qui change sur Google Flow

- **Les noms de fichiers d'Amadou restent** : `face_<prenom>.png` (photo d'identité), `char_<prenom>.png` (planche), `loc_<lieu>.png` (lieu), rangés dans `references/`. Dans les prompts, on cite `@char_<prenom>` et `@loc_<lieu>`.
- **Un profil Flow par personnage** : Flow sait garder un personnage (visage, corps, voix) d'un clip à l'autre. On crée le profil avec la photo d'identité et la planche, et on lui choisit **une voix** parmi celles que Flow propose. Le nom de cette voix s'écrit dans la fiche (`Voix Flow : …`) et ne change plus jamais.
- **Un profil par lieu récurrent** : Flow n'a pas de profil de lieu. L'astuce qui marche est de créer le lieu comme un profil de personnage (nommé `loc_<lieu>`), avec son image d'ancrage. Le décor reste alors le même d'un plan à l'autre.
- **Trois ingrédients au plus par clip** (à vérifier sur ton compte) : en général deux personnages et un lieu. C'est une raison de plus pour tenir la règle des deux visages nets par plan.

Ajoute donc à chaque fiche, sous les deux prompts :

```
Profil Flow : @char_khady   ·   Voix Flow : <nom de la voix choisie>   ·   Âge écrit : 25
```

## La fiche époque (histoires d'époque ou de pays précis)

Pour une histoire qui ne se passe pas aujourd'hui (royaume du Dahomey au XVIIIᵉ siècle, empire du Mali, Afrique coloniale, années 1980 à Abidjan), ajoute dans `SERIE.md`, avant les personnages, une fiche époque :

```
ÉPOQUE : royaume fictif inspiré du Dahomey, vers 1750, saison sèche
Matières et architecture : murs de terre rouge crue, bas-reliefs, toits de chaume, cours intérieures, nattes, poteries
Vêtements : pagnes tissés à la main, toges, bonnets et coiffures du rang, bijoux de laiton, perles et cauris
Objets de l'époque : calebasses, sièges sculptés, récades, tambours, lances, cauris en guise de monnaie
Lumière : soleil dur de midi, feux et lampes à huile la nuit
Objets interdits : {interdits_epoque}
```

Le verrou `{interdits_epoque}` liste ce que le modèle glisse tout seul et qu'il ne faut jamais voir : `no phones, no plastic, no glass bottles, no wristwatches, no modern clothing, no zippers, no printed logos, no electric light, no cars`. Il se colle dans chaque prompt vidéo de la série.

**Contre l'Afrique « générique »** : les modèles vidéo ont tendance à tout ramener à une image unique (pagne, case, savane). Décris toujours précisément le tissu, la coiffure, le bijou, la matière du mur, la nourriture, comme dans la fiche ci-dessus. Les personnages historiques réels restent interdits : on invente des rois, des reines et des généraux plausibles dans une époque réelle.

Pour une histoire d'aujourd'hui, la fiche époque est inutile, mais un verrou `{interdits_serie}` peut servir (par exemple : `no logos, no readable brand names, no text on screens`).

## Les verrous

Un verrou est une description qui doit rester identique partout où elle apparaît. On l'écrit une seule fois, dans la section « Verrous » de `SERIE.md`, sous un nom entre accolades, en anglais (c'est le texte qui part dans les prompts) :

```
## Verrous
- {look} : Vertical 9:16. Clean modern digital cinema look, rich saturated colours, shallow depth of field.
- {voix} : Every spoken line is in English, exactly the words in quotes; nobody speaks any other language. Voices: clear, well-articulated English at an unhurried pace, clean close dialogue recording, dry, no echo.
- {sans_texte} : No subtitles, no captions, no on-screen text, no watermark.
- {tenue_khady_mariage} : white satin wedding gown with a long lace veil, henna on both hands
- {bracelet} : a thin engraved silver bangle, slightly tarnished
```

- Crée un verrou pour : le look de la série, la règle des voix, l'absence de texte, chaque tenue qui revient, chaque objet qui compte, et les interdits d'époque.
- Les prompts des épisodes n'écrivent que `{tenue_khady_mariage}`, jamais la description à la main. Le script `developper.py` fait le remplacement au moment de générer.
- Une tenue change en cours d'histoire ? Crée un nouveau verrou (`{tenue_khady_ville}`) et écris dans le script quand elle change. Ne modifie un verrou existant que si tu veux vraiment changer tous les épisodes qui l'utilisent.
- Ne demande jamais d'accent dans la règle des voix : l'IA déforme alors les mots.
