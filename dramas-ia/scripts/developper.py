#!/usr/bin/env python3
"""Développe les prompts d'un épisode : remplace chaque {verrou} par sa phrase exacte de SERIE.md.

Usage : python3 developper.py <dossier-de-la-serie> E01 [E02 ...]

Écrit, pour chaque épisode :
  rendus/E01/prompts/clip01.txt …   un prompt prêt à coller par clip
  rendus/E01/prompts/ingredients.tsv la durée et les ingrédients (images) à joindre pour chaque clip
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from serie_lib import Episode, Serie  # noqa: E402


def image_de(serie, ref):
    nom = ref.lstrip("@")
    for ext in (".png", ".jpg", ".jpeg", ".webp"):
        chemin = serie.dossier / "references" / f"{nom}{ext}"
        if chemin.exists():
            return str(chemin.relative_to(serie.dossier))
    return f"(manquante : references/{nom}.png)"


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(2)
    serie = Serie(sys.argv[1])
    erreurs = 0
    for code in sys.argv[2:]:
        code = code.upper().removesuffix(".MD")
        chemin = serie.dossier / "episodes" / f"{code}.md"
        if not chemin.exists():
            print(f"{code} : fichier {chemin} introuvable")
            erreurs += 1
            continue
        ep = Episode(chemin)
        sortie = serie.dossier / "rendus" / code / "prompts"
        sortie.mkdir(parents=True, exist_ok=True)
        lignes = ["clip\tdebut-fin\tduree\tingredients\timages"]
        for c in ep.clips:
            if c.prompt is None:
                print(f"{code} clip {c.numero:02d} : pas de bloc ```text, ignoré")
                erreurs += 1
                continue
            texte, inconnus = serie.developper(c.prompt)
            if inconnus:
                print(f"{code} clip {c.numero:02d} : verrous non définis : {', '.join(sorted(set(inconnus)))}")
                erreurs += 1
                continue
            (sortie / f"clip{c.numero:02d}.txt").write_text(texte + "\n", encoding="utf-8")
            images = ", ".join(image_de(serie, r) for r in c.ingredients) or "aucune"
            lignes.append(
                f"{c.numero:02d}\t{c.debut // 60}:{c.debut % 60:02d}-{c.fin // 60}:{c.fin % 60:02d}"
                f"\t{c.duree} s\t{', '.join(c.ingredients) or 'aucun'}\t{images}"
            )
        (sortie / "ingredients.tsv").write_text("\n".join(lignes) + "\n", encoding="utf-8")
        print(f"{code} : {len(lignes) - 1} prompt(s) écrits dans {sortie}")
    sys.exit(1 if erreurs else 0)


if __name__ == "__main__":
    main()
