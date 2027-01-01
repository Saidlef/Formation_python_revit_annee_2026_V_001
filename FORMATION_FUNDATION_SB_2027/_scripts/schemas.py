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
    _boite(ax, 6.7, 3.2, 3.0, 0.8, "Titulaire (partie\ndésignée principale)", fond="white", gras=True)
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
    """États des conteneurs dans le CDE et les deux contrôles (ISO 19650-1:2018)."""
    fig, ax = _figure(10, 5.4)
    _titre(ax, 0.2, 5.2, "Quatre états, deux contrôles")
    l, h, y = 2.1, 0.95, 3.0
    xs = [0.2, 3.95, 7.7]
    for x, n, accent in zip(xs, ["En cours\n(work in progress)", "Partagé\n(shared)", "Publié\n(published)"],
                            [False, False, True]):
        _boite(ax, x, y, l, h, n, fond=FOND_ACCENT if accent else "white", gras=accent)
    for g, d in zip(xs, xs[1:]):
        _fleche(ax, g + l, y + h / 2, d, y + h / 2)
    for x, texte in ((xs[0] + l + 0.82, "Contrôle 1\nl'équipe de tâche\nvérifie"),
                     (xs[1] + l + 0.82, "Contrôle 2\nla partie désignée\nprincipale autorise,\nle MOA accepte")):
        ax.text(x, y + h / 2 + 0.15, texte, ha="center", va="bottom", fontsize=8, color=BLEU)
    _fleche(ax, xs[1] + 0.5, y, xs[0] + l - 0.5, y, couleur=ROUGE, pointille=True, rayon=-0.35)
    ax.text(3.1, 2.12, "refusé : correction,\nnouvelle révision", ha="center", va="top", fontsize=8, color=ROUGE)
    _boite(ax, 3.95, 0.3, 5.85, 0.8, "Archivé (archived)\njournal des révisions partagées ou publiées, et des décisions")
    _fleche(ax, xs[1] + l / 2 + 0.3, y, xs[1] + l / 2 + 0.3, 1.1)
    _fleche(ax, xs[2] + l / 2, y, xs[2] + l / 2, 1.1)
    return _enregistrer(fig, chemin)


def m02_equipes(chemin: Path) -> Path:
    """Équipe de projet, équipes de réalisation, équipes de tâche : emboîtement."""
    fig, ax = _figure(10, 4.9)
    _titre(ax, 0.2, 4.7, "Trois équipes emboîtées")
    _boite(ax, 0.2, 0.15, 9.6, 4.2, "", fond="#F7F9FC")
    ax.text(0.45, 4.08, "ÉQUIPE DE PROJET", fontsize=9, fontweight="bold", color=BLEU, va="center")
    _boite(ax, 3.3, 3.25, 3.4, 0.65, "Partie désignante (maître d'ouvrage)", fond=FOND_ACCENT, gras=True, taille=8.6)
    for x0, pdp, taches in ((0.45, "Maîtrise d'œuvre", ["Architecte", "BET\nstructure", "BET\nfluides"]),
                            (5.15, "Entreprise générale", ["Gros œuvre", "Lot CVC", "Lot\nélectricité"])):
        _boite(ax, x0, 0.35, 4.4, 2.6, "", fond="white")
        ax.text(x0 + 0.2, 2.72, "Équipe de réalisation", fontsize=8.6, fontweight="bold", color=BLEU, va="center")
        _boite(ax, x0 + 0.5, 1.72, 3.4, 0.68, f"Partie désignée principale\n{pdp}", taille=8.4, gras=True)
        for i, nom in enumerate(taches):
            _boite(ax, x0 + 0.15 + i * 1.4, 0.5, 1.28, 0.95, f"Équipe de tâche\n{nom}", taille=7.2)
    return _enregistrer(fig, chemin)


def m02_recul(chemin: Path) -> Path:
    """Calcul à rebours : de la date de décision à la date de partage des modèles."""
    fig, ax = _figure(10, 3.5)
    _titre(ax, 0.2, 3.3, "Partir de la décision et remonter le temps (exemple)")
    jalons = [(1.0, "Mardi\n1er juin", "Modèles partagés"), (3.25, "Mardi\n8 juin", "Coordination finie"),
              (5.5, "Mardi\n15 juin", "Livraison au MOA"), (9.0, "Mercredi\n30 juin", "Décision")]
    y = 1.75
    for (x1, *_), (x2, *_), texte, fond in zip(jalons, jalons[1:], ["Coordonner\n5 jours", "Autoriser\n5 jours",
                                               "Examiner (maître d'ouvrage)\n10 jours"], ["white", "white", FOND_ACCENT]):
        _boite(ax, x1 + 0.06, y - 0.32, x2 - x1 - 0.12, 0.64, texte, fond=fond, taille=8.6)
    for x, date_, nom in jalons:
        ax.plot([x, x], [y - 0.5, y + 0.5], color=BLEU, linewidth=2)
        ax.text(x, y + 0.57, date_, ha="center", va="bottom", fontsize=8.6, color=BLEU, fontweight="bold")
        ax.text(x, y - 0.57, nom, ha="center", va="top", fontsize=8.6)
    _fleche(ax, 9.0, 0.6, 1.0, 0.6, couleur=ROUGE)
    ax.text(5.0, 0.42, "sens du calcul, en jours ouvrés", ha="center", va="top", fontsize=8.5, color=ROUGE)
    return _enregistrer(fig, chemin)


def m02_mise_en_place_cde(chemin: Path) -> Path:
    """Mise en place d'un CDE. Adapté de Radziejowska et Kwast-Kotlarek, 2026, fig. 4, CC BY 4.0."""
    fig, ax = _figure(10, 4.9)
    _titre(ax, 0.2, 4.7, "Mettre en place un CDE : quatre phases, huit étapes")
    phases = [("Phase 1\nDéfinir les règles", ["1. EIR et rôles", "2. Modèle de CDE", "3. États des fichiers",
                                              "4. Nommage, statuts,\nrévisions"]),
              ("Phase 2\nOrganiser les accès", ["5. Rôles et droits", "6. Revue et\napprobation"]),
              ("Phase 3\nRelier les données", ["7. Chantier, documents\net modèles"]),
              ("Phase 4\nAméliorer", ["8. Auditer et corriger"])]
    l, pas = 2.15, 2.45
    for i, (phase, etapes) in enumerate(phases):
        x = 0.2 + i * pas
        _boite(ax, x, 3.55, l, 0.75, phase, fond=FOND_ACCENT, gras=True, taille=8.8)
        if i:
            _fleche(ax, x - pas + l, 3.92, x, 3.92)
        for k, etape in enumerate(etapes):
            _boite(ax, x, 2.72 - k * 0.78, l, 0.6, etape, taille=8.4)
    return _enregistrer(fig, chemin)


# --- Modules 4, 9 et 13 -------------------------------------------------------------

def m04_fil(chemin: Path) -> Path:
    """Un objectif suivi de l'OIR à l'EIR : les ascenseurs d'un office."""
    fig, ax = _figure(10, 4.7)
    _titre(ax, 0.2, 4.5, "Un objectif, quatre niveaux d'exigences")
    _boite(ax, 2.9, 3.35, 4.2, 0.8, "OIR : connaître l'âge et le taux de panne\nde tous les ascenseurs du parc",
           fond=FOND_ACCENT, gras=True, taille=8.6)
    _boite(ax, 0.3, 1.85, 4.4, 0.9, "PIR : comparer deux solutions\nsur le coût et l'entretien,\navant la consultation", taille=8.6)
    _boite(ax, 5.3, 1.85, 4.4, 0.9, "AIR : cinq données par appareil\n(actif, fabricant, série,\nmise en service, garantie)", taille=8.6)
    _boite(ax, 2.9, 0.3, 4.2, 0.9, "EIR (EX-GEN-010) : livrer ces cinq données\nau DOE, pour 100 % des ascenseurs",
           fond=FOND_ACCENT, gras=True, taille=8.6)
    _fleche(ax, 4.2, 3.35, 2.6, 2.75)
    _fleche(ax, 5.8, 3.35, 7.4, 2.75)
    _fleche(ax, 2.6, 1.85, 4.2, 1.2)
    _fleche(ax, 7.4, 1.85, 5.8, 1.2)
    return _enregistrer(fig, chemin)


def m09_questions(chemin: Path) -> Path:
    """Les six questions auxquelles répond un EIR, avec leurs chapitres."""
    fig, ax = _figure(10, 3.9)
    _titre(ax, 0.2, 3.7, "Un EIR répond à six questions")
    cases = [("Pourquoi ?", "l'objectif", "ch. 3 et 4"), ("Quoi ?", "l'information", "ch. 7, 9 et 10"),
             ("Quelle précision ?", "le niveau nécessaire", "ch. 8"),
             ("Quelle forme ?", "le format et le circuit", "ch. 11 et 12"), ("Quand ?", "le jalon", "ch. 13"),
             ("Comment accepter ?", "le contrôle et le seuil", "ch. 14 à 16")]
    for i, (question, sens, chapitre) in enumerate(cases):
        ligne, col = divmod(i, 3)
        x, y = 0.3 + col * 3.2, 2.0 - ligne * 1.55
        _boite(ax, x, y, 3.0, 1.25, "", fond=FOND_ACCENT if i == 0 else "white")
        ax.text(x + 1.5, y + 0.95, question, ha="center", va="center", fontsize=10.5, fontweight="bold", color=BLEU)
        ax.text(x + 1.5, y + 0.6, sens, ha="center", va="center", fontsize=9)
        ax.text(x + 1.5, y + 0.25, chapitre, ha="center", va="center", fontsize=8.5, color=GRIS)
    return _enregistrer(fig, chemin)


def m09_reperes(chemin: Path) -> Path:
    """Repère du terrain et repère du projet, reliés par une position et un angle."""
    import math
    fig, ax = _figure(10, 5.2)
    _titre(ax, 0.2, 5.0, "Le repère du projet est situé et orienté par rapport au terrain")
    bx, by, ox, oy, angle = 1.6, 1.0, 4.6, 1.7, math.radians(18)
    ux, uy, vx, vy = math.cos(angle), math.sin(angle), -math.sin(angle), math.cos(angle)
    _fleche(ax, bx, by, bx, by + 2.4, couleur=GRIS)
    _fleche(ax, bx, by, bx + 2.2, by, couleur=GRIS)
    ax.text(bx, by + 2.5, "nord\ngéographique", ha="center", va="bottom", fontsize=8.5, color=GRIS)
    ax.text(bx + 2.25, by, "est", va="center", fontsize=8.5, color=GRIS)
    ax.plot([bx], [by], marker="s", markersize=9, color=ROUGE)
    ax.text(bx, by - 0.22, "Point connu : borne du géomètre\n(coordonnées et altitude relevées)", ha="center", va="top",
            fontsize=8.5, color=ROUGE)
    for k in range(4):  # files 1 à 4, puis A à C
        x0, y0 = ox + k * 1.25 * ux, oy + k * 1.25 * uy
        ax.plot([x0 - 0.3 * vx, x0 + 2.3 * vx], [y0 - 0.3 * vy, y0 + 2.3 * vy], color=TRAIT, linewidth=0.9, linestyle="-.")
        ax.text(x0 - 0.45 * vx, y0 - 0.45 * vy, str(k + 1), ha="center", va="center", fontsize=8.5, color=GRIS)
    for k, nom in enumerate("ABC"):
        x0, y0 = ox + k * 1.0 * vx, oy + k * 1.0 * vy
        ax.plot([x0 - 0.3 * ux, x0 + 4.1 * ux], [y0 - 0.3 * uy, y0 + 4.1 * uy], color=TRAIT, linewidth=0.9, linestyle="-.")
        ax.text(x0 + 4.3 * ux, y0 + 4.3 * uy, nom, ha="center", va="center", fontsize=8.5, color=GRIS)
    coins = [(0, 0), (3.75, 0), (3.75, 2.0), (0, 2.0), (0, 0)]
    ax.fill([ox + a * ux + b * vx for a, b in coins], [oy + a * uy + b * vy for a, b in coins],
            facecolor=FOND_ACCENT, edgecolor=BLEU, linewidth=1.3, alpha=0.6)
    ax.text(ox + 1.9 * ux + 1.5 * vx, oy + 1.9 * uy + 1.5 * vy, "bâtiment", ha="center", va="center", fontsize=9,
            rotation=18, color=BLEU)
    _fleche(ax, bx, by, ox, oy, couleur=ROUGE, pointille=True)
    ax.text(3.55, 1.62, "position", ha="center", fontsize=8.5, color=ROUGE)
    ax.plot([ox], [oy], marker="o", markersize=8, color=BLEU)
    ax.text(ox + 0.1, oy - 0.62, "Origine du projet :\naxes A et 1", ha="left", va="top", fontsize=8.5, color=BLEU)
    ax.plot([ox, ox], [oy, oy + 2.75], color=GRIS, linewidth=1, linestyle=":")
    ax.text(ox + 0.05, oy + 2.82, "nord géographique", ha="left", va="bottom", fontsize=8, color=GRIS)
    _fleche(ax, ox, oy, ox + 2.75 * vx, oy + 2.75 * vy, couleur=BLEU)
    ax.text(ox + 2.8 * vx - 0.05, oy + 2.8 * vy, "nord du projet", ha="right", va="bottom", fontsize=8.5, color=BLEU)
    ax.text(ox - 0.33, oy + 2.15, "angle", ha="center", fontsize=8.5, color=ROUGE)
    return _enregistrer(fig, chemin)


def m13_liens(chemin: Path) -> Path:
    """Cotraitant et sous-traitant : même rôle dans l'information, liens contractuels différents."""
    fig, ax = _figure(10, 4.4)
    _titre(ax, 0.2, 4.2, "Même rôle dans l'information, liens différents dans le contrat")
    for x0, titre in ((0.2, "Groupement de cotraitants"), (5.2, "Titulaire et sous-traitants")):
        ax.text(x0 + 2.3, 3.75, titre, ha="center", fontsize=9.5, fontweight="bold", color=BLEU)
        _boite(ax, x0 + 0.9, 2.85, 2.8, 0.65, "Maître d'ouvrage", fond=FOND_ACCENT, gras=True)
    ax.plot([5.0, 5.0], [0.3, 3.9], color="#D0D0D0", linewidth=1)
    for x, n in ((0.3, "Mandataire"), (2.6, "Cotraitant")):
        _boite(ax, x, 1.35, 2.0, 0.65, n, gras=n == "Mandataire")
        _fleche(ax, 2.5, 2.85, x + 1.0, 2.0)
    ax.text(2.5, 2.2, "marché", ha="center", fontsize=8.5, color=GRIS)
    _fleche(ax, 2.3, 1.67, 2.6, 1.67, couleur=BLEU, pointille=True, style="<|-|>")
    ax.text(2.45, 0.95, "le mandataire coordonne l'information", ha="center", fontsize=8.5, color=BLEU)
    _boite(ax, 6.5, 1.65, 2.0, 0.6, "Titulaire", gras=True)
    _fleche(ax, 7.5, 2.85, 7.5, 2.25)
    ax.text(7.6, 2.5, "marché", fontsize=8.5, color=GRIS)
    _boite(ax, 6.5, 0.35, 2.0, 0.6, "Sous-traitant")
    _fleche(ax, 7.5, 1.65, 7.5, 0.95)
    ax.text(7.6, 1.27, "sous-traité, avec les exigences", fontsize=8.5, color=GRIS, va="center")
    _fleche(ax, 6.1, 2.85, 6.5, 0.7, couleur=ROUGE, pointille=True, rayon=0.25, style="-")
    ax.text(5.25, 1.05, "aucun\ncontrat\ndirect", fontsize=8.5, color=ROUGE, va="center")
    return _enregistrer(fig, chemin)


# --- Schémas génériques -------------------------------------------------------------

def flux(chemin: Path, titre: str, noms: list[str], accents=(), par_ligne: int = 5,
         note: str = "", boucle: tuple[int, int, str] | None = None) -> Path:
    """Suite d'étapes reliées par des flèches, sur une ou plusieurs lignes."""
    lignes = (len(noms) + par_ligne - 1) // par_ligne
    l, h, pas_x, pas_y = 1.62, 0.95, 1.95, 1.55
    hauteur = 1.0 + lignes * pas_y + (0.7 if note or boucle else 0.2)
    largeur = max(10.0, 0.4 + min(par_ligne, len(noms)) * pas_x)
    fig, ax = _figure(largeur, hauteur)
    _titre(ax, 0.2, hauteur - 0.25, titre)
    positions = []
    for i, nom in enumerate(noms):
        ligne, col = divmod(i, par_ligne)
        x = 0.2 + col * pas_x
        y = hauteur - 0.95 - h - ligne * pas_y
        positions.append((x, y))
        _boite(ax, x, y, l, h, nom, fond=FOND_ACCENT if i in accents else "white", gras=i in accents, taille=8.6)
        if col:
            _fleche(ax, x - (pas_x - l), y + h / 2, x, y + h / 2)
        elif i:
            px, py = positions[i - 1]
            _fleche(ax, px + l / 2, py, x + l / 2, y + h)
    if boucle:
        de, vers, texte = boucle
        (x1, y1), (x2, y2) = positions[de], positions[vers]
        _fleche(ax, x1 + l / 2, y1, x2 + l / 2, y2, couleur=ROUGE, pointille=True, rayon=-0.45)
        ax.text((x1 + x2 + l) / 2, min(y1, y2) - 0.5, texte, ha="center", fontsize=8.5, color=ROUGE)
    if note:
        ax.text(largeur / 2, 0.2, note, ha="center", fontsize=8.5, color=BLEU)
    return _enregistrer(fig, chemin)


def pile(chemin: Path, titre: str, niveaux: list[tuple[str, str]], note: str = "") -> Path:
    """Empilement vertical : du plus général (haut) au plus particulier (bas)."""
    hauteur = 1.0 + len(niveaux) * 0.85 + (0.4 if note else 0)
    fig, ax = _figure(10, hauteur)
    _titre(ax, 0.2, hauteur - 0.25, titre)
    for i, (nom, detail) in enumerate(niveaux):
        y = hauteur - 1.25 - i * 0.85
        retrait = 0.25 * i
        _boite(ax, 0.4 + retrait, y, 3.4, 0.65, nom, fond=FOND_ACCENT if i == 0 else "white", gras=True, taille=8.8)
        ax.text(4.1 + retrait, y + 0.32, detail, va="center", fontsize=8.6, color=GRIS)
    if note:
        ax.text(0.4, 0.15, note, fontsize=8.5, color=BLEU)
    return _enregistrer(fig, chemin)


def rayons(chemin: Path, titre: str, centre: str, branches: list[str], note: str = "") -> Path:
    """Un objet au centre et ses informations dans des champs distincts autour."""
    import math
    fig, ax = _figure(10, 5.4)
    _titre(ax, 0.2, 5.2, titre)
    cx, cy = 5.0, 2.8
    _boite(ax, cx - 1.3, cy - 0.45, 2.6, 0.9, centre, fond=FOND_ACCENT, gras=True)
    n = len(branches)
    for i, b in enumerate(branches):
        angle = math.pi / 2 - i * 2 * math.pi / n
        bx, by = cx + 3.6 * math.cos(angle), cy + 1.85 * math.sin(angle)
        _boite(ax, bx - 1.25, by - 0.38, 2.5, 0.76, b, taille=8.4)
        _fleche(ax, cx + 1.3 * math.cos(angle), cy + 0.45 * math.sin(angle),
                bx - 1.25 * math.cos(angle) * 0.8, by - 0.38 * math.sin(angle), style="-")
    if note:
        ax.text(5.0, 0.1, note, ha="center", fontsize=8.5, color=BLEU)
    return _enregistrer(fig, chemin)


SPECS = {
    "m03_methode": lambda c: flux(c, "Une méthode d'entretien en cinq temps", [
        "1. Préparer\n(documents,\nacteurs)", "2. Entretien\nstratégique\n(direction)", "3. Ateliers\npar métier",
        "4. Consolider\nle registre", "5. Faire valider\npar le MOA"], accents=(4,),
        note="Livrable : registre décisions, informations, utilisateurs, jalons, critères"),
    "m04_entonnoir": lambda c: flux(c, "De l'objectif à l'exigence vérifiable", [
        "Objectif\nstratégique", "Décision", "Besoin\nd'information", "Exigence\n(10 attributs)",
        "Règle de\ncontrôle"], accents=(3,), note="Chaque étape réduit l'ambiguïté jusqu'à un critère mesurable"),
    "m05_usages": lambda c: flux(c, "Un usage BIM se décrit par sept questions", [
        "Objectif", "Acteurs", "Informations", "Livrables", "Formats", "Jalons", "Contrôles"],
        accents=(0,), par_ligne=4),
    "m06_loin": lambda c: rayons(c, "Le LOIN se définit pour un objectif, puis selon trois composantes", "Objet + usage\n+ jalon + acteur", [
        "Géométrie :\ndétail, dimension,\nlocalisation,\napparence, comportement", "Alphanumérique :\nidentification\net contenu", "Documentation :\nfiches, PV, notices,\ncertificats"],
        note="Le besoin change avec l'usage et le jalon : il n'existe pas de « LOIN 400 »"),
    "m07_champs": lambda c: rayons(c, "Quatre informations, quatre champs distincts", "Objet IFC\n(ex. IfcTransformer)", [
        "Classe et type IFC\n(IfcTransformer,\nVOLTAGE)", "Classification\n(ex. Uniclass\nPr_60_70_36_30)", "Code article BPU\n(propre au marché)", "Identifiant d'actif\nGMAO (propre au MOA)"],
        note="Ne jamais fusionner ces informations dans un même champ"),
    "m08_revit_ifc": lambda c: flux(c, "D'un paramètre Revit à une propriété IFC contrôlée", [
        "Dictionnaire\ndu MOA", "Paramètre\nRevit", "Table de\ncorrespondance\nà l'export", "Propriété IFC\n(Pset)", "Contrôle\nIDS"],
        accents=(0, 4)),
    "m09_redaction": lambda c: flux(c, "Rédiger un EIR : six passes successives", [
        "Cadre et\nobjectifs\n(ch. 1 à 6)", "Exigences\net LOIN\n(ch. 7 et 8)", "Données\n(ch. 9 et 10)", "Échanges\net CDE\n(ch. 11 à 13)",
        "Vérification\net réception\n(ch. 14 à 16)", "Exploitation\net annexes\n(ch. 17 et 18)"], accents=(1, 4), par_ligne=6),
    "m10_chaine_ids": lambda c: flux(c, "La place de l'IDS dans la chaîne des exigences", [
        "OIR, AIR,\nPIR", "EIR", "LOIN", "Dictionnaire\n(bSDD ou\nMOA)", "IDS\n(annexe\nde l'EIR)", "Contrôle\n(IfcTester,\nBonsai)", "Rapport\n+ BCF"],
        accents=(4,), par_ligne=7, note="La MVD fixe ce que le logiciel exporte ; l'IDS fixe ce que la livraison contient"),
    "m10_structure_ids": lambda c: pile(c, "Structure d'un fichier IDS 1.0", [
        ("ids", "le fichier : un ensemble de spécifications"), ("info", "en-tête du fichier, à côté des spécifications : titre, version, date"),
        ("specification", "une exigence de l'EIR, avec sa version IFC"), ("applicability", "à quels objets elle s'applique (facettes)"),
        ("requirements", "ce que ces objets doivent porter (facettes)"), ("facette", "entity, attribute, property, classification, material, partOf")]),
    "m11_chaine": lambda c: flux(c, "La chaîne de contrôle des livraisons IFC", [
        "EIR", "Matrice\nd'exigences", "LOIN", "IDS", "IFC livré", "Contrôle\nautomatique", "Rapport de\nconformité",
        "Correction", "Validation"], accents=(0, 8), par_ligne=5,
        note="Toute non-conformité renvoie à la correction puis à une nouvelle livraison IFC"),
    "m11_export_revit": lambda c: flux(c, "Partie A : de la maquette Revit au fichier IFC livré", [
        "Exportateur\nIFC à jour", "Classes IFC\n(catégories,\nExport As,\nDynamo)", "Étages, pièces\net zones", "Table de\ncorrespondance\ndes Psets",
        "Configuration\nd'export\nnommée", "Export depuis\nla vue\nIFC_EXPORT", "Diagnostic\n(script)", "Revue en\nvisionneuse\ngratuite", "Livraison CDE\n+ configuration\n+ table"],
        accents=(4, 8), par_ligne=5, boucle=(7, 1, "anomalie : corriger dans Revit et réexporter")),
    "m11_arbre": lambda c: pile(c, "L'arbre spatial attendu par la GMAO", [
        ("IfcProject", "Informations sur le projet"),
        ("IfcSite", "Un seul site ; adresse ; géoréférencement (IFC 4 et 4.3)"),
        ("IfcBuilding", "Nom du bâtiment (informations sur le projet)"),
        ("IfcBuildingStorey", "Niveaux cochés « Building Story » seulement"),
        ("IfcSpace", "Pièces placées et fermées : numéro = Name, nom = LongName"),
        ("Équipements", "Contenus dans l'étage ou l'espace, classe IFC juste"),
    ], note="Les IfcZone (ZoneName, ZoneName 2, ZoneName 3) regroupent des IfcSpace, en dehors de cette arborescence"),
    "m16_chaine_fm": lambda c: flux(c, "De la décision d'exploitation au classeur COBie contrôlé", [
        "Décisions\nd'exploitation\n(AIR)", "Informations\nnécessaires\n(GMAO)", "EIR + feuilles\nCOBie exigées", "Conception :\nlocaux, types,\ncomposants",
        "Travaux :\nfabricants,\nnuméros de\nsérie, dates", "Export Revit\n(extension\nCOBie)", "Contrôle\nfeuille par\nfeuille", "Import GMAO\n(AIM)"],
        accents=(2, 6), par_ligne=4, note="Chaque colonne du classeur doit servir une décision d'exploitation"),
    "m16_feuilles": lambda c: pile(c, "Les feuilles d'un classeur COBie 2.4 et leurs renvois", [
        ("Contact", "qui a créé chaque ligne (CreatedBy = Email)"),
        ("Facility", "une seule installation : projet, site, unités"),
        ("Floor", "les niveaux"),
        ("Space / Zone", "les locaux (FloorName) ; les zones regroupent des locaux (SpaceNames)"),
        ("Type", "les familles d'équipements : fabricant, modèle, garanties"),
        ("Component", "chaque équipement : TypeName, Space, n° de série, étiquette, code d'actif"),
        ("System", "les réseaux qui regroupent des composants (ComponentNames)"),
        ("Document / Attribute", "notices et caractéristiques rattachées à une ligne (SheetName, RowName)"),
    ], note="Feuilles exigées par le cours dans toute livraison : Contact, Facility, Floor, Space, Type, Component"),
    "m16_identifiants": lambda c: rayons(c, "Trois identifiants pour un même équipement", "Pompe P-01-A", [
        "GlobalId (ExtIdentifier)\n1xVdtSkOX1bBk1S_duns7V\nproduit par le logiciel", "Étiquette (TagNumber)\nP-01-A\nplaque sur l'équipement",
        "Identifiant d'actif\nCHU-B01-N00-PMP-0001\nregistre du MOA", "N° de série\nSN-48213\ndonné par le fabricant"],
        note="Exemple pédagogique : seul l'identifiant d'actif doit survivre à un remplacement de maquette"),
    "m17_etl": lambda c: flux(c, "La chaîne de données BIM : extraire, transformer, charger, visualiser", [
        "IFC livré\n(CDE)", "Extraire\n(IfcOpenShell,\nIfcFlow)", "Transformer\n(contrôler,\nnormaliser)", "Enrichir\n(registre\ndes actifs)",
        "Charger\n(CSV, Excel)", "Visualiser\n(Power BI)", "Décider\n(MOA,\nexploitant)"],
        accents=(2, 5), par_ligne=7, note="La maquette source est lue seule ; chaque sortie porte la version du script et la date"),
    "m17_modele_pbi": lambda c: rayons(c, "Le modèle de données du tableau de bord", "Elements\n(une ligne par élément)", [
        "Controles\nGlobalId → Elements\nun contrôle par ligne", "Locaux\nLocal → Elements.Local",
        "Registre des actifs\nGlobalId → Elements", "Info\nsource, version,\nrègles appliquées"],
        note="Un-à-plusieurs : Elements vers Controles, Locaux vers Elements ; un-à-un : Registre vers Elements"),
    "m17_gouvernance": lambda c: pile(c, "Six règles de gouvernance des scripts", [
        ("Dépôt versionné", "un script vit dans Git, jamais dans un courriel ou un poste isolé"),
        ("Règles en paramètres", "motifs, listes et seuils hors du code, reliés à une exigence"),
        ("Source en lecture seule", "on écrit une copie ; on journalise chaque modification"),
        ("Environnement figé", "versions des bibliothèques notées (requirements.txt)"),
        ("Tests et relecture", "jeu conforme et jeu fautif ; relecture par une 2e personne"),
        ("Traçabilité des sorties", "nom et version du script, source, date dans chaque sortie"),
    ], note="Un script non gouverné produit des chiffres que personne ne peut justifier"),
    "m12_plannerly": lambda c: flux(c, "Les quatre espaces de Plannerly utilisés dans l'atelier", [
        "Docs :\nrédiger l'EIR", "Scope :\nstructurer les\nexigences", "Verify :\ncontrôler\nles IFC", "File Manager :\nstocker les\nlivrables"], accents=(1,), par_ligne=4,
        note="Atelier rédigé d'après la documentation publique : non testé sur un compte"),
    "m13_hierarchie": lambda c: pile(c, "Où placer l'EIR dans les pièces du marché (exemple à valider juridiquement)", [
        ("Acte d'engagement", "engagement du titulaire"), ("CPS", "clauses particulières, renvoi explicite à l'EIR"),
        ("Annexe EIR", "exigences, LOIN, critères d'acceptation"), ("Annexes techniques", "dictionnaire, IDS, gabarits"),
        ("BEP du titulaire", "réponse, contractualisée après acceptation")],
        note="L'ordre de priorité réel est fixé par le marché et la réglementation applicable"),
    "m14_actif": lambda c: flux(c, "Cas B : d'un équipement installé à un actif en GMAO", [
        "Transformateur\nposé", "Objet IFC\ntypé", "Propriétés\ncontrôlées\npar IDS", "Identifiant\nd'actif", "Fiche GMAO\ncréée"], accents=(4,)),
    "m15_parcours": lambda c: flux(c, "Le parcours d'évaluation", [
        "Exercice\nguidé", "Exercice\nintermédiaire", "Exercice\navancé", "Projet final\nautonome", "Examen\nthéorique", "Examen\npratique"],
        accents=(3,), par_ligne=6),
}


SCHEMAS = {
    "m01_deux_approches": m01_deux_approches,
    "m01_chaine": m01_chaine,
    "m01_place_contrat": m01_place_contrat,
    "m02_cascade": m02_cascade,
    "m02_parties": m02_parties,
    "m02_processus": m02_processus,
    "m02_cde": m02_cde,
    "m02_equipes": m02_equipes,
    "m02_recul": m02_recul,
    "m02_mise_en_place_cde": m02_mise_en_place_cde,
    "m04_fil": m04_fil,
    "m09_questions": m09_questions,
    "m09_reperes": m09_reperes,
    "m13_liens": m13_liens,
}


def produire(nom: str, dossier: Path) -> Path:
    chemin = dossier / f"{nom}.png"
    if nom in SPECS:
        return SPECS[nom](chemin)
    return SCHEMAS[nom](chemin)
