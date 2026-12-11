---
name: skill-scanner
description: "Scanne le bloc de skills actifs (~/.agents/skills), les archives et le guide (~/Documents/skills-guide.md) pour vérifier si une solution existe déjà avant de coder ou d'installer quelque chose de nouveau. À déclencher AVANT de proposer une implémentation from scratch, ou quand l'utilisateur dit 'y a-t-il déjà un skill pour ça', 'est-ce qu'on a déjà quelque chose', 'avant de coder vérifie', 'scanne mes skills', 'skill-scanner'."
risk: safe
source: custom
---

# skill-scanner — Vérifier avant de construire

## Le principe

L'utilisateur a un bloc de skills actifs partagé entre Claude Code et Antigravity dans `~/.agents/skills/` (une soixantaine), et plusieurs centaines de skills archivés dans `~/.claude/skills-archive/` (LLM/IA, mobile, WordPress, SEO détaillé, Odoo, n8n, DevOps, etc.). Un skill archivé se réactive avec un `mv` : signaler qu'il existe plutôt que de recoder.

Trop souvent Claude propose de coder from scratch alors qu'un skill existant fait déjà 80% du travail. Ce skill force la vérification systématique.

## Quand déclencher

Automatiquement AVANT de :
- Proposer d'écrire un script pour une tâche récurrente
- Proposer d'installer un package pour un besoin standard
- Proposer une architecture custom pour un problème classique
- Répondre "je vais te construire X"

Explicitement quand l'utilisateur dit :
- "y a-t-il déjà un skill pour ça"
- "avant de coder vérifie ce qu'on a"
- "est-ce qu'on a déjà quelque chose"
- "scanne mes skills"
- "skill-scanner"

## Protocole

### Étape 1 — Reformuler le besoin en mots-clés
Extraire du besoin utilisateur 3-5 mots-clés fonctionnels (verbes + domaines).

Exemples :
- "Je veux automatiser l'envoi de mes newsletters" → mots-clés : email, newsletter, automation, mailchimp, campaign
- "Client veut analyser ses ventes" → mots-clés : analyse, ventes, data, business, dashboard
- "Faut que je fasse tourner un LLM local" → mots-clés : llm, local, inference, model, python

### Étape 2 — Scanner le guide
Lire `~/Documents/skills-guide.md` (chargé en contexte via CLAUDE.md).

Chercher dans :
1. **Section "🎯 Cas d'usage courants"** — situations concrètes déjà mappées
2. **Sections par phase** (Phase 0 à 10 + Utilitaires META) — descriptions "Quand :"
3. **Consolidation notes** — skills fusionnés avec references/

### Étape 3 — Scanner directement les SKILL.md si besoin
Si les mots-clés ne matchent aucune entrée du guide, faire :

```bash
grep -riE "keyword1|keyword2|keyword3" ~/.agents/skills/*/SKILL.md ~/.claude/skills-archive/*/SKILL.md \
  --include=SKILL.md -l 2>/dev/null | head -10
```

Puis lire le début de chaque SKILL.md matchant pour évaluer la pertinence.

### Étape 4 — Rapport structuré

Répondre dans ce format :

```
🔍 SCAN — [reformulation du besoin]

✅ Solutions déjà disponibles :
  1. <skill-name> — <ce qu'il fait pour ce besoin>
  2. <skill-name> — <ce qu'il fait pour ce besoin>
  
🔗 À combiner avec :
  - <skill complémentaire> pour <aspect complémentaire>

⚠️ Ce qui manque encore (si applicable) :
  - <partie non couverte par un skill existant>
  
👉 Recommandation : [Utiliser X et Y] OU [X couvre 80%, coder juste Z] OU [Rien de dispo, construire from scratch]
```

## Règles

- **Ne jamais** répondre "je vais coder ça pour toi" sans avoir scanné d'abord.
- **Toujours** citer 2-3 skills existants pertinents s'ils existent, même partiellement.
- **Toujours** proposer la combinaison la plus simple avant une solution custom.
- **Ne pas** re-scanner si le besoin est trivial (une commande simple, un renommage, etc.).
- Si le scan ne trouve rien de pertinent, le dire clairement — ne pas forcer une correspondance.

## Signal négatif

Si tu réponds à un besoin sans avoir vérifié le catalogue de skills alors qu'il pourrait exister, l'utilisateur perdra du temps à ré-inventer la roue et à installer des skills qu'elle possède déjà.

Le scan prend 5 secondes. La rédaction from scratch prend 10 minutes. Toujours scanner d'abord.
