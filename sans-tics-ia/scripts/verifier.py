#!/usr/bin/env python3
"""Repère les tics d'écriture IA dans des fichiers txt, md, html, css, tex, docx ou pdf.

Usage : python3 verifier.py <fichier> [<fichier>...]
Code de sortie : 0 si aucune alerte, 1 sinon.
Ne voit que ce qui se repère mécaniquement : le rythme, les triplets et le ton restent à juger.
"""
import re
import subprocess
import sys
import zipfile
from pathlib import Path

# Mots signalés partout (sauf sens technique : à juger).
MOTS_FR = [
    "crucial", "cruciale", "cruciaux", "primordial", "incontournable", "holistique", "révolutionnaire",
    "de pointe", "synergie", "tapisserie", "pierre angulaire", "catalyseur", "multifacette", "méticuleu",
    "inestimable", "tirer parti", "capitaliser sur", "paysage", "levier", "témoigne", "met en lumière",
    "mettre en lumière", "souligne l", "marque un tournant", "ouvre la voie", "joue un rôle",
    "s'inscrit dans", "se positionne comme", "s'impose comme", "fait office de", "niché",
    "riche patrimoine", "impact durable", "en constante évolution", "à l'ère d", "dans un monde où",
    "il est important de noter", "il convient de", "il s'agit de comprendre", "en résumé", "en conclusion",
    "au final", "en définitive", "n'hésitez pas", "j'espère que cela", "excellente question",
    "les experts", "de nombreux observateurs", "selon plusieurs sources", "pourrait potentiellement",
    "voici l'essentiel", "soyons clairs", "soyons honnêtes", "plongeons", "plongez", "dans cet article",
    "comme nous l'avons vu", "selon mes dernières", "en tant qu'ia", "véritable",
]
MOTS_EN = [
    "delve", "tapestry", "testament", "pivotal", "underscore", "showcas", "boasts", "vibrant",
    "intricate", "interplay", "meticulous", "garner", "leverage", "multifaceted", "fostering", "seamless",
    "cutting-edge", "game-changing", "in today's", "important to note", "serves as", "stands as",
    "deep dive", "embark", "realm", "beacon", "unlock the", "elevate your", "i hope this helps",
    "great question", "as of my last",
]
# Débuts de phrase de chatbot.
DEBUTS = r"(?:^|[.!?]\s+)(Bien sûr|Tout à fait|Absolument|Certainement|Excellente question|Voici une version)\b"
TRANSITIONS = ["en outre", "de plus", "par ailleurs", "néanmoins", "toutefois", "dès lors", "en somme",
               "moreover", "furthermore", "additionally"]

TOURNURES = [
    (r"\bnon seulement\b.{0,90}\bmais (aussi|également)\b", "contraste « non seulement… mais aussi »"),
    (r"\bce n['’]est pas\b[^.]{0,70}[,.;]\s*c['’]est\b", "contraste « ce n'est pas X, c'est Y »"),
    (r"\bpas de \w+[^.]{0,30}, pas de \w+[^.]{0,30}, juste\b", "contraste « pas de X, pas de Y, juste Z »"),
    (r"\bnot only\b.{0,90}\bbut also\b|\bit['’]s not\b[^.]{0,60}[,;.]\s*it['’]s\b", "contraste mis en scène (anglais)"),
    (r",\s+(contribuant|soulignant|renforçant|favorisant|garantissant|illustrant|reflétant|témoignant)\b", "commentaire creux en participe"),
    (r",\s+(highlighting|underscoring|emphasizing|ensuring|reflecting|contributing to|fostering)\b", "commentaire creux en -ing"),
    (r"(^|\s)(Et ça compte|C'est là que tout change|Rien de plus|Point final)\s*\.", "phrase de chute théâtrale"),
    (r"^\s*[A-ZÉÀ][\wéèêàç]{1,15}\.\s+[A-ZÉÀ][\wéèêàç]{1,15}\.\s*$", "fragments courts collés"),
    (r"^\s*([-*•]|\d+\.)\s+\*\*[^*]{1,40}\*\*\s*:", "puce à libellé en gras"),
    (r"^#{1,6}\s.*\?\s*$", "titre en forme de question"),
    (r"^#{1,6}\s.*(→|[\U0001F300-\U0001FAFF])", "flèche ou emoji dans un titre"),
    (r"\*\*_|_\*\*", "mise en relief imbriquée **_mot_**"),
    (r"contentReference\[oaicite|utm_source=chatgpt|\[(DATE|URL|NOM|NAME)\]", "trace de copier-coller IA"),
]
VISUEL = [
    (r"linear-gradient\([^)]*(#(?:7c3aed|8b5cf6|a855f7|6d28d9|9333ea|a78bfa|c084fc|6366f1|8b5cf6)|purple|violet)", "dégradé violet"),
    (r"border-radius\s*:\s*(9999px|999px|[5-9]\d\s*px|[1-9]\d{2,}\s*px|[3-9]\d*(\.\d+)?rem|50%)", "forme pilule (vérifier : bouton ?)"),
    (r"\brounded-full\b", "classe Tailwind rounded-full (pilule)"),
    (r"<meta[^>]+name=[\"']generator[\"']", "balise meta generator"),
    (r"(built|made|generated|powered) (with|by) (v0|lovable|bolt|claude|chatgpt|gpt|ai\b)|généré par (l['’])?ia", "badge ou mention IA"),
    (r"(témoignage|testimonial|avis clients?|trusted by|\+\s?\d[\d\s.,]*\s?(clients|utilisateurs|users))", "avis ou chiffres affichés : vérifier qu'ils sont réels"),
    (r"<h[1-3][^>]*>[^<]*<(em|i)>", "titre avec mot en italique"),
]
EMOJI = re.compile("[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF⭐⭕✅❌]")
WEB = (".html", ".htm", ".css", ".scss", ".jsx", ".tsx", ".vue", ".svelte", ".astro")
CODE = (".css", ".scss", ".js", ".jsx", ".ts", ".tsx", ".py")


def lire(chemin: Path) -> str:
    ext = chemin.suffix.lower()
    if ext == ".docx":
        xml = zipfile.ZipFile(chemin).read("word/document.xml").decode("utf-8")
        paras = re.findall(r"<w:p[ >].*?</w:p>", xml, flags=re.S)
        return "\n".join(re.sub(r"<[^>]+>", "", p) for p in paras)
    if ext == ".pdf":
        return subprocess.run(["pdftotext", "-layout", str(chemin), "-"], capture_output=True, text=True).stdout
    return chemin.read_text(encoding="utf-8", errors="replace")


def analyser(chemin: Path) -> list[tuple[int, str, str]]:
    texte = lire(chemin)
    ext = chemin.suffix.lower()
    alertes = []
    droites = courbes = 0
    for n, brut in enumerate(texte.splitlines(), 1):
        if ext == ".tex" and brut.lstrip().startswith("%"):
            continue
        if ext in CODE and re.match(r"\s*(/\*|\*|//|#)", brut):
            continue
        ligne = re.sub(r"<[^>]+>", " ", brut) if ext in (".html", ".htm") else brut
        bas = ligne.lower()
        if re.search(r"[—–]", ligne) or (ext == ".tex" and re.search(r"(?<![-\w])--(?!-)|---", ligne)):
            alertes.append((n, "tiret long", brut.strip()))
        if EMOJI.search(ligne):
            alertes.append((n, "emoji", brut.strip()))
        for mot in MOTS_FR + MOTS_EN:
            if re.search(r"(?<![\w-])" + re.escape(mot), bas):
                alertes.append((n, f"mot ou formule IA : « {mot} »", brut.strip()))
        if re.search(DEBUTS, ligne):
            alertes.append((n, "début de phrase de chatbot", brut.strip()))
        trans = [t for t in TRANSITIONS if re.search(r"(?<!\w)" + t + r"\b", bas)]
        if len(trans) >= 2:
            alertes.append((n, f"transitions en série ({', '.join(trans)})", brut.strip()))
        for motif, nom in TOURNURES:
            if re.search(motif, ligne, flags=re.I if "A-Z" not in motif else 0):
                alertes.append((n, nom, brut.strip()))
        if ext in WEB:
            for motif, nom in VISUEL:
                if re.search(motif, brut, flags=re.I):
                    alertes.append((n, nom, brut.strip()))
        if ext not in CODE + (".html", ".htm"):
            droites += len(re.findall(r"[A-Za-zÀ-ÿ]'[A-Za-zÀ-ÿ]", ligne))
            courbes += len(re.findall(r"[A-Za-zÀ-ÿ]’[A-Za-zÀ-ÿ]", ligne))
    if droites and courbes:
        alertes.append((0, f"apostrophes mélangées ({droites} droites, {courbes} courbes)", ""))
    if ext == ".md":
        gras = len(re.findall(r"\*\*[^*]+\*\*", texte))
        mots = max(len(texte.split()), 1)
        if gras / mots > 0.02:
            alertes.append((0, f"gras dense ({gras} passages pour {mots} mots)", ""))
    return alertes


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    total = 0
    for nom in sys.argv[1:]:
        chemin = Path(nom)
        if not chemin.exists():
            print(f"{nom} : fichier introuvable")
            continue
        alertes = analyser(chemin)
        total += len(alertes)
        print(f"\n{nom} : {len(alertes)} alerte(s)")
        for n, type_, ligne in alertes:
            lieu = f"l.{n}" if n else "global"
            extrait = (ligne[:110] + "…") if len(ligne) > 110 else ligne
            print(f"  {lieu:>7}  {type_}" + (f"\n           {extrait}" if extrait else ""))
    print(f"\nTotal : {total} alerte(s)")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
