"""Lecture des fichiers d'une série dramas-ia (SERIE.md, CARTE.md, episodes/E*.md).

Bibliothèque standard seulement. Utilisée par verifier.py et developper.py.
"""
import re
from pathlib import Path

RE_VERROU_DEF = re.compile(r"^- \{([\w-]+)\} : (.+)$", re.M)
RE_VERROU_USE = re.compile(r"\{([\w-]+)\}")
RE_REF = re.compile(r"@[\w-]+")
RE_ENTETE = re.compile(r"^# ÉPISODE (\d+) · « (.+?) » · (\d+) s · (.+)$", re.M)
RE_CLIP = re.compile(r"^### Clip (\d+) · (\d+):(\d\d)–(\d+):(\d\d) · (\d+) s\s*$", re.M)
RE_REPLIQUE = re.compile(r"«\s*([^»]+?)\s*»")
RE_MOT = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿ0-9]+(?:['’][A-Za-zÀ-ÖØ-öø-ÿ]+)*")
RE_PROMPT = re.compile(r"```text\n(.*?)```", re.S)


def mots(texte):
    return len(RE_MOT.findall(texte))


def normalise(texte):
    return " ".join(RE_MOT.findall(texte.lower().replace("’", "'")))


def section(texte, titre):
    """Contenu d'une section « ## titre » jusqu'à la section suivante de même niveau."""
    m = re.search(rf"^## {re.escape(titre)}\s*$", texte, re.M)
    if not m:
        return None
    suite = re.search(r"^## ", texte[m.end():], re.M)
    return texte[m.end(): m.end() + suite.start()] if suite else texte[m.end():]


class Serie:
    def __init__(self, dossier):
        self.dossier = Path(dossier)
        self.texte = (self.dossier / "SERIE.md").read_text(encoding="utf-8")
        self.reglages = {}
        bloc = section(self.texte, "Réglages") or ""
        for ligne in bloc.splitlines():
            m = re.match(r"^- (.+?) : (.+)$", ligne.strip())
            if m:
                self.reglages[m.group(1).strip().lower()] = m.group(2).strip()
        self.verrous = dict(RE_VERROU_DEF.findall(self.texte))
        self.refs = set(RE_REF.findall(self.texte))

    def reglage_nombre(self, nom, defaut):
        valeur = self.reglages.get(nom.lower())
        m = re.search(r"\d+", valeur or "")
        return int(m.group()) if m else defaut

    @property
    def duree_max_clip(self):
        return self.reglage_nombre("Durée max d'un clip", 8)

    @property
    def duree_visee(self):
        return self.reglage_nombre("Durée visée d'un épisode", 70)

    @property
    def ingredients_max(self):
        return self.reglage_nombre("Ingrédients max par clip", 3)

    def episodes(self):
        return sorted((self.dossier / "episodes").glob("E*.md"))

    def developper(self, texte):
        """Remplace chaque {verrou} par sa phrase. Renvoie (texte, verrous inconnus)."""
        inconnus = []

        def remplace(m):
            nom = m.group(1)
            if nom in self.verrous:
                return self.verrous[nom]
            inconnus.append(nom)
            return m.group(0)

        return RE_VERROU_USE.sub(remplace, texte), inconnus


class Clip:
    def __init__(self, entete, corps):
        self.numero = int(entete.group(1))
        self.debut = int(entete.group(2)) * 60 + int(entete.group(3))
        self.fin = int(entete.group(4)) * 60 + int(entete.group(5))
        self.duree = int(entete.group(6))
        self.corps = corps
        m = re.search(r"^Ingrédients : (.+)$", corps, re.M)
        self.ligne_ingredients = m.group(1).strip() if m else None
        self.ingredients = RE_REF.findall(self.ligne_ingredients or "")
        m = re.search(r"^Répliques : (.+)$", corps, re.M)
        self.ligne_repliques = m.group(1).strip() if m else None
        self.repliques = RE_REPLIQUE.findall(self.ligne_repliques or "")
        m = RE_PROMPT.search(corps)
        self.prompt = m.group(1).strip() if m else None


class Episode:
    def __init__(self, chemin):
        self.chemin = Path(chemin)
        self.texte = self.chemin.read_text(encoding="utf-8")
        m = RE_ENTETE.search(self.texte)
        self.entete_ok = bool(m)
        self.numero = int(m.group(1)) if m else None
        self.titre = m.group(2).strip() if m else None
        self.duree = int(m.group(3)) if m else None
        self.script = section(self.texte, "Script")
        bloc_clips = section(self.texte, "Clips") or ""
        entetes = list(RE_CLIP.finditer(bloc_clips))
        self.clips = []
        for i, e in enumerate(entetes):
            fin = entetes[i + 1].start() if i + 1 < len(entetes) else len(bloc_clips)
            self.clips.append(Clip(e, bloc_clips[e.end():fin]))
        self.titres_clips_mal_formes = [
            l for l in bloc_clips.splitlines()
            if l.startswith("### Clip") and not RE_CLIP.match(l)
        ]


def titres_carte(dossier):
    chemin = Path(dossier) / "CARTE.md"
    if not chemin.exists():
        return None
    titres = {}
    for ligne in chemin.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|", ligne)
        if m:
            titres[int(m.group(1))] = m.group(2)
    return titres
