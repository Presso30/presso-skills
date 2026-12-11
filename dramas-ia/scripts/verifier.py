#!/usr/bin/env python3
"""Vérifie le dossier d'une série dramas-ia.

Usage : python3 verifier.py <dossier-de-la-serie> [E01 ...]
Affiche « OK » si tout respecte le format, sinon la liste des erreurs (code de sortie 1).
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from serie_lib import Episode, Serie, mots, normalise, titres_carte, RE_REPLIQUE, RE_VERROU_USE  # noqa: E402

CHAMPS_SCRIPT = [
    "HOOK (0:00 à 0:03)", "État ordinaire :", "Rupture :", "Question :", "SCÈNE",
    "BASCULE", "CLIFFHANGER", "Dernière image :", "Question qui fait enchaîner :",
    "Phrase qui gifle :", "Graines plantées :", "Dettes :",
]
MARQUE_FIN = "THE VERY LAST FRAME OF THE CLIP IS THIS:"


def verifier_serie(serie, err):
    for obligatoire in ("Réglages", "Verrous"):
        if f"## {obligatoire}" not in serie.texte:
            err.append(f"SERIE.md : il manque la section « ## {obligatoire} »")
    for nom in ("look", "voix", "sans_texte"):
        if nom not in serie.verrous:
            err.append(f"SERIE.md : il manque le verrou {{{nom}}}")
    if not (serie.dossier / "REGLES.md").exists():
        err.append("REGLES.md est absent")


def verifier_episode(serie, ep, carte, err, avert):
    nom = ep.chemin.name
    if not ep.entete_ok:
        err.append(f"{nom} : l'en-tête doit être « # ÉPISODE N · « Titre » · 64 s · Balise »")
        return
    if carte is not None:
        if ep.numero not in carte:
            err.append(f"{nom} : l'épisode {ep.numero} n'a pas de ligne dans CARTE.md")
        elif carte[ep.numero] != ep.titre:
            err.append(f"{nom} : titre « {ep.titre} » mais CARTE.md dit « {carte[ep.numero]} »")

    # En-tête : personnages
    m = re.search(r"^Personnages \((\d+)[^)]*\) : (.+)$", ep.texte, re.M)
    if not m:
        err.append(f"{nom} : il manque la ligne « Personnages (n) : … »")
    else:
        n = int(m.group(1))
        if n > 4:
            err.append(f"{nom} : {n} personnages, 4 au plus")
        noms = [x for x in re.split(r",\s*", m.group(2).strip()) if x]
        if len(noms) != n:
            avert.append(f"{nom} : Personnages ({n}) mais {len(noms)} noms listés")
    if not re.search(r"^Lieux? : ", ep.texte, re.M):
        err.append(f"{nom} : il manque la ligne « Lieu : » (ou « Lieux : »)")
    if not re.search(r"^Reprise : ", ep.texte, re.M):
        err.append(f"{nom} : il manque la ligne « Reprise : »")

    # Script
    if ep.script is None:
        err.append(f"{nom} : il manque la section « ## Script »")
        repliques_script = set()
    else:
        for champ in CHAMPS_SCRIPT:
            if champ not in ep.script:
                err.append(f"{nom} : il manque « {champ} » dans le script")
        hook = ep.script.split("SCÈNE", 1)[0]
        if "«" in hook.split("Variantes", 1)[0]:
            err.append(f"{nom} : une réplique dans le hook (le hook n'a jamais de réplique)")
        avant_bilan = ep.script.split("Phrase qui gifle", 1)[0]
        avant_bilan = "\n".join(l for l in avant_bilan.splitlines() if not l.strip().startswith("Variantes"))
        repliques = RE_REPLIQUE.findall(avant_bilan)
        repliques_script = {normalise(r) for r in repliques}
        longues = [r for r in repliques if mots(r) > 12]
        if len(longues) > 1:
            for r in longues:
                err.append(f"{nom} : réplique de {mots(r)} mots (12 au plus, une seule tirade tolérée) : « {r} »")
        elif longues:
            avert.append(f"{nom} : une tirade de {mots(longues[0])} mots, à garder pour un grand paiement")
        total = sum(mots(r) for r in repliques)
        plafond = round(95 * ep.duree / 60)
        if total > plafond:
            err.append(f"{nom} : {total} mots de dialogue pour {ep.duree} s (plafond {plafond})")

    # Clips
    for ligne in ep.titres_clips_mal_formes:
        err.append(f"{nom} : titre de clip mal formé : « {ligne} » (attendu « ### Clip 01 · 0:00–0:08 · 8 s »)")
    if not ep.clips:
        err.append(f"{nom} : aucun clip dans la section « ## Clips »")
        return
    attendu = 0
    for i, c in enumerate(ep.clips):
        nc = f"{nom} clip {c.numero:02d}"
        if c.numero != i + 1:
            err.append(f"{nc} : numéro attendu {i + 1:02d}")
        if c.debut != attendu:
            err.append(f"{nc} : commence à {c.debut} s, attendu {attendu} s (trou ou chevauchement)")
        if c.fin - c.debut != c.duree:
            err.append(f"{nc} : {c.debut}–{c.fin} s ne fait pas {c.duree} s")
        if c.duree > serie.duree_max_clip:
            err.append(f"{nc} : {c.duree} s, {serie.duree_max_clip} s au plus")
        attendu = c.fin

        if c.ligne_ingredients is None:
            err.append(f"{nc} : il manque la ligne « Ingrédients : … »")
        else:
            if len(c.ingredients) > serie.ingredients_max:
                err.append(f"{nc} : {len(c.ingredients)} ingrédients, {serie.ingredients_max} au plus")
            for ref in c.ingredients:
                if ref not in serie.refs:
                    err.append(f"{nc} : {ref} n'existe pas dans SERIE.md")

        if c.ligne_repliques is None:
            err.append(f"{nc} : il manque la ligne « Répliques : … » (ou « Répliques : aucune »)")
        budget = int(2.5 * (c.duree - 1.5))
        total = sum(mots(r) for r in c.repliques)
        if total > budget:
            err.append(f"{nc} : {total} mots de répliques pour {c.duree} s (budget {budget})")
        for r in c.repliques:
            if repliques_script and normalise(r) not in repliques_script:
                err.append(f"{nc} : réplique absente du script, ou différente : « {r} »")

        if c.prompt is None:
            err.append(f"{nc} : il manque le bloc ```text du prompt")
            continue
        for v in RE_VERROU_USE.findall(c.prompt):
            if v not in serie.verrous:
                err.append(f"{nc} : verrou {{{v}}} non défini dans SERIE.md")
        if "{sans_texte}" not in c.prompt:
            err.append(f"{nc} : le prompt doit contenir {{sans_texte}}")
        if c.repliques and "{voix}" not in c.prompt:
            err.append(f"{nc} : le prompt a des répliques mais pas {{voix}}")
        for r in c.repliques:
            if normalise(r) not in normalise(c.prompt):
                err.append(f"{nc} : la réplique « {r} » n'est pas mot pour mot dans le prompt")
        for ref in c.ingredients:
            if ref not in c.prompt:
                avert.append(f"{nc} : l'ingrédient {ref} n'est pas décrit dans le prompt (REFERENCES)")

    if attendu != ep.duree:
        err.append(f"{nom} : les clips durent {attendu} s, l'en-tête annonce {ep.duree} s")
    if abs(ep.duree - serie.duree_visee) > 0.15 * serie.duree_visee:
        avert.append(f"{nom} : {ep.duree} s, loin de la durée visée de {serie.duree_visee} s")
    dernier = ep.clips[-1]
    if dernier.prompt and MARQUE_FIN not in dernier.prompt:
        err.append(f"{nom} : le dernier clip doit contenir « {MARQUE_FIN} »")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    dossier = Path(sys.argv[1])
    if not (dossier / "SERIE.md").exists():
        print(f"SERIE.md introuvable dans {dossier}")
        sys.exit(2)
    serie = Serie(dossier)
    err, avert = [], []
    verifier_serie(serie, err)
    carte = titres_carte(dossier)
    if carte is None:
        err.append("CARTE.md est absent")
    choix = {a.upper().removesuffix(".MD") for a in sys.argv[2:]}
    episodes = [e for e in serie.episodes() if not choix or e.stem.upper() in choix]
    if not episodes:
        err.append("aucun épisode trouvé dans episodes/")
    for chemin in episodes:
        verifier_episode(serie, Episode(chemin), carte, err, avert)
    for a in avert:
        print("attention :", a)
    if err:
        print("\n".join(err))
        print(f"\n{len(err)} erreur(s).")
        sys.exit(1)
    print(f"OK : {len(episodes)} épisode(s) au bon format.")


if __name__ == "__main__":
    main()
