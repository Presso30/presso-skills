---
name: project-advisor
description: "Interview de démarrage de projet : pose des questions adaptées au type de projet (nombre et profondeur variables selon le domaine), scanne les skills disponibles, juge leur pertinence et retourne un plan ordonné par phase. Déclencher quand l'utilisateur démarre un nouveau projet ou ne sait pas par quel skill commencer. Trigger : /project-advisor, 'je démarre un projet', 'par quel skill commencer', 'aide-moi à démarrer', 'quel outil utiliser pour'."
risk: safe
source: custom
---

# project-advisor — Guide de démarrage personnalisé

## Principe

Ce skill interroge l'utilisateur avec un questionnaire adaptatif (nombre de questions variable selon le projet), scanne la bibliothèque de skills installés, juge la pertinence de chaque skill trouvé, et retourne un plan d'action ordonné par phase.

Le questionnaire n'est PAS fixe. Il s'adapte au type de projet et à sa complexité.

---

## PHASE 1 — Questions universelles (toujours poser)

Ces 3 questions s'appliquent à tout projet. Les poser ensemble en une seule fois.

```
1. Quel est le type de projet ?
   (site web / e-commerce / app mobile / data & analyse / CRM/ERP / LLM & IA /
    automatisation / jeu / autre — décris en 1-2 phrases si c'est mixte)

2. Quel est l'objectif principal ?
   (vendre des produits / générer des leads / analyser des données /
    automatiser un process / créer un SaaS / usage interne / autre)

3. Où en es-tu ?
   (idée vague / concept défini mais pas commencé / prototype existant /
    produit en prod à faire évoluer)
```

Sur base des réponses, identifier le **track** dominant et passer aux questions de niveau 2.

---

## PHASE 2 — Questions par track (adaptatives)

### 🌐 Track WEB / E-COMMERCE / CMS

```
4. Tu as déjà un site ou tu pars de zéro ?
5. Quel CMS envisages-tu ? (WordPress, autre, pas encore décidé)
6. Tu vends des produits/services en ligne ? Si oui, quel volume estimé ?
7. Tu as besoin de quoi rapidement : design, contenu, SEO, ou mise en ligne ?
8. Tu as un nom de domaine / hébergement ? Chez qui ?
9. Tu travailles seul ou avec une équipe (designer, client, etc.) ?
```

### 📊 Track DATA / ANALYSE / BUSINESS INTELLIGENCE

```
4. D'où viennent tes données ? (CSV/Excel, base de données, API, scraping, autre)
5. Volume approximatif : quelques fichiers / des milliers de lignes / millions de lignes ?
6. Tu veux analyser, visualiser, ou automatiser un rapport ?
7. Tu utilises Python, R, ou aucun des deux ?
8. Résultat attendu : un dashboard, un rapport PDF, une alerte automatique, autre ?
9. Les données sont-elles sensibles ou confidentielles ?
```

### 🤖 Track LLM / IA / AGENTS

```
4. Tu veux construire quoi exactement : chatbot, agent autonome, RAG, fine-tuning, API IA ?
5. Tu as des données spécifiques à intégrer ou tu utilises le LLM en l'état ?
6. Quel modèle envisages-tu ? (Claude, GPT, Mistral, local, pas encore décidé)
7. Déploiement : usage local, API privée, ou product public ?
8. Tu as des contraintes budget sur les tokens / appels API ?
9. Tu veux que l'agent fasse quoi exactement en termes d'actions (web, fichiers, mails, etc.) ?
```

### 🏢 Track CRM / ERP / ODOO

```
4. Tu pars d'Odoo, autre ERP, ou CRM from scratch ?
5. Quels modules tu as besoin : ventes, stocks, comptabilité, RH, projet, autre ?
6. Tu as des données à migrer depuis un autre système ?
7. Combien d'utilisateurs utiliseront la solution ?
8. Tu veux héberger toi-même (self-hosted) ou cloud Odoo.com ?
9. Tu as besoin d'intégrations externes ? (e-commerce, logistique, comptabilité tierce, etc.)
```

### 📱 Track APP MOBILE

```
4. iOS uniquement, Android uniquement, ou les deux ?
5. Tu préfères natif (Swift/Kotlin) ou cross-platform (Flutter, React Native) ?
6. L'app a besoin de : connexion backend/API, offline mode, notifications push ?
7. Tu as déjà le backend ou c'est à construire aussi ?
8. Tu vises un MVP ou une app production complète ?
9. App gratuite, payante, ou freemium ?
```

### 💰 Track FREELANCE / BUSINESS / STRATÉGIE

```
4. C'est pour ton propre business ou pour un client ?
5. Tu as déjà validé le besoin marché ou tu es encore en phase d'exploration ?
6. Tu as besoin de : pitch/présentation, étude de marché, offre de service, pricing ?
7. Tu veux vendre en ligne, en présentiel, ou les deux ?
8. Tu as un budget marketing ou tu pars sur du 100% organique ?
9. Quel est ton délai pour avoir quelque chose de fonctionnel ?
```

### ⚙️ Track AUTOMATISATION / INTÉGRATIONS / APIS

```
4. Tu veux automatiser quoi exactement ? (tâche manuelle répétitive / connexion entre outils / scraping / traitement de fichiers)
5. Quels outils sont impliqués ? (Notion, Google Sheets, Slack, email, autre)
6. Tu utilises Python ou tu préfères du no-code (Zapier, Make, n8n) ?
7. La tâche tourne combien de fois ? (une fois / régulièrement / en temps réel)
8. Tu as besoin d'authentification OAuth / clés API ?
```

### 🎮 Track JEU / GAME DEVELOPMENT

```
4. Quel type de jeu ? (2D, 3D, puzzle, RPG, simulation, autre)
5. Quel moteur envisages-tu ? (Unity, Godot, Unreal, from scratch, pas encore décidé)
6. Solo ou multijoueur ?
7. Plateformes cibles : PC, mobile, console, web ?
8. Tu as déjà des assets graphiques ou tu pars de zéro ?
9. MVP ou jeu complet ?
```

### 🔒 Track SÉCURITÉ / AUDIT / PENTEST

```
4. C'est pour auditer ton propre système ou celui d'un client (avec autorisation) ?
5. Périmètre : web app, infrastructure réseau, mobile, code source ?
6. Tu veux : audit complet, pentest ciblé, revue de code, ou monitoring continu ?
7. Tu as déjà un rapport de vulnérabilités ou tu pars de zéro ?
8. Deadline pour le rapport / livrable ?
```

---

## PHASE 3 — Questions communes de fin (toujours poser après le track)

Ces questions s'ajoutent après le track pour contextualiser les recommandations.

```
A. Quelle est ta stack technique actuelle ? (langages, frameworks, outils — ou "aucune encore")
B. Qu'est-ce qui est le plus urgent à résoudre cette semaine ?
C. Y a-t-il des contraintes particulières ? (budget, délai, conformité, client imposé, etc.)
```

---

## PHASE 4 — Scan et jugement

Après avoir collecté les réponses :

### 4a. Extraire les mots-clés
Extraire 8-12 mots-clés fonctionnels depuis les réponses :
- Domaine : web, data, llm, mobile, odoo, game, security...
- Actions : analyse, deploy, setup, audit, automate, design...
- Tech : python, wordpress, react, flutter, postgresql...
- Phase : strategy, research, development, testing, launch...

### 4b. Scanner les skills
```bash
grep -riE "keyword1|keyword2|keyword3|keyword4" ~/.claude/skills/*/SKILL.md -l 2>/dev/null | head -30
```

Aussi lire ~/Documents/skills-guide.md sections "Cas d'usage courants" pour trouver des situations similaires.

### 4c. Juger chaque skill trouvé
Pour chaque skill matchant, évaluer :
- **Pertinence directe** : couvre exactement un besoin exprimé → inclure en priorité haute
- **Pertinence complémentaire** : utile en combinaison → inclure en priorité moyenne
- **Phase du projet** : à quel moment utiliser ce skill (maintenant / bientôt / plus tard)
- **Effort** : ce skill accélère significativement ou juste marginalement ?

Ne pas inclure de skills faiblement pertinents pour ne pas surcharger.

---

## PHASE 5 — Format de sortie

```
🚀 PLAN POUR TON PROJET : [résumé du projet en 1 phrase]

━━ PAR OÙ COMMENCER (cette semaine) ━━
→ /skill-name — [pourquoi maintenant, action concrète]
→ /skill-name — [pourquoi maintenant, action concrète]

━━ PHASE SUIVANTE (dans 1-2 semaines) ━━
→ /skill-name — [quand et pourquoi]
→ /skill-name — [quand et pourquoi]

━━ PLUS TARD (selon avancement) ━━
→ /skill-name — [condition pour le déclencher]

🔗 Combinaisons recommandées :
  - /skill-A + /skill-B ensemble pour [objectif précis]

⚠️ Ce que tu as besoin mais qui n'a pas de skill dédié :
  - [besoin non couvert → suggérer approche manuelle ou alternative]

👉 Première action concrète : tape /[skill-name] et dis-moi [contexte précis]
```

---

## Règles

- Adapter le nombre de questions au projet : projets simples → 5-7 questions, projets complexes → 10-12 questions
- Ne pas poser toutes les questions de tous les tracks, seulement le track dominant + questions communes
- Si le projet est mixte (ex: site web avec data analytics), combiner les questions pertinentes des deux tracks
- Toujours citer le nom du skill avec `/` devant pour que l'utilisateur sache comment le déclencher
- Si un besoin n'est pas couvert par un skill, le dire clairement plutôt que de forcer une correspondance
- Prioriser la clarté sur l'exhaustivité : 5 skills bien choisis valent mieux que 20 skills vaguement pertinents
