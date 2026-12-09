"""La géopolitique en 50 fiches : données et libellés (page en français)."""
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
_D = json.load(open(os.path.join(ROOT, "geopolitique.json"), encoding="utf-8"))

G_DIR = "geopolitique"
THEMES = _D["themes"]
FICHES = _D["fiches"]
EDITION = "décembre 2026"
ARRET = "9 décembre 2026"

TXT = dict(
    title="La géopolitique en 50 fiches",
    sub="Défis, enjeux et conflits d’un monde en recomposition",
    lead="Cinquante fiches pour comprendre les rivalités de puissance, des théories classiques aux scénarios pour 2030. "
         "Chaque fiche tient en une page : l’essentiel, des repères datés, une analyse, une lecture critique, des notions clés et des sources numérotées.",
    search="Chercher une notion, un pays, un détroit…",
    all="Tous les thèmes",
    none="Aucune fiche ne correspond à cette recherche.",
    plan="Plan de l’ouvrage",
    essentiel="L’essentiel",
    analyse="Analyse",
    critique="Lecture critique",
    reperes="Repères",
    notions="Notions clés",
    sources="Sources",
    citer="Pour citer cette fiche",
    back="Toutes les fiches",
    prev="Fiche précédente",
    next="Fiche suivante",
    theme="Thème",
    fiche="Fiche",
    method="Méthode : les faits d’actualité sont arrêtés au " + ARRET + " et renvoient à des sources publiques vérifiables. "
           "Chaque repère et chaque affirmation datée est appelé par un numéro de note.",
)


def search_text(f):
    return " ".join([f["title"], f["essentiel"], " ".join(f["analyse"]), f["critique"], " ".join(f["notions"]),
                     " ".join(r["date"] + " " + r["texte"] for r in f["reperes"])])
