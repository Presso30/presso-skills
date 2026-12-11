---
name: createur-de-competences
description: "Guide méthodologique pour concevoir et structurer de nouvelles compétences (skills) d'agent en français."
category: development
risk: safe
source: self
source_type: self
date_added: "2026-06-15"
---

# Créateur de Compétences

## Présentation (Overview)

Cette compétence sert de guide de référence pour concevoir et écrire de nouvelles compétences d'agent (fichiers `SKILL.md`) en français. Elle assure que chaque nouvelle compétence créée respecte les standards de qualité, de structure et de sécurité requis pour être comprise et exécutée par l'agent.

---

## Quand utiliser cette compétence (When to Use)

- Utilisez ce guide à chaque fois que l'utilisateur vous demande de créer ou de mettre à jour un fichier de compétence (`SKILL.md`).
- Utilisez-le pour vérifier la conformité d'une compétence existante avant de la soumettre ou de l'installer.

---

## Anatomie d'une Compétence (How It Works)

Chaque fichier de compétence doit être nommé **`SKILL.md`** et placé dans son propre sous-dossier (le nom du dossier doit être identique au champ `name` du fichier). Il est structuré en deux parties principales : le Frontmatter (métadonnées) et le Contenu (instructions).

### 1. Le Frontmatter (Métadonnées YAML)
Placé tout en haut du fichier, délimité par des tirets `---`, il doit contenir les informations suivantes :

```yaml
---
name: nom-de-la-competence (en minuscules avec des traits d'union)
description: "Description courte d'une phrase (moins de 200 caractères) résumant le rôle du skill."
category: categorie-de-la-competence (ex: development, devops, seo, design)
risk: safe (choix : none | safe | critical | offensive)
source: self
source_type: self
date_added: "AAAA-MM-JJ"
---
```

*Niveaux de risque (`risk`) :*
- `none` : Contenu textuel uniquement, aucune commande ou modification de fichier.
- `safe` : Lecture de fichiers, exécution de commandes de test non destructives.
- `critical` : Modification de l'état du système, suppression de fichiers, déploiement.
- `offensive` : Outils de sécurité et tests d'intrusion (nécessite un avertissement d'usage autorisé).

### 2. Le Contenu de la Compétence (Markdown)
Le document doit utiliser des titres structurés (H1, H2, H3) et être rédigé de manière claire et directe :

- **Titre principal (H1) :** Nom complet de la compétence.
- **Présentation (Overview) (H2) :** Résumé de 2 à 4 phrases expliquant ce que fait le skill et pourquoi il existe.
- **Quand l'utiliser (When to Use) (H2) :** Liste des cas d'usage et scénarios où cette compétence doit s'activer.
- **Fonctionnement (How It Works / Workflow) (H2) :** Les étapes pas-à-pas (H3) claires, détaillées et exploitables par l'IA.
- **Exemples (Examples) (H2) :** Au moins 2 exemples concrets avec du code ou des lignes de commande montrant des cas d'utilisation réels.
- **Bonnes pratiques (Best Practices) (H2) :** Liste de comportements recommandés (✅ à faire) et déconseillés (❌ à éviter).
- **Limites (Limitations) (H2) :** Ce que la compétence ne fait pas ou les prérequis nécessaires.
- **Sécurité & Sécurité Systèmes (Security & Safety Notes) (H2) :** S'applique aux compétences manipulant le terminal ou le réseau.

---

## Instructions de Rédaction pas-à-pas

### Étape 1 : Définir le besoin
Identifiez le domaine technique précis (ex : intégration Stripe, audit SEO, création d'une API). Assurez-vous que le nom du skill est concis et au format `kebab-case`.

### Étape 2 : Rédiger en français clair et impératif
Utilisez des verbes d'action directs et évitez le langage hésitant.
- *❌ Mauvais :* "Vous devriez peut-être essayer de lancer une vérification."
- *✅ Bon :* "Exécutez la commande de vérification : `npm test`."

### Étape 3 : Structurer les étapes techniques
Si le workflow implique des outils externes (MCP, API, CLI), décrivez précisément les commandes à exécuter et les formats de sortie attendus.

### Étape 4 : Valider la conformité
Utilisez la checklist ci-dessous avant d'enregistrer le fichier.

---

## Grille de Qualité (Checklist)

- [ ] Le fichier est bien nommé `SKILL.md` et placé dans un sous-dossier correspondant à son nom.
- [ ] Le frontmatter YAML est syntaxiquement correct et contient les champs obligatoires (`name`, `description`, `risk`, `source`, `source_type`).
- [ ] Tout le contenu est intégralement rédigé en **français**.
- [ ] Les instructions utilisent des verbes d'action clairs et directs.
- [ ] Des exemples concrets de code ou de commandes sont présents dans le fichier.
- [ ] Les bonnes pratiques (✅ et ❌) sont clairement identifiées.
- [ ] Les limites et risques du skill sont documentés.
