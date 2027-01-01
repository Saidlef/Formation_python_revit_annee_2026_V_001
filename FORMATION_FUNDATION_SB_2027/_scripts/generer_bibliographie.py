"""Génère 06_REFERENCES/Bibliographie_et_sources.docx depuis les fichiers YAML.

Sources : _sources/references.yaml et _sources/glossaire.yaml.
"""

from collections import Counter
from pathlib import Path

import yaml

from docx_commun import DocumentCours

RACINE = Path(__file__).resolve().parent.parent

def _serie_19650(r: dict) -> bool:
    return "19650" in r["id"]


FAMILLES = [
    ("Normes de la série ISO 19650 et projets de révision", _serie_19650),
    ("Autres normes ISO et BSI utilisées", lambda r: r["nature"] == "norme"),
    ("Standards buildingSMART", lambda r: r["nature"] == "standard_buildingsmart"),
    ("Guides et exemples publics", lambda r: r["nature"] in ("guide", "exemple")),
    ("Articles de recherche", lambda r: r["nature"] == "article"),
    ("Systèmes de classification", lambda r: r["nature"] == "classification"),
    ("Cadre réglementaire (Maroc et Union européenne)", lambda r: r["nature"] == "reglementaire"),
    ("Outils de contrôle et de gestion des exigences", lambda r: r["nature"] == "outil"),
]

LIBELLES_VERIFICATION = {
    "verifie": "Vérifié",
    "partiel": "Partiel",
    "non_verifie": "Non vérifié",
}

LIBELLES_PORTEE = {
    "normatif": "Normatif",
    "recommandation": "Recommandation",
    "information": "Information",
    "reglementaire": "Réglementaire",
}


def charger(nom: str) -> dict:
    return yaml.safe_load((RACINE / "_sources" / nom).read_text(encoding="utf-8"))


def repartir_par_famille(references: list[dict]) -> list[tuple[str, list[dict]]]:
    """Range chaque référence dans une seule famille, dans l'ordre de FAMILLES."""
    restantes = list(references)
    resultat = []
    for titre, appartient in FAMILLES:
        choisies = [r for r in restantes if appartient(r)]
        restantes = [r for r in restantes if r not in choisies]
        resultat.append((titre, choisies))
    if restantes:
        raise ValueError(f"Références sans famille : {[r['id'] for r in restantes]}")
    return resultat


def generer(sortie: Path | None = None) -> Path:
    references = charger("references.yaml")["references"]
    termes = charger("glossaire.yaml")["termes"]
    date_consultation = max(str(r["date_consultation"]) for r in references)

    doc = DocumentCours(
        "Bibliographie et sources",
        "Référentiel des sources officielles du cours EIR",
        f"1.1 — sources consultées le {date_consultation}",
    )
    doc.page_de_garde()
    doc.table_des_matieres()

    # 1. Méthode
    doc.titre_numerote("Objet et méthode de vérification", 1)
    doc.paragraphe(
        "Ce document recense les références utilisées dans le cours, avec leur édition, leur statut "
        "constaté, leur portée et la page officielle consultée. Il sert de référentiel unique : un module "
        "ne cite une norme, un standard ou un texte réglementaire que s'il figure ici."
    )
    doc.paragraphe("Chaque référence porte l'un des trois niveaux de vérification suivants :")
    doc.puce("**Vérifié** : la page officielle de l'éditeur a été ouverte et confirme l'édition et le statut.")
    doc.puce("**Partiel** : seule une partie a pu être confirmée, ou la source est secondaire (presse spécialisée).")
    doc.puce("**Non vérifié** : la référence est pressentie ; elle doit être contrôlée avant le module qui l'utilise.")
    doc.encadre(
        "Norme",
        "Les textes ISO sont payants et protégés. Le cours cite leurs références et leurs sections, "
        "sans en reproduire le texte. Une clause n'est citée que si elle a été lue dans le texte officiel.",
    )

    # 2. Synthèse
    doc.titre_numerote("Synthèse des vérifications", 1)
    compte = Counter(r["verification"] for r in references)
    doc.paragraphe(
        f"{len(references)} références recensées : {compte['verifie']} vérifiées, "
        f"{compte['partiel']} partiellement vérifiées, {compte['non_verifie']} non vérifiées."
    )
    doc.titre_numerote("Corrections par rapport au programme de l'étape 1", 2)
    doc.puce("**ISO 23387** : l'édition en vigueur est l'ISO 23387:2025 ; l'édition 2020 est retirée.")
    doc.puce("**BS 1192-4:2014 (COBie)** : norme retirée le 16 septembre 2022. COBie reste présenté comme "
             "format d'échange encore utilisé, sans norme britannique en vigueur.")
    doc.puce("**ISO 19650-1 et -2** : révision en cours (ISO/DIS, stade 40.93 au 18 août 2026). L'ISO/DIS 19650-2 "
             "absorbera l'ISO 19650-3:2020. Le cours reste fondé sur les éditions en vigueur.")
    doc.puce("**UK BIM Framework** : le site ukbimframework.org redirige désormais vers imiframework.org (BSI et nima).")
    doc.puce("**Décret marocain des marchés publics** : décret n° 2-22-431 du 8 mars 2023, en vigueur depuis le "
             "1er septembre 2023.")

    # 3. Références par famille
    doc.titre_numerote("Références par famille", 1)
    for titre, refs in repartir_par_famille(references):
        if not refs:
            continue
        doc.titre_numerote(titre, 2)
        doc.tableau(
            ["Référence", "Édition", "Statut constaté", "Portée", "Vérif."],
            [[r["reference"], r["edition"], r["statut"], LIBELLES_PORTEE[r["portee"]],
              LIBELLES_VERIFICATION[r["verification"]]] for r in refs],
            largeurs_cm=[3.6, 3.6, 4.5, 2.7, 2.2],
        )

    # 4. Fiches détaillées
    doc.titre_numerote("Fiches détaillées", 1)
    for r in references:
        doc.titre_numerote(f"[{r['id']}] {r['reference']}", 2)
        doc.paragraphe(f"**Titre** : {r['titre']}")
        doc.paragraphe(f"**Éditeur** : {r['editeur']}")
        doc.paragraphe(f"**Modules concernés** : {', '.join(str(m) for m in r['modules'])}")
        doc.paragraphe(f"**Page consultée** : {r['url']} (consultée le {r['date_consultation']})")
        if r.get("note"):
            doc.paragraphe(f"**Constat** : {r['note']}")

    # 5. Points non vérifiés
    doc.titre_numerote("Points restant à vérifier", 1)
    doc.paragraphe("Ces points seront levés avant la rédaction du module indiqué.")
    a_verifier = [r for r in references if r["verification"] != "verifie"]
    doc.tableau(
        ["Référence", "À faire", "Avant le module"],
        [[r["reference"], r["note"] or "Confirmer édition et statut", str(min(r["modules"]))] for r in a_verifier],
        largeurs_cm=[4.5, 9.6, 2.5],
    )

    # 6. Glossaire
    doc.titre_numerote("Glossaire français / anglais", 1)
    doc.paragraphe("Les explications ci-dessous sont pédagogiques ; les définitions normatives sont citées par "
                   "leur référence dans les modules.")
    doc.tableau(
        ["Sigle", "Terme anglais", "Terme français", "Explication"],
        [[t["sigle"], t["anglais"], t["francais"], t["explication"]] for t in termes],
        largeurs_cm=[1.6, 4.0, 4.0, 7.0],
    )

    return doc.enregistrer(sortie or RACINE / "06_REFERENCES" / "Bibliographie_et_sources.docx")


if __name__ == "__main__":
    from sommaire import remplir  # LibreOffice requis
    print(remplir(generer()))
