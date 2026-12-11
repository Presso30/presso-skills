# Exemple de niveau attendu

Cet exemple montre le niveau de précision attendu. Il ne se réutilise jamais tel quel. La fiche, la carte et le script viennent de l'exemple d'Amadou Fall (type : héritière cachée, 10 épisodes, 5 personnages). Les répliques sont passées en anglais et les clips sont écrits pour Flow (8 s).

**Titre-promesse** : « Chassée le jour de mon mariage, je suis la fille de l'homme le plus riche du pays »

**Logline** : chassée de son propre mariage par sa belle-mère, une orpheline apprend que l'homme le plus riche du pays la cherche depuis vingt ans : son père.

## Une fiche personnage (dans `SERIE.md`)

```
KHADY DIENG, 25 ans · protagoniste
Veut : être reconnue comme quelqu'un.   Cache : rien, c'est elle qu'on a cachée.   Faille : pardonne trop vite.
Statut : orpheline chassée → héritière qui dicte ses conditions
Voix : parle bas, phrases courtes ; ne supplie jamais, elle annonce.
Signature visuelle : chignon haut de tresses fines ; le bleu roi est sa couleur.
Prompt 1, le visage : Photorealistic passport-style identity photo of a Senegalese Wolof woman, 25. Head and shoulders, facing the camera straight on, head level, neutral expression, mouth closed, eyes open looking into the lens, both ears visible. Oval face, high cheekbones, soft jawline, full lips. Long thin braids gathered in a high bun. Deep brown skin with warm golden undertones, color-accurate, visible natural skin texture with pores, subtle natural sheen on the forehead and cheekbones, no skin smoothing, no airbrushing, no skin lightening. Small gold stud earrings, neckline of a royal-blue cotton dress. Plain light grey background, even soft frontal light, no shadow on the face or on the background, sharp focus on the eyes, 85mm lens look. No text, no border, no watermark, no document or card around the photo.
Prompt 2, la planche : Photorealistic character sheet of the woman in the attached identity photo: same face, same skin tone, same hair, unchanged. One image with three panels side by side on a plain neutral grey studio background. A Senegalese woman, 25, slender. Long thin braids gathered in a high bun, small gold stud earrings, royal-blue cotton dress, flat leather sandals. Left panel: close-up head-and-shoulders portrait, face sharp and fully visible, identical to the identity photo. Center panel: full-body standing front view from head to feet, face deliberately blurred, outfit sharp. Right panel: full-body standing back view from head to feet. Same person, same outfit and same soft directional light in all three panels, 85mm lens look. Visible natural skin texture, no skin smoothing, no skin lightening. No text, no labels.
Profil Flow : @char_khady   ·   Voix Flow : [voix choisie dans Flow]   ·   Âge écrit : 25
```

## Trois lignes de la carte (dans `CARTE.md`)

| # | Titre | Balise | Hook : la rupture visible | Ce qui change (dette ouverte ou payée) | Personnages (4 max) | Lieu | Cliffhanger : la dernière image |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | La valise | Hook et mise en place | La main de la mariée s'avance vers l'alliance ; une valise s'écrase à ses pieds | Khady est chassée devant les invités, Idrissa se tait ; un bracelet gravé tombe de la valise. Dettes ouvertes : Rama, Idrissa, Yacine | Khady, Rama, Idrissa, Yacine (4) | Cour de Rama | Un inconnu au téléphone : « Your father has been looking for you for twenty years. » |
| 5 | La gravure | Premier renversement | Yacine, le bracelet au poignet, se jette dans les bras de Babacar : « Daddy! » | Il demande ce que dit la gravure ; Yacine se tait ; depuis la porte, Khady la récite par cœur. Dette de Yacine payée | Khady, Rama, Babacar, Yacine (4) | Salon de Rama | Babacar, à Rama : « Who threw my daughter out? » |
| 10 | Le stylo | Le plus gros twist | Second mariage : la main de Khady s'avance vers le stylo, et le repose | Elle fait écouter à tous le message vocal d'Idrissa : il l'épousait pour les parts de son père. Dette de l'épisode 1 payée | Khady, Idrissa, Babacar, Rama (4) | Salle de cérémonie | Babacar ouvre l'enveloppe du laboratoire : « This test says you are not my daughter. » |

## Le fichier de l'épisode 1 (`episodes/E01.md`, extraits)

```
# ÉPISODE 1 · « La valise » · 64 s · Hook et mise en place
Personnages (4) : KHADY, RAMA, IDRISSA, YACINE
Lieu : cour de la maison de Rama, jour, tente blanche, invités de dos et flous. Khady en robe de mariée blanche, Yacine en tailleur rouge.
Reprise : aucune (ouverture de série)

## Script

HOOK (0:00 à 0:03)
  État ordinaire : GP. La main de Khady, ornée de henné, s'avance vers l'alliance posée sur un coussin.
  Rupture : une valise s'écrase dans la poussière à ses pieds ; l'alliance roule au sol.
  Question : qui chasse la mariée le jour de son mariage, et pourquoi ?
  Variantes (épisode 1 seulement) : B. Rama jette une liasse de billets au visage de la mariée ; ils retombent sur sa robe blanche. · C. Le stylo de la mariée touche le registre ; la main de Rama arrache la page et la déchire.

SCÈNE
  [0:03] PM Rama, le bras encore tendu. RAMA : « My son will not marry a nobody's daughter. »
  [0:09] GP Khady. Elle se tourne vers Idrissa. KHADY (bas) : « Idrissa. Say something. »
  [0:12] GP Idrissa. Il baisse les yeux et recule d'un pas, derrière sa mère.
  [0:16] PM Rama. RAMA : « He has nothing to say. Here, I do the talking. »
  [0:21] GP. Rama arrache le voile de Khady ; il tombe sur la valise.
  [0:24] GP Rama. RAMA : « No father, no name, no family. Get out. »
  [0:29] PM. Yacine prend le bras d'Idrissa.
  [0:32] GP Yacine. YACINE (souriante) : « Auntie Rama has already chosen her daughter-in-law. »
  [0:36] GP au sol. Khady ramasse la valise, qui s'ouvre : un bracelet d'argent gravé glisse à terre.
  [0:40] GP. Le pied de Yacine se pose sur le bracelet.
  [0:42] GP Khady, vue d'en bas, calme. KHADY : « One day, you will beg me to come back into this house. »
  [0:48] PL. Sous le rire de Rama, Khady franchit le portail sans se retourner.

BASCULE (vers 0:52)
  [0:52] GP téléphone. Il vibre dans sa main, dans la rue. À ajouter au montage : NUMÉRO INCONNU.
  [0:56] GP Khady, téléphone à l'oreille. VOIX D'HOMME (téléphone) : « Miss Dieng? Your father has been looking for you for twenty years. »

CLIFFHANGER (1:01 à 1:04) · type : la phrase qui change tout
  Dernière image : GP sur le visage de Khady, immobile. Derrière elle, floue, une voiture noire ralentit.
  Question qui fait enchaîner : qui est ce père, et qui est dans cette voiture ?

Phrase qui gifle : « One day, you will beg me to come back into this house. »
Graines plantées : le bracelet gravé (sous le pied de Yacine), la voiture noire.
Dettes : ouvertes Rama (humiliation publique), Idrissa (son silence), Yacine (le bracelet) · payées aucune

## Clips

| Clip | Dernière image | Première image du suivant | À vérifier après génération |
| --- | --- | --- | --- |
| 01 | Rama, bras tendu, bouche fermée | GP Khady qui tourne la tête | La valise reste aux pieds de Khady ; l'alliance au sol |
| 07 | Le téléphone qui vibre dans la main de Khady, dans la rue | GP Khady, téléphone à l'oreille | Même robe blanche, voile absent, même lumière de midi |

### Clip 01 · 0:00–0:08 · 8 s
Ingrédients : @char_khady, @char_rama, @loc_cour_rama
Répliques : RAMA « My son will not marry a nobody's daughter. »
```

Le prompt du clip 01, tel qu'il s'écrit dans le fichier (avec ses verrous) :

```text
8-second vertical 9:16 clip, the opening of a micro-drama episode: a bride reaches for her ring when a suitcase crashes at her feet; her mother-in-law, arm still outstretched, throws her out in front of the guests. Two shots, one hard cut.

REFERENCES
@char_khady: Khady, 25, the bride. Take her FACE from the left panel of the character sheet only; her build and braided high bun from the other panels. In this clip she wears {tenue_khady_mariage}, not the blue dress of the sheet. IGNORE the blurred face and the grey background.
@char_rama: Rama, 55, the groom's mother. Face from the left panel; outfit from the other panels. IGNORE the blurred face and the grey background.
@loc_cour_rama: the courtyard. Take the geometry, colours and light. The white tent and the guests are added.

LOOK
{look} Bright midday sun softened by the white tent, soft shadows.
Lenses: 50mm for close-ups, 35mm for medium shots.

CHARACTERS
Khady: quiet, dignified, never begs. She does not speak in this clip.
Rama: hard, sure of herself, plays to the guests. Voice: strong, sharp.

WHERE EVERYONE IS (fixed for the whole clip)
Seen from the guests' side: Khady at centre beside a small table with a ring cushion, Rama at screen-right. Behind Khady: the white tent. Behind Rama: the door of the house. The guests are behind the camera, never in focus.

SHOTS
0.0–3.0s: THE VERY FIRST FRAME OF THE CLIP IS THIS: close-up, 50mm, locked: Khady's hand with henna reaches toward a gold ring on a small cushion. At 1.0s a brown suitcase crashes into the dust at her feet. At 1.6s the ring rolls off the cushion onto the ground. Her hand freezes. BACKGROUND: white fabric, out of focus. Hard cut.
3.0–8.0s: medium shot of Rama, 35mm, locked, her arm still stretched out from the throw. 3.6–6.6s, loud, for all the guests: "My son will not marry a nobody's daughter." From 6.6s she holds still, mouth closed, staring down at Khady. BACKGROUND: the door of the house.

SOUND
No music and no score. Ambience: a wedding courtyard, murmuring guests who fall silent at 1.0s when the suitcase lands. {voix} Lines, each spoken exactly once and nothing else: 3.6s Rama "My son will not marry a nobody's daughter." No added words, interjections or laughter.

KEEP CONSISTENT
The clip opens on the hand and the ring, never on a face.
Faces exactly as the left panel of each character sheet; the blurred face is never reproduced.
The suitcase stays on the ground at Khady's feet.
One speaker only: Rama. Khady does not speak.
Every cut is a hard cut; no dissolve, no morph.
{sans_texte}
```

Le dernier clip finit sur l'image du cliffhanger. Extrait de ses plans :

```text
SHOTS
0.0–5.0s: close-up of Khady, 50mm, locked, phone at her ear, in a sunny street. 0.4–4.6s, a man's voice from the phone, calm, unhurried: "Miss Dieng? Your father has been looking for you for twenty years." Khady does not move. BACKGROUND: a dusty street, out of focus. Hard cut.
5.0–8.0s: THE VERY LAST FRAME OF THE CLIP IS THIS: close-up of Khady's face, motionless, eyes wide; behind her, out of focus, a black car slows down. Hold for one full second. No reply, no word, no smile after.
```

Ce que montre l'exemple : la valise est l'ouverture, les invités sont les témoins, l'alliance et le bracelet sont à l'image avant de servir, la tenue passe par un verrou, chaque réplique tient dans son plan avec une seconde de marge, et l'épisode coupe sur une question avant la réponse.
