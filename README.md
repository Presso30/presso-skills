# presso-skills

Les skills que j'utilise chaque jour avec Claude Code et Antigravity, écrits en français. Un skill est un dossier avec un fichier `SKILL.md` : l'agent le lit quand la tâche correspond et suit la méthode qu'il décrit.

Certains sont écrits de zéro, d'autres adaptés de skills publiés en anglais (voir [CREDITS.md](CREDITS.md)).

## Installer

Copier le dossier d'un skill dans `~/.claude/skills/` (Claude Code) ou dans le dossier de skills de votre agent, puis l'appeler par son nom, par exemple `/interroge`.

```bash
git clone https://github.com/Presso30/presso-skills
cp -r presso-skills/interroge ~/.claude/skills/
```

## Mener un projet

| Skill | Ce qu'il fait |
|---|---|
| `interroge` | Cadre une idée floue par des questions posées une à une, avec une recommandation à chaque fois. |
| `cadre` | Produit `docs/PRD.md` : problème, cible, scénarios, critères de réussite, hors périmètre. |
| `planifie` | Découpe le PRD en phases livrables l'une après l'autre, dans `docs/PLAN.md`. |
| `design` | Propose un système de design (typographie, couleurs, composants) dans `docs/DESIGN.md`, avec un aperçu HTML. |
| `investigue` | Cherche la cause d'un bug en quatre étapes : reproduire, trois hypothèses classées, logs ciblés, correction minimale. |
| `branche` | Crée une branche `feat/` ou `fix/` à partir du dernier `main`. |
| `livre` | Commit, synchronise avec `main`, pousse la branche et ouvre la pull request. |
| `tour-de-controle` | Le modèle le plus fort planifie, des sous-agents moins chers exécutent lot par lot, puis le modèle fort vérifie chaque livrable. |
| `project-advisor` | Pose les questions de démarrage d'un projet et propose les skills utiles. |

## Écrire

| Skill | Ce qu'il fait |
|---|---|
| `sans-tics-ia` | Écrit ou relit un texte sans les tournures qui trahissent une IA. Un script repère ce qui se détecte mécaniquement (tirets, emojis, mots, marqueurs visuels d'une page web). |

## Gérer ses skills

| Skill | Ce qu'il fait |
|---|---|
| `skill-scanner` | Avant de coder, cherche si un skill installé ou archivé fait déjà le travail. |
| `createur-de-competences` | Méthode pour écrire un nouveau skill en français. |

Pour suivre les technologies employées projet après projet, voir aussi [skilltree](https://github.com/Presso30/skilltree), dans son propre dépôt.

## Navigateur et son

| Skill | Ce qu'il fait |
|---|---|
| `chrome-cdp` | Pilote un Chrome dédié par des scripts Playwright branchés en CDP. L'agent explore la page et écrit le script une fois, ensuite le script tourne seul, sans dépenser de jetons. |
| `sons-boutons` | Ajoute des sons de clic enregistrés (button-sounds de Josh W. Comeau) à un site, une application ou une vidéo. |

## Vidéo IA

| Skill | Ce qu'il fait |
|---|---|
| `dramas-ia` | Écrit et produit une série verticale courte (9:16, à rebondissements) jusqu'aux clips Google Flow prêts à générer : bible de série, personnages, épisodes, clips de 8 s, montage. |
| `coherence-prompt-video` | Verrouille chaque prompt vidéo (position des personnages, objets uniques, déplacements, sous-titres) pour éviter les incohérences entre deux plans. |

## Licence

MIT, voir [LICENSE](LICENSE). Les parties adaptées gardent la licence et le nom de leur auteur, listés dans [CREDITS.md](CREDITS.md).
