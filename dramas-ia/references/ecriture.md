# L'écriture : le moteur, la carte, les scripts

Ce fichier reprend mot pour mot la méthode d'écriture du skill d'Amadou Fall (`dramas-ia`), qui a fait ses preuves. Seuls changent : l'ancrage du décor (il suit l'histoire), la note sur les clips de Flow, et une section de garde-fous ajoutés à la fin. Ne modifie pas ces règles ; adapte seulement la fabrication (voir `references/flow.md`).

## 1. Le moteur de l'histoire

Avant d'écrire une scène, fixe cinq choses. Elles tiennent en une demi-page et tout le reste en découle.

1. **La logline** : [un personnage rabaissé] + [l'injustice ou le secret] + [le retournement promis].
2. **L'échelle de statut** : qui est en haut et qui est en bas à l'épisode 1, et dans quel ordre l'échelle se retourne.
3. **Le secret central et son calendrier** : à quel épisode l'apprennent le spectateur, puis le protagoniste, puis l'antagoniste, puis tout le monde. Le spectateur doit savoir avant le méchant : c'est l'attente de sa chute qui fait enchaîner les épisodes.
4. **Le carnet de dettes** : chaque humiliation montrée est une dette, et chaque dette se paie plus tard, à l'écran et devant témoins. Tiens la liste à jour.
5. **La question de série** : celle à laquelle seul le dernier épisode répond.

Le type choisi décide du hook et du secret :

| Type | Ce que le spectateur vient chercher | Hook qui marche | Exemple de rupture visible | Secret central |
| --- | --- | --- | --- | --- |
| Romance | Être choisi contre toutes les règles | Bascule de statut | Il présente sa fiancée à sa famille ; son frère aîné pâlit : c'est la femme qui l'a quitté le jour de leur mariage | Qui aime vraiment qui, et pourquoi il s'est tu |
| Vengeance | Voir payer ceux qui ont humilié | Injustice | On glisse le collier volé dans son sac ; elle est fouillée et renvoyée devant tout le personnel | La preuve, et qui la détient |
| PDG ou héritier caché | Celui qu'on méprise est en réalité le plus grand | Révélation de pouvoir | Le vigile lui barre l'entrée ; le conseil d'administration se lève quand il passe la porte | La véritable identité |
| Fantastique, renaissance | Une seconde chance, une règle du monde qui casse | Règle brisée | Elle meurt trahie, puis rouvre les yeux le matin de ses fiançailles, cinq ans plus tôt | Le prix du pouvoir, ou ce qu'elle sait de l'avenir |
| Famille, héritage | La justice dans la maison | Injustice et filiation | Le notaire ouvre le testament : un seul nom, celui de la domestique | Un lien de sang caché |
| Mariage arrangé ou de contrat | Deux ennemis forcés de vivre ensemble | Bascule de statut | Elle soulève son voile : l'époux qu'on lui impose est l'homme qu'elle a giflé la veille | La vraie raison du contrat |

Ancre l'histoire dans ce que le public visé vit vraiment, dans le décor choisi (pays, ville, époque). Exemple pour l'Afrique de l'Ouest francophone d'aujourd'hui : la belle-famille, la dot, l'héritage et le terrain familial, la coépouse, le cousin revenu d'Europe, la tontine, la réussite qu'on cache. Un métier, un quartier, un objet et une somme précis valent mieux que « une jeune femme pauvre ». Ce sont des gens, pas des clichés.

### Si c'est un roman

1. Lis tout ce qui est fourni avant de proposer quoi que ce soit. S'il manque la fin ou des chapitres, dis-le et annonce ce que tu inventes.
2. Tire une fiche de lecture : protagoniste, ce qu'il veut, antagoniste, secret, les 10 à 20 événements qui changent le rapport de force, les 3 scènes les plus fortes.
3. Garde ce qui se voit. Les pensées et les descriptions deviennent des gestes, des objets, des messages, des conversations surprises. Ce qui ne peut pas devenir visible est coupé.
4. Resserre la distribution : fusionne les personnages qui ont la même fonction jusqu'à tenir dans le tableau de la section 2.
5. Réordonne : l'épisode 1 s'ouvre sur l'événement visible le plus fort du premier tiers du roman, même s'il n'est pas au chapitre 1. Le passé revient en éclairs de 5 secondes au plus, ou dans une réplique d'attaque.
6. Découpe : un événement qui change le rapport de force = une fin d'épisode. Roman trop long pour le nombre d'épisodes : adapte sa première grande partie, arrête-toi sur son plus gros retournement et dis où tu t'arrêtes. Roman trop court : développe les humiliations et leurs paiements, pas les intrigues secondaires.
7. Réécris les dialogues pour l'écran. On ne recopie pas la prose du roman.
8. Joins un tableau de fidélité : chaque personnage et chaque événement important du roman, avec son sort (gardé, fusionné, déplacé, coupé, inventé) et la raison en quelques mots.

### Si c'est une histoire originale

- L'utilisateur a une idée : reformule-la en logline, repère ce qui manque (le secret ? l'antagoniste ? l'image d'ouverture ?) et complète toi-même.
- Il veut qu'on propose tout : choisis ta meilleure piste et développe-la. Donne en fin de fiche deux autres pistes en une ligne chacune, au cas où.
- Écarte la première idée si c'est celle que tout le monde aurait. Garde le trope, change l'angle : le métier, le lieu, l'objet du secret.

## 2. La distribution et les lieux

**Règle d'or : 3 personnages par épisode en moyenne, 4 au grand maximum.** Sur un écran de téléphone, en 60 secondes, le spectateur doit savoir tout de suite qui est qui. Et en vidéo IA, chaque visage en plus est un risque d'incohérence et un coût.

- Compte : toute personne qui a un visage net à l'écran ou une réplique.
- Ne compte pas : une voix au téléphone, un message, une photo, une silhouette de dos, des invités flous. Ce sont les outils pour faire exister un absent sans ajouter de visage à générer.

La distribution totale reste serrée. Pars d'un noyau de 4 et ajoute au compte-gouttes : un nouveau personnage au plus par bloc de 10 épisodes, et il entre toujours par un événement visible.

| Nombre d'épisodes | Personnages au total |
| --- | --- |
| Jusqu'à 10 | 4 à 5 |
| 11 à 30 | 5 à 7 |
| 31 à 60 | 7 à 9 |
| Plus de 60 | 9 à 12 |

Chaque personnage tient une fonction dans le moteur. Un personnage sans fonction est coupé ou fusionné.

| Fonction | Son rôle dans le moteur |
| --- | --- |
| Protagoniste | En bas de l'échelle au départ. Porte un secret ou une force que les autres ignorent. Digne dans l'humiliation : on l'aime pour ce qu'il fait, pas parce qu'on le plaint. Présent dans presque tous les épisodes. |
| Antagoniste | En haut au départ. À chaque apparition, commet une injustice visible. Ses attaques réussissent d'abord : un méchant maladroit ne fait peur à personne. |
| Enjeu | La personne qu'on se dispute : l'être aimé, l'enfant, le parent, le patron. |
| Allié | Le confident. Il permet au protagoniste de dire à voix haute ce qu'il pense, sans voix off. |
| Révélateur | Arrive plus tard. Détient la preuve ou la vérité. Son entrée est toujours un cliffhanger. |
| Arbitre | Parent, doyen, président : celui dont le regard décide qui a gagné. |

Un personnage peut tenir deux fonctions. L'allié qui se révèle traître est le meilleur twist disponible, à condition de le semer tôt.

Les fiches personnages (avec leurs prompts visage et planche) et les lieux s'écrivent dans `SERIE.md` : voir `references/personnages-lieux.md`.

## 3. La carte des épisodes

Une ligne par épisode, avant d'écrire le moindre script :

| # | Titre (2 à 4 mots) | Balise | Hook : la rupture visible | Ce qui change (dette ouverte ou payée) | Personnages (4 max) | Lieu | Cliffhanger : la dernière image |
| --- | --- | --- | --- | --- | --- | --- | --- |

Jusqu'à 30 épisodes, écris la carte complète d'emblée. Au-delà : la carte complète du bloc 1, puis une ligne par bloc pour la suite (sa question, son renversement, son twist). La carte détaillée de chaque bloc s'écrit juste avant ses scripts, avec la note de continuité sous les yeux.

**10 épisodes : le modèle de base**

| Épisode | Balise | Mission |
| --- | --- | --- |
| 1 | Hook et mise en place | L'injustice de départ, en public. Le secret est semé (un objet, une phrase). Dernière image : le premier signe que rien n'est ce qu'il paraît. |
| 2 à 4 | Escalade | Chaque épisode enfonce le protagoniste d'un cran et donne au spectateur un indice de plus. La dette grossit. |
| 5 | Premier renversement | Une révélation change le rapport de force : identité, lien de sang, propriété, preuve. Le protagoniste cesse de subir. |
| 6 à 9 | Contre-attaque | Le protagoniste gagne du terrain, l'antagoniste riposte plus fort, une première dette est payée en public, un allié vacille. |
| 10 | Le plus gros twist | La révélation qui rebat toutes les cartes, coupée avant la réaction. Elle doit donner envie de payer pour la seconde suivante. |

**Plus de 10 épisodes.** Le rythme se répète par blocs de 10 : chaque épisode en 5 (15, 25, 35…) est un renversement, chaque épisode en 0 (20, 30, 40…) est un twist plus gros que le précédent. Chaque bloc a sa propre question et monte les enjeux d'un cran. Place les grands temps forts de la série sur l'épisode en 5 ou en 0 le plus proche :

| Moment de la série | Ce qui s'y passe |
| --- | --- |
| Épisodes 1 à 10 | L'injustice et le secret (modèle de base) |
| Vers le quart | La contre-attaque : première victoire publique, l'antagoniste comprend à qui il a affaire |
| À la moitié | Le grand basculement : la vérité éclate au grand jour, ou une fausse victoire se retourne |
| Aux trois quarts | Tout est perdu : la riposte la plus dure, la trahison d'un proche, le protagoniste retombe plus bas qu'au départ |
| Dernier bloc | Le règlement de comptes : chaque dette est payée, du plus petit coupable au plus grand |
| Trois derniers épisodes | Confrontation finale, chute de l'antagoniste, dernière image (et une porte entrouverte si une suite est prévue) |

**Moins de 10 épisodes.** Comprime sans rien enlever : hook à l'épisode 1, renversement à l'épisode du milieu, plus gros twist au dernier.

**Histoire bouclée en 10 épisodes ou moins**, si l'utilisateur le demande : l'avant-dernier épisode porte le twist, le dernier paie la grande dette et garde 3 secondes finales qui rouvrent une porte.

Règles de la carte :

- **La chaîne** : le cliffhanger d'un épisode est la première image du suivant. La réponse arrive dès le hook, dans les 10 premières secondes au plus tard (celui qui vient de payer ne doit pas attendre), et elle ouvre un problème plus grave que celui qu'elle ferme.
- **Pas plus de 3 épisodes de suite sans paiement** : une petite victoire, une preuve trouvée, un coupable démasqué. Trop d'humiliation sans récompense fait partir autant qu'un mauvais hook.
- **Tout twist est semé au moins deux épisodes avant** : un objet, une phrase, un regard. Un twist sans graine ressemble à une triche.
- Les coïncidences peuvent mettre le protagoniste dans le pétrin, jamais l'en sortir.
- À partir du premier renversement, le protagoniste agit : il tend des pièges, il ne fait plus que subir.
- Un épisode qu'on peut supprimer sans rien changer fusionne avec son voisin.

## 4. Les scripts

Écris chaque épisode à l'envers : sa dernière image d'abord, puis son hook, puis ce qui les relie.

### L'anatomie d'un épisode

| Temps (pour 60 s) | Bloc | Ce qui s'y passe |
| --- | --- | --- |
| 0 à 3 s | Hook | État ordinaire, rupture visible, question |
| 3 à 15 s | Situation | Qui, où, quel enjeu : montré dans le conflit, jamais expliqué |
| 15 à 45 s | Escalade | 2 ou 3 battements ; à chacun, celui qui domine change ou enfonce le clou |
| 45 à 55 s | Bascule | Le coup de l'épisode : une révélation, un paiement ou une humiliation plus grave |
| 55 à 60 s | Cliffhanger | Coupe sur l'image ou la réplique qui précède la réponse |

Pour une autre durée, garde les proportions. Le hook reste à 3 secondes.

### Le hook

**[État ordinaire] + [Rupture soudaine] + [Question sans réponse]**, en 3 secondes.

| Temps | Élément | Règle |
| --- | --- | --- |
| 0 à 1 s | État ordinaire | Un geste banal, lisible sans contexte |
| 1 à 3 s | Rupture | Un événement visible qui renverse le statut de quelqu'un |
| À 3 s | Question | Ce que le spectateur se demande maintenant. Elle naît de l'image ; si une réplique la formule, elle fait 8 mots au plus et suit aussitôt |

- La rupture se voit. Une vidéo peut montrer une gifle, pas « elle se sentit trahie ».
- Test du son coupé : le hook doit se comprendre sans le son.
- La réponse est retenue jusqu'à la bascule de l'épisode, ou plus loin.
- **Hook d'ouverture** (épisode 1) : il doit accrocher quelqu'un qui n'a rien vu. C'est l'image qui vend toute la série : écris-en trois, garde le plus fort, donne les deux autres en variantes.
- **Hook de reprise** (tous les autres épisodes) : l'état ordinaire est la dernière image de l'épisode précédent ; la rupture est une réponse au cliffhanger que personne n'attendait ; et cette réponse pose une question plus grave.

Banque de ruptures visibles :

| Famille | Exemples |
| --- | --- |
| L'argent | Alerte bancaire, carte refusée puis carte noire, mallette ouverte, facture déchirée |
| Les papiers | Test ADN, testament, contrat, lettre de renvoi, acte de naissance |
| Le corps | Gifle, genou à terre, évanouissement, main qui retient un poignet |
| Les objets | Bague, bracelet, clé, photo, téléphone déverrouillé |
| Les entrées | La porte s'ouvre, le convoi s'arrête, celui qu'on croyait parti revient |
| Le public | Devant la famille réunie, au mariage, en réunion, au marché |

### Montrer, pas dire

| Ce qu'on ne peut pas filmer | Ce qu'on filme |
| --- | --- |
| Elle est triste | Elle retire son alliance et la pose sur la table |
| Il est riche en secret | Le vigile qui l'a chassé se met au garde-à-vous quand le convoi arrive |
| Elle a été trahie | La photo de sa sœur est le fond d'écran du téléphone de son mari |
| Il regrette | Il ramasse un par un les morceaux de la photo qu'il a déchirée |
| Le temps a passé | Même portail, autre voiture, et « 3 ANS APRÈS » ajouté au montage |
| Elle pense que… | Elle le dit à l'allié, ou enregistre un message vocal qu'elle n'envoie pas |

### Les dialogues

- Une réplique attaque, se défend ou révèle. Elle n'explique jamais.
- 12 mots au plus par réplique, une idée par réplique. Une tirade autorisée par bloc de 10 épisodes, pour un grand paiement.
- Budget : 80 à 95 mots de dialogue pour 60 secondes (60 à 70 pour 45 s, 120 à 140 pour 90 s). On parle dans presque chaque plan : après le hook, jamais plus de 4 secondes de suite sans parole. Au-delà de 95 mots, les répliques débordent des plans.
- Le passé arrive dans une attaque : « Tu oses revenir après ce que tu as fait à ma mère ? » raconte dix ans en une ligne.
- Chaque épisode a sa **phrase qui gifle** : la réplique qu'on cite en commentaire.
- Dans les 10 premières secondes de l'épisode 1, une réplique d'attaque dit la situation en clair, pour celui qui arrive sans rien savoir : « C'est lui ? Il revient de France en sandales ? »
- Chaque personnage a sa voix (voir sa fiche). Si deux répliques peuvent s'échanger entre deux personnages sans que ça se remarque, réécris.
- Le secret n'est jamais dit en clair avant l'épisode prévu par son calendrier.
- Les prénoms sont prononcés dans les deux premiers épisodes, pour que le spectateur les retienne.
- Pas de voix off, sauf demande : l'allié est là pour que le protagoniste parle.
- Si l'utilisateur veut des répliques dans une langue locale, écris-les seulement si tu la maîtrises, et signale-les pour relecture par un locuteur.

### Le paiement

C'est le plaisir central du genre : celui qui a humilié est humilié à son tour. Un paiement réussi a trois temps : le coupable se croit vainqueur, la preuve tombe devant témoins, on reste sur son visage qui se défait. Plus la dette était publique, plus le paiement l'est. Ne paie jamais tout d'un coup : la plus grosse dette attend la fin. Et un paiement ne ferme jamais un épisode : garde les dernières secondes pour ouvrir la question suivante.

### Le cliffhanger

Tous les épisodes finissent sur un cliffhanger, sans exception. À la dernière seconde, le spectateur doit se dire : « il me faut la suite ». Seul le tout dernier épisode d'une histoire bouclée ferme les comptes, et il garde 3 secondes qui rouvrent une porte.

Le test, à passer sur chaque fin d'épisode :

1. **La question** : écris en une phrase ce que le spectateur se demande devant la dernière image. Si la phrase ne vient pas, ce n'est pas un cliffhanger.
2. **L'urgence** : la réponse est à quelques secondes (un geste commencé, une porte qui s'ouvre, une question posée), pas « un jour ».
3. **L'enjeu** : la réponse change le sort de quelqu'un qu'on suit.
4. **La coupe** : rien après. Ni réponse, ni réplique qui conclut, ni sourire satisfait, ni sortie tranquille.

Les fausses fins, à réécrire : l'épisode finit sur une réponse (« Votre voiture est prête, patron. » « Pas ce soir. » : il fallait couper sur « patron », avant la réponse), sur un paiement terminé (le méchant est humilié, et rien ne s'ouvre), ou sur une ambiance. Le remède est presque toujours le même : ramène dans les 5 dernières secondes la première image de l'épisode suivant (l'enveloppe, la porte, la main) et coupe dessus.

Coupe avant la fin de la réaction. La dernière image doit se lire à l'arrêt : c'est la vignette de l'épisode suivant. Varie les types, jamais deux fois le même de suite :

1. **La révélation coupée** : l'enveloppe s'ouvre, on voit son visage, pas le papier.
2. **L'entrée** : la porte s'ouvre sur la dernière personne attendue.
3. **La menace suspendue** : la main se lève, le doigt est sur « envoyer ».
4. **Le choix impossible** : le stylo au-dessus du contrat, deux mains tendues.
5. **Le pouvoir qui bascule** : les gardes s'inclinent devant la mauvaise personne.
6. **Le témoin caché** : quelqu'un a tout filmé.
7. **La phrase qui change tout** : « Je suis ta mère. » Coupe.
8. **Le compte à rebours** : la cérémonie commence dans une heure.

### Écrire pour la vidéo IA

- En vertical, les visages portent tout : surtout des gros plans (GP) et des plans moyens (PM), un plan large (PL) par épisode au plus, pour situer.
- Une action par plan, des plans de 2 à 5 secondes. Chaque ligne d'action du script est un plan : elle commence par le temps et le cadre. Sur Flow, les plans se regroupent ensuite en clips de 8 s au plus (voir `references/flow.md`) : place les coupes du script là où un clip peut s'arrêter.
- Un seul personnage qui parle par plan, deux visages nets par plan au plus : les autres sont hors champ, de dos ou flous. Une dispute à trois se filme en champ-contrechamp, pas dans un cadre unique.
- Le plan le plus important de chaque scène est le visage de celui qui encaisse. Prévois-le.
- Ce qui s'affiche sur un écran ou un papier (message, test, vidéo-preuve) s'ajoute au montage : note-le « à ajouter au montage », trois mots au plus en capitales pour un texte. Filme surtout le visage de celui qui lit ou regarde. Sans image de référence, les modèles vidéo écrivent souvent faux.
- À éviter, parce que ça rate souvent : foules nettes, bagarres chorégraphiées, miroirs, gestes de mains complexes en gros plan.
- Une tenue par personnage et par journée de l'histoire, notée dans le script quand elle change.

Le format exact d'un script est dans `references/formats.md`.

## Garde-fous ajoutés (issus du skill Short Drama Studio)

Ils complètent les règles d'Amadou sans en changer aucune. Vérifie-les en silence avant de montrer une histoire ou un script.

- **Ça aurait pu arriver.** Qui est où, d'où vient l'objet, la personne a-t-elle eu le temps ? Rattraper un plateau et un enfant d'une seule main : non. Retravaille tout ce qui est physiquement ou humainement impossible.
- **Chaque décision a une raison visible.** Si un client choisit l'héroïne, on voit dans le même épisode ce qu'elle a dit ou fait que les autres n'ont pas fait. Si un allié trahit, on voit ce qui l'a blessé. Le spectateur ne doit jamais se demander « pourquoi il a fait ça ? ».
- **Pas de sauveur sorti de nulle part.** Celui qui change le sort du héros à la fin était déjà à l'écran. Un nouveau personnage n'entre que pour aggraver les choses.
- **La chaîne « et donc ».** Raconte l'épisode en une phrase avec des « → ». S'il faut écrire « pendant ce temps », « par hasard » ou « il était une fois », la chaîne est cassée.
- **Le temps de l'épisode est le présent, sans saut.** Tout doit pouvoir se passer dans sa minute. Ne montre pas une longue tâche en entier (cuisiner, coudre une robe, traverser la ville) : prends le moment d'avant, ou celui où le résultat est déjà là.
- **Les larmes : seulement dans les cas extrêmes.** Le drama se joue sur la colère, le choc, la honte, la détermination. Une larme n'est permise qu'à un sommet de l'histoire (une mort, une trahison absolue, des retrouvailles après vingt ans), un seul plan, et le personnage agit juste après. Jamais un héros qui pleure en subissant : il est passif, et les visages mouillés sont ce que la vidéo IA rend le plus mal.
- **Tout ce qui n'est pas écrit n'est pas à l'image.** Chaque entrée, sortie, objet tendu, personnage qui s'assoit ou se lève est écrit, sinon il apparaît de nulle part.
- **La physique précise** : quelle main, ce qu'elle touche, où l'objet tombe.
- **L'objet du final est à l'image avant qu'on en ait besoin**, dans une main ou sur une surface nommée.
- **Rien n'est à lire.** Les sommes, les noms et le contenu des papiers se disent à voix haute. Le texte indispensable s'ajoute au montage (« À ajouter au montage : … »).
- **Une personne secrète**, avant la révélation, est montrée franchement ou pas du tout. Une main ou une silhouette : non.
- **Pensé pour le doublage** : une seule voix à la fois, jamais deux répliques qui se chevauchent, et le visage de celui qui parle bien visible sur les répliques importantes (le lip-sync rate sur les petites bouches des plans larges).

## Les types d'histoire, pour proposer des idées variées

Quand l'utilisateur demande des idées, propose 5 histoires de types, de lieux et d'objets différents, chacune avec un titre et une phrase en « → » de 4 ou 5 maillons qui finit sur une réplique directe. Puis une ligne : laquelle tu recommandes et pourquoi.

| Type | Ce que le spectateur attend |
| --- | --- |
| Statut caché | Le moment où ceux qui l'écrasent apprennent qui il est |
| Accord forcé | Le moment où l'accord devient un vrai sentiment |
| Revanche | Les ennemis qui tombent, un par un |
| Seconde chance | Ce que le héros fait de ce qu'il sait déjà |
| Mauvaise personne | Le moment où le masque tombe |
| Amour avec l'ennemi | Qui trahit son camp le premier |
| Secret à retardement | Le moment où celui qui ne doit pas savoir l'apprend |
| L'outsider sur scène | La tête de ceux qui n'y croyaient pas |
| Guerre de famille | Le jour où l'exclu prend la place du chef |
| Le piège | La sortie |
| Le pacte sombre | Le moment où le prix du pacte tombe |
| Le mensonge boule de neige | Le moment où il explose au pire moment |

Pour éviter que tout se ressemble :
- La première idée du modèle est un homme riche, une dette et un mariage. Si une histoire en a deux sur trois et que l'utilisateur ne les a pas demandés, change le lieu et l'enjeu.
- Dans une même conversation, ne propose pas deux fois le même type ou le même lieu.
- Ne reprends jamais l'intrigue d'un film, d'une série ou d'une vidéo connue. Le type est permis, la situation reconnaissable ne l'est pas.

## Le contrôle avant livraison

Corrige avant de livrer ; ne livre pas une liste de défauts.

Pour chaque épisode :

1. Hook en trois temps, visible, compréhensible son coupé ; si une réplique le suit, 8 mots au plus.
2. 4 personnages au plus (compte-les).
3. 2 lieux au plus.
4. Le rapport de force ou le secret a bougé.
5. Budget de mots tenu, aucune réplique de plus de 12 mots hors tirade.
6. Cliffhanger : la question du spectateur tient en une phrase, la coupe tombe avant la réponse (ni réplique qui conclut, ni paiement terminé), le type diffère du précédent, la dernière image se lit à l'arrêt.
7. Rien qui rate souvent en vidéo IA. Dans les prompts vidéo : des temps qui se suivent sans trou, un dernier temps égal à la durée du clip, des répliques identiques au script, chaque `@nom` présent dans la bible, la même lumière et les mêmes voix d'un clip à l'autre, un dernier clip qui finit sur l'image du cliffhanger.
8. Les garde-fous ajoutés plus haut sont tous respectés.

Pour la série :

9. Moyenne proche de 3 personnages par épisode, distribution totale dans le tableau de la section 2.
10. Renversement à l'épisode 5, plus gros twist à l'épisode 10, puis le même rythme par blocs.
11. Jamais plus de 3 épisodes sans paiement. À la fin, toutes les dettes sont payées, ou reportées exprès et notées.
12. Chaque twist a sa graine au moins deux épisodes avant.
13. Continuité : qui sait quoi, où sont les objets, tenues, blessures.
14. Test de la bande-annonce : mis bout à bout, les hooks des épisodes 1, 5 et 10 racontent la promesse de la série en 10 secondes. Sinon, les temps forts ne sont pas assez visuels.

