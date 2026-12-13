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


SCHEMAS = {
    "m01_deux_approches": m01_deux_approches,
    "m01_chaine": m01_chaine,
    "m01_place_contrat": m01_place_contrat,
}


def produire(nom: str, dossier: Path) -> Path:
    return SCHEMAS[nom](dossier / f"{nom}.png")
