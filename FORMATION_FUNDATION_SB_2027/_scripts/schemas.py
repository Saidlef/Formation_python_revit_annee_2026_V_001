"""Schémas explicatifs des fascicules, dessinés avec matplotlib.

Chaque schéma est une fonction qui enregistre un PNG et renvoie son chemin.
Les schémas sont décrits par des boîtes (texte, position) et des flèches,
dans une charte sobre cohérente avec les documents Word.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

BLEU = "#1F3A5F"
GRIS = "#595959"
TRAIT = "#7A8699"
FOND_ACCENT = "#E3ECF7"
FOND_ALERTE = "#FBE9E7"
ROUGE = "#A23B2A"

plt.rcParams["font.family"] = "DejaVu Sans"


def _figure(largeur: float, hauteur: float):
    fig, ax = plt.subplots(figsize=(largeur, hauteur), dpi=200)
    ax.set_xlim(0, largeur)
    ax.set_ylim(0, hauteur)
    ax.axis("off")
    return fig, ax


def _boite(ax, x, y, l, h, texte, fond="white", bord=TRAIT, gras=False, taille=9, couleur="black"):
    ax.add_patch(FancyBboxPatch((x, y), l, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                facecolor=fond, edgecolor=bord, linewidth=1.2))
    ax.text(x + l / 2, y + h / 2, texte, ha="center", va="center", fontsize=taille,
            fontweight="bold" if gras else "normal", color=couleur, wrap=True)


def _fleche(ax, x1, y1, x2, y2, couleur=TRAIT, style="-|>", pointille=False, rayon=0.0):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, mutation_scale=12,
                                 color=couleur, linewidth=1.2, linestyle="--" if pointille else "-",
                                 connectionstyle=f"arc3,rad={rayon}"))


def _titre(ax, x, y, texte):
    ax.text(x, y, texte, fontsize=11, fontweight="bold", color=BLEU, ha="left", va="center")


def _enregistrer(fig, chemin: Path) -> Path:
    chemin.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(chemin, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return chemin


# --- Module 1 ---------------------------------------------------------------------

def m01_deux_approches(chemin: Path) -> Path:
    """Approche « maquette d'abord » contre approche « décision d'abord »."""
    fig, ax = _figure(10, 5.2)
    _titre(ax, 0.2, 5.0, "Deux façons de commencer un projet BIM")

    ax.text(2.6, 4.45, "Maquette d'abord", ha="center", fontsize=10, fontweight="bold", color=ROUGE)
    etapes_a = ["« Livrez une maquette Revit LOD 400 »", "Des milliers de paramètres saisis",
                "Livraison : on découvre ce qui manque", "Ressaisie manuelle dans la GMAO"]
    for i, t in enumerate(etapes_a):
        y = 3.6 - i * 0.95
        _boite(ax, 0.6, y, 4.0, 0.62, t, fond=FOND_ALERTE if i == 3 else "white")
        if i:
            _fleche(ax, 2.6, y + 0.95, 2.6, y + 0.62)

    ax.text(7.4, 4.45, "Décision d'abord", ha="center", fontsize=10, fontweight="bold", color=BLEU)
    etapes_b = ["Quelles décisions devons-nous prendre ?", "Quelles informations pour chacune ?",
                "Quels livrables, quand, contrôlés comment ?", "EIR contractuel, données exploitables"]
    for i, t in enumerate(etapes_b):
        y = 3.6 - i * 0.95
        _boite(ax, 5.4, y, 4.0, 0.62, t, fond=FOND_ACCENT if i == 3 else "white", gras=(i == 3))
        if i:
            _fleche(ax, 7.4, y + 0.95, 7.4, y + 0.62)
    ax.plot([5.0, 5.0], [0.6, 4.6], color="#D0D0D0", linewidth=1)
    return _enregistrer(fig, chemin)


def m01_chaine(chemin: Path) -> Path:
    """Chaîne décision, information, livrable, contrôle, réception, avec boucle de correction."""
    fig, ax = _figure(10, 3.6)
    _titre(ax, 0.2, 3.4, "L'EIR relie chaque décision du maître d'ouvrage à une livraison contrôlée")
    noms = ["Décision\ndu MOA", "Information\nnécessaire", "Exigence\n(EIR)", "Livrable\nau jalon",
            "Contrôle", "Réception"]
    l, h, y = 1.35, 0.95, 1.6
    xs = [0.2 + i * 1.62 for i in range(len(noms))]
    for i, (x, n) in enumerate(zip(xs, noms)):
        _boite(ax, x, y, l, h, n, fond=FOND_ACCENT if i in (2, 5) else "white", gras=i in (2, 5))
        if i:
            _fleche(ax, xs[i - 1] + l, y + h / 2, x, y + h / 2)
    _fleche(ax, xs[4] + l / 2, y, xs[3] + l / 2, y, couleur=ROUGE, pointille=True, rayon=-0.6)
    ax.text((xs[3] + xs[4] + l) / 2, 0.85, "non conforme : correction et nouvelle livraison",
            ha="center", fontsize=8.5, color=ROUGE)
    return _enregistrer(fig, chemin)


def m01_place_contrat(chemin: Path) -> Path:
    """Place de l'EIR parmi les pièces du marché et la réponse du titulaire."""
    fig, ax = _figure(10, 4.8)
    _titre(ax, 0.2, 4.6, "L'EIR est une pièce du marché ; le BEP est la réponse du titulaire")
    _boite(ax, 0.3, 3.2, 3.0, 0.8, "Maître d'ouvrage\n(partie désignante)", fond=FOND_ACCENT, gras=True)
    _boite(ax, 6.7, 3.2, 3.0, 0.8, "Titulaire\n(partie désignée)", fond="white", gras=True)
    _boite(ax, 0.3, 1.7, 3.0, 0.9, "Pièces du marché :\nCPS, EIR en annexe,\nprotocole d'information")
    _boite(ax, 6.7, 1.7, 3.0, 0.9, "BEP de réponse\npuis plans de livraison\n(MIDP, TIDP)")
    _boite(ax, 3.5, 0.2, 3.0, 0.9, "Livraisons contrôlées\npar rapport aux critères\nd'acceptation de l'EIR", fond=FOND_ACCENT)
    _fleche(ax, 1.8, 3.2, 1.8, 2.6)
    _fleche(ax, 8.2, 3.2, 8.2, 2.6)
    _fleche(ax, 3.3, 2.15, 6.7, 2.15)
    ax.text(5.0, 2.32, "exige", ha="center", fontsize=8.5, color=GRIS)
    _fleche(ax, 8.2, 1.7, 6.5, 0.65)
    ax.text(7.75, 1.05, "livre", fontsize=8.5, color=GRIS)
    _fleche(ax, 3.5, 0.65, 1.8, 1.7)
    ax.text(2.3, 0.35, "accepte\nou refuse", fontsize=8.5, color=GRIS, ha="center")
    return _enregistrer(fig, chemin)


# --- Module 2 ---------------------------------------------------------------------

def m02_cascade(chemin: Path) -> Path:
    """Cascade des exigences : OIR vers PIR et AIR, puis EIR ; PIM vers AIM."""
    fig, ax = _figure(10, 5.6)
    _titre(ax, 0.2, 5.4, "Les exigences descendent de l'organisation vers chaque marché")
    _boite(ax, 3.2, 4.2, 3.6, 0.75, "OIR\nbesoins de l'organisation", fond=FOND_ACCENT, gras=True)
    _boite(ax, 0.6, 2.75, 3.6, 0.75, "PIR\nbesoins pour les décisions du projet")
    _boite(ax, 5.8, 2.75, 3.6, 0.75, "AIR\nbesoins pour exploiter l'actif")
    _boite(ax, 3.2, 1.3, 3.6, 0.75, "EIR\nexigences pour un marché donné", fond=FOND_ACCENT, gras=True)
    _fleche(ax, 4.4, 4.2, 2.4, 3.5)
    _fleche(ax, 5.6, 4.2, 7.6, 3.5)
    _fleche(ax, 2.4, 2.75, 4.4, 2.05)
    _fleche(ax, 7.6, 2.75, 5.6, 2.05)
    _boite(ax, 0.6, 0.1, 3.6, 0.7, "PIM : informations produites\npendant la réalisation")
    _boite(ax, 5.8, 0.1, 3.6, 0.7, "AIM : informations pour\nexploiter l'actif")
    _fleche(ax, 4.2, 0.45, 5.8, 0.45)
    ax.text(5.0, 0.62, "transfert à la livraison", ha="center", fontsize=8.5, color=GRIS)
    _fleche(ax, 5.0, 1.3, 2.4, 0.8, pointille=True)
    ax.text(3.75, 1.2, "les livraisons forment", fontsize=8.5, color=GRIS, ha="right")
    _fleche(ax, 7.6, 2.75, 7.6, 0.8, pointille=True)
    ax.text(7.7, 1.7, "structure", fontsize=8.5, color=GRIS)
    return _enregistrer(fig, chemin)


def m02_parties(chemin: Path) -> Path:
    """Partie désignante, parties désignées principales et parties désignées."""
    fig, ax = _figure(10, 4.6)
    _titre(ax, 0.2, 4.4, "Qui commande l'information, et qui la produit")
    _boite(ax, 3.4, 3.2, 3.2, 0.8, "Partie désignante\n(maître d'ouvrage)", fond=FOND_ACCENT, gras=True)
    _boite(ax, 0.6, 1.7, 3.6, 0.8, "Partie désignée principale A\n(ex. maîtrise d'œuvre)", gras=True)
    _boite(ax, 5.8, 1.7, 3.6, 0.8, "Partie désignée principale B\n(ex. entreprise générale)", gras=True)
    for i, t in enumerate(["BET\nstructure", "BET\nfluides", "Économiste"]):
        _boite(ax, 0.2 + i * 1.5, 0.2, 1.35, 0.75, t, taille=8.5)
        _fleche(ax, 2.4, 1.7, 0.875 + i * 1.5, 0.95)
    for i, t in enumerate(["Lot CVC", "Lot\nélectricité", "Fabricant"]):
        _boite(ax, 5.4 + i * 1.5, 0.2, 1.35, 0.75, t, taille=8.5)
        _fleche(ax, 7.6, 1.7, 6.075 + i * 1.5, 0.95)
    _fleche(ax, 4.4, 3.2, 2.4, 2.5)
    _fleche(ax, 5.6, 3.2, 7.6, 2.5)
    ax.text(2.6, 2.95, "EIR + marché", fontsize=8.5, color=GRIS, ha="center")
    ax.text(7.4, 2.95, "EIR + marché", fontsize=8.5, color=GRIS, ha="center")
    ax.text(5.0, 1.05, "EIR transmis\nen cascade", fontsize=8.5, color=GRIS, ha="center")
    return _enregistrer(fig, chemin)


def m02_processus(chemin: Path) -> Path:
    """Les huit étapes du processus de gestion de l'information de l'ISO 19650-2."""
    fig, ax = _figure(10, 4.4)
    _titre(ax, 0.2, 4.2, "Le processus de l'ISO 19650-2 en huit étapes")
    noms = ["1. Évaluation\net besoins", "2. Appel\nd'offres", "3. Réponse\nà l'offre", "4. Désignation",
            "5. Mobilisation", "6. Production\ncollaborative", "7. Livraison du\nmodèle", "8. Clôture\ndu projet"]
    l, h = 2.05, 0.95
    for i, n in enumerate(noms):
        ligne, col = divmod(i, 4)
        x = 0.2 + col * 2.45
        y = 2.65 - ligne * 1.75
        fond = FOND_ACCENT if i in (0, 1) else "white"
        _boite(ax, x, y, l, h, n, fond=fond, gras=i in (0, 1), taille=8.8)
        if col:
            _fleche(ax, x - 0.4, y + h / 2, x, y + h / 2)
    _fleche(ax, 0.2 + 3 * 2.45 + l / 2, 2.65, 0.2 + l / 2, 0.9 + h, rayon=0.0)
    ax.text(5.0, 0.35, "En bleu : les étapes où le maître d'ouvrage établit et transmet l'EIR",
            ha="center", fontsize=8.5, color=BLEU)
    return _enregistrer(fig, chemin)


def m02_cde(chemin: Path) -> Path:
    """États des conteneurs d'information dans le CDE (ISO 19650-1:2018)."""
    fig, ax = _figure(10, 3.4)
    _titre(ax, 0.2, 3.2, "Un conteneur d'information passe par quatre états dans le CDE")
    noms = [("En cours\n(work in progress)", "white"), ("Partagé\n(shared)", "white"),
            ("Publié\n(published)", FOND_ACCENT), ("Archivé\n(archived)", "white")]
    l, h, y = 2.0, 0.95, 1.5
    xs = [0.3 + i * 2.45 for i in range(4)]
    for i, ((n, f), x) in enumerate(zip(noms, xs)):
        _boite(ax, x, y, l, h, n, fond=f, gras=(i == 2))
        if i:
            _fleche(ax, xs[i - 1] + l, y + h / 2, x, y + h / 2)
    ax.text((xs[0] + xs[1] + l) / 2, y + h + 0.12, "vérifié", ha="center", fontsize=8.5, color=GRIS)
    ax.text((xs[1] + xs[2] + l) / 2, y + h + 0.12, "autorisé", ha="center", fontsize=8.5, color=GRIS)
    _fleche(ax, xs[1] + l / 2, y, xs[0] + l / 2, y, couleur=ROUGE, pointille=True, rayon=-0.5)
    ax.text((xs[0] + xs[1] + l) / 2, 0.45, "renvoyé pour correction", ha="center", fontsize=8.5, color=ROUGE)
    return _enregistrer(fig, chemin)


SCHEMAS = {
    "m01_deux_approches": m01_deux_approches,
    "m01_chaine": m01_chaine,
    "m01_place_contrat": m01_place_contrat,
    "m02_cascade": m02_cascade,
    "m02_parties": m02_parties,
    "m02_processus": m02_processus,
    "m02_cde": m02_cde,
}


def produire(nom: str, dossier: Path) -> Path:
    return SCHEMAS[nom](dossier / f"{nom}.png")
