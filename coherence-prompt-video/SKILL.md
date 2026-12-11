---
name: coherence-prompt-video
description: "Impose un niveau de détail extrême et un verrouillage strict de la cohérence spatiale, des objets uniques, des déplacements et des sous-titres sur chaque prompt vidéo IA avant et après génération."
category: video
risk: safe
source: self
source_type: self
date_added: "2026-12-09"
---

# Cohérence Prompt Vidéo (Détail Extrême & Continuité Physique)

## Présentation (Overview)

Cette compétence impose un protocole strict d'écriture, d'audit et de contrôle qualité pour tous les prompts vidéo IA (Google Flow, Omni, Veo, Seedance, etc.) et leur montage final. Elle élimine les quatre défauts majeurs qui cassent l'immersion d'une scène : le dédoublement ou la disparition d'objets (ex. deux chèques visibles en même temps), les sauts de distance par rapport au décor (personnage tantôt collé au bureau, tantôt loin contre un mur vide), les téléportations entre deux clips, et les sous-titres décalés par rapport aux voix.

---

## Quand utiliser cette compétence (When to Use)

- **Obligatoirement** avant de rédiger, réécrire ou valider tout épisode ou série de prompts vidéo multi-clips (micro-dramas, scènes dialoguées, clips courts enchaînés).
- **Obligatoirement** avant de lancer une génération payante en crédits (Google Flow ou autre) : aucun prompt ne part sans avoir passé les 6 verrous ci-dessous.
- **Obligatoirement** lors du contrôle qualité post-génération (planche contact seconde par seconde + `whisper-cli`) et lors de la génération des sous-titres `.srt`.

---

## Fonctionnement (How It Works / Workflow)

### Étape 1 : Poser la Fiche de Continuité Physique de la Scène (avant les prompts)

Avant d'écrire le premier clip d'une séquence, définir et verrouiller **une seule vérité physique** valable sur tous les clips de la scène :

1. **Plan de sol et distances exactes** :
   - Position gauche/droite fixe de chaque personnage et distance mesurée par rapport au meuble/repère central (ex. : *« Mahussi est debout exactement à 40 cm devant le bord gauche du bureau en verre, face vers la droite ; Chimène est assise dans son fauteuil en cuir derrière le bureau côté droit, face vers la gauche »*).
   - **Ancrage visuel obligatoire dans le cadre** : sur chaque plan moyen (`35mm`) ou plan rapproché taille (`50mm`), imposer la présence d'un **repère de décor fixe** (ex. le bord avant du plateau en verre visible en bas du cadre, le coin de la valise, l'arête du bureau) pour empêcher le modèle de reculer le personnage contre un mur vide.
2. **Inventaire des objets uniques (Comptabilité « Où il EST / Où il N'EST PAS »)** :
   - Lister **chaque objet clé** de la scène (ex. chèque crème vierge, smartphone noir, valise marine, bague, bracelet, dossier).
   - **Règle d'existence préalable** : tout objet utilisé plus tard dans la scène (ex. un téléphone saisi au Clip 05) doit être posé à son emplacement fixe **dès le Clip 01** afin qu'il n'apparaisse pas par magie.
   - **Règle anti-dédoublement (cruciale)** : dès qu'un personnage saisit un objet qui était posé sur une surface, écrire **explicitement dans le prompt** que l'objet est unique ET que la surface d'origine est désormais vide (ex. : `there is ONLY ONE blank cream paper in the entire room; as she lifts it into both hands, the glass tabletop below is now completely empty — NO second paper on the desk`).
   - **Règle d'état irréversible** : si un objet est déchiré, posé ou rangé au Clip N, décrire son nouvel état exact dès `0.0s` du Clip N+1 (ex. `two torn blank cream paper halves resting flat on the glass desk, zero intact paper`).
3. **Continuité stricte des déplacements (Zéro téléportation)** :
   - Un personnage qui finit le Clip N devant un bureau **doit démarrer le Clip N+1 devant ce même bureau**.
   - S'il quitte la pièce, filmer le début de son mouvement **depuis le bureau** (prise de la poignée de valise, pivotement, marche vers la porte du fond), jamais téléporté d'un coup dans l'encadrement de la porte.
4. **Identité physique et tenue 100 % constantes** :
   - Utiliser **strictement la même description complète** de silhouette, tenue et accessoires sur **tous** les clips d'une même scène (ne jamais alterner deux variantes dont une omet un marqueur clé comme une grossesse de 5 mois, un bracelet, des lunettes ou une bandoulière).
   - Répéter les accessoires visibles jusque dans les gros plans `50mm`.

### Étape 2 : Rédiger chaque prompt clip par clip avec détail extrême

Pour chaque clip (et chaque plan interne dans `SHOTS`), détailler systématiquement :

1. **Cadrage + focale + distance + repère visible** (`35mm medium shot anchored by the front edge of the glass desk at the lower frame edge`, `50mm close-up`).
2. **Posture, mains, micro-expressions et ligne de regard** (épaules, inclinaison, position précise des deux mains, micro-expression faciale concrète, regard soutenu ou baissé vers l'objet précis).
3. **État exact de chaque objet à l'entrée et à la sortie du plan** (ce qui est sur la table, ce qui est dans les mains, ce qui n'est **plus** sur la table).
4. **Attribution vocale exclusive** : écrire explicitement `X alone speaks` avant chaque réplique et `From Xs she holds still, mouth closed` à la fin, pour empêcher le modèle vidéo d'attribuer une réplique au mauvais personnage.
5. **Raccord entrée/sortie** : vérifier que la dernière image (`12.0s`) du Clip N correspond physiquement au millimètre à la première image (`0.0s`) du Clip N+1.

### Étape 3 : Contrôle Qualité Post-Génération Impitoyable (5 critères de rejet)

Après téléchargement des clips, générer **une planche contact seconde par seconde (`fps=1`)** de chaque clip + lancer `whisper-cli` sur chaque piste audio. **Rejeter et régénérer immédiatement** tout clip présentant l'un de ces 5 défauts :

1. **Objet dédoublé, absent ou apparu par magie** (ex. un chèque en main + un deuxième chèque encore sur le bureau).
2. **Saut de distance / décor incohérent** (ex. personnage soudain collé contre un mur blanc loin du bureau en plein milieu du face-à-face).
3. **Téléportation de position** entre la fin du clip précédent et le début du clip courant.
4. **Inversion de personnage ou de réplique** (mauvaise tenue, mauvais visage, ou réplique prononcée par l'autre personnage).
5. **Texte parasite, miroir, ou bruit/mot parasite** dans le silence de fin de clip (couper proprement au montage si le défaut se situe après la fin de l'action, sinon régénérer).

### Étape 4 : Sous-titres « 0 décalage » (Timestamps mot-à-mot sur le montage assemblé)

Ne **jamais** estimer ni découper manuellement des timecodes `.srt` à partir de gros blocs de 3–4 secondes.

1. Assembler d'abord la vidéo finale sans sous-titres (`EXX_FR_final.mp4`).
2. Lancer `whisper-cli` **en timestamps mot-à-mot (`-ojf` ou `-ml 1`) directement sur la piste audio assemblée** de `EXX_FR_final.mp4`.
3. Générer le fichier `.srt` automatiquement à partir des temps exacts (au millième de seconde) du premier et du dernier mot de chaque petite phrase courte (`1 seule phrase courte à la fois`, `FontSize=11`, `MarginV=40`).
4. Relire uniquement l'orthographe et la ponctuation française (noms propres, accents) sans jamais déplacer les timecodes mesurés, puis graver `_STFR.mp4`.

---

## Exemples (Examples)

### Exemple 1 : Verrouillage anti-dédoublement d'un chèque sur un bureau en verre

- ❌ **Insuffisant (provoque un double chèque et un changement de personnage)** :
  ```text
  7.8–12.0s: medium close-up of Mahussi at screen-left facing right: she lowers her eyes to the blank cream check, lifts it in both hands and asks: "C'est vraiment tout ce que tu connais dans la vie, Chimène ?"
  ```
- ✅ **Détaillé et verrouillé (zéro dédoublement, distance ancrée)** :
  ```text
  7.8–12.0s: medium shot of Mahussi standing upright at screen-left facing right, 50mm, locked, still standing 40 cm in front of the left edge of the glass desk (the front glass edge visible at the bottom right of frame so her distance never shifts), unmistakably in her ochre-yellow cotton maternity dress over her clearly rounded five-month pregnant belly, cornrow braids in a low bun: she lowers her eyes to the single blank cream paper resting near the left edge of the glass, reaches down with both hands and lifts THAT ONE single cream paper up to chest height — as she lifts it, the center and left side of the glass tabletop below are now COMPLETELY EMPTY (zero second paper on the desk; only Chimène's dark smartphone remains far to the right). At 8.6s, Mahussi alone speaks, quiet and solemn: "C'est vraiment tout ce que tu connais dans la vie, Chimène ?" From 11.6s she holds still holding the single intact cream paper, mouth closed.
  ```

### Exemple 2 : Commande de génération de sous-titres 0 décalage sur le montage assemblé

```bash
python3 scripts/generer_srt_exact.py \
  serie/rendus/E13/E13_FR_final.mp4 \
  serie/rendus/E13/E13_FR.srt
```

---

## Bonnes pratiques (Best Practices)

- ✅ **Toujours** rédiger un tableau de suivi des objets (`Clip 01` → `Clip 05` : état sur la table / en main / au sol) avant de rédiger les prompts.
- ✅ **Toujours** ancrer les plans moyens sur un élément fixe du décor (bord de bureau, table, poignée de valise) pour verrouiller la distance réelle.
- ✅ **Toujours** préciser explicitement ce qui est **vide** dès qu'un objet est déplacé (`the glass desk is now completely empty — no second check`).
- ✅ **Toujours** inspecter les clips en planche contact `1 image/seconde` avant de valider, en vérifiant d'abord les objets et les distances avant même le jeu d'acteur.
- ✅ **Toujours** caler les sous-titres par transcription mot-à-mot sur la vidéo assemblée finale.
- ❌ **Ne jamais** laisser passer un clip avec un objet dédoublé ou un saut de distance en espérant que « ça ne se verra pas ».
- ❌ **Ne jamais** téléporter un personnage du bureau à la porte entre deux clips.
- ❌ **Ne jamais** deviner les timecodes `.srt` à la main.

---

## Limites (Limitations)

- Les modèles vidéo génératifs (Omni / Veo / Flow) peuvent malgré tout occasionnellement dupliquer un petit objet manipulé lors d'une coupe interne : seule la combinaison **verrouillage explicite du vide dans le prompt + inspection seconde par seconde + régénération ciblée** garantit un résultat propre.
- Le script de sous-titres mot-à-mot nécessite `whisper-cli` et un modèle `ggml-*.bin` présents localement (`~/.local/share/whisper.cpp` et `~/.cache/whisper-cpp/`).

---

## Sécurité & Sécurité Systèmes (Security & Safety Notes)

- Ce skill n'exécute aucune action destructive et ne modifie aucun fichier appartenant à Claude (`CLAUDE.md`, `.claude/`).
- Respecter les filtres de sécurité de la plateforme vidéo (ex. sur Google Flow, ne jamais combiner `pregnant` avec des termes médicaux ou de détresse physique).
