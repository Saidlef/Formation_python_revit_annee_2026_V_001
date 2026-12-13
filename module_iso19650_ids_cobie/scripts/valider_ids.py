"""Valide un fichier IFC contre un fichier IDS et produit des rapports.

Rapports produits dans le dossier de sortie :
- rapport_ids.html  : rapport lisible (à joindre au dépôt dans le CDE) ;
- rapport_ids.json  : rapport complet, exploitable par un autre script ;
- rapport_ids.csv   : une ligne par élément en échec (à ouvrir dans Excel).

Utilisation :
    python scripts/valider_ids.py
    python scripts/valider_ids.py --ifc mon_modele.ifc --ids mes_exigences.ids --sortie rapports/

Code de retour : 0 si toutes les exigences sont respectées, 1 sinon
(pratique pour bloquer un dépôt automatique dans le CDE).
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

import ifcopenshell
from ifctester import ids, reporter

DOSSIER_MODULE = Path(__file__).resolve().parent.parent
IFC_PAR_DEFAUT = DOSSIER_MODULE / "exemples" / "batiment_exemple.ifc"
IDS_PAR_DEFAUT = DOSSIER_MODULE / "exemples" / "exigences_exemple.ids"
SORTIE_PAR_DEFAUT = DOSSIER_MODULE / "sorties"


def charger_ids(chemin: Path) -> ids.Ids:
    """Ouvre l'IDS. On tente d'abord une validation contre le schéma XSD officiel."""
    try:
        return ids.open(str(chemin), validate=True)
    except Exception as erreur:  # schéma injoignable hors ligne, ou IDS mal formé
        print(f"[!] Validation XSD de l'IDS impossible ou en échec : {erreur}")
        print("    On continue sans validation du schéma.")
        return ids.open(str(chemin), validate=False)


def lignes_echecs(resultats: dict) -> list[dict]:
    """Aplatis le rapport JSON d'ifctester en une liste d'échecs (une ligne par élément)."""
    lignes = []
    for spec in resultats["specifications"]:
        for exigence in spec["requirements"]:
            for echec in exigence.get("failed_entities", []):
                lignes.append(
                    {
                        "exigence": spec["name"],
                        "critere": exigence["description"],
                        "classe_ifc": echec.get("class", ""),
                        "nom": echec.get("name") or "",
                        "global_id": echec.get("global_id", ""),
                        "raison": echec.get("reason", ""),
                    }
                )
    return lignes


def afficher_synthese(resultats: dict) -> None:
    print()
    print("=" * 72)
    print(f"Rapport IDS : {resultats['title']}")
    print("=" * 72)
    for spec in resultats["specifications"]:
        statut = "OK   " if spec["status"] else "ECHEC"
        total = spec["total_checks"]
        reussis = spec["total_checks_pass"]
        print(f"[{statut}] {spec['name']:<45} {reussis}/{total} contrôles réussis")
        if not spec["status"]:
            for exigence in spec["requirements"]:
                for echec in exigence.get("failed_entities", []):
                    nom = echec.get("name") or "(sans nom)"
                    print(f"         - {echec.get('class')} {nom} : {echec.get('reason')}")
    print("-" * 72)
    nb_ok = resultats["total_specifications_pass"]
    nb_total = resultats["total_specifications"]
    print(f"Exigences respectées : {nb_ok}/{nb_total}  ({resultats['percent_specifications_pass']} %)")
    print("Statut global :", "CONFORME" if resultats["status"] else "NON CONFORME")


def valider(chemin_ifc: Path, chemin_ids: Path, dossier_sortie: Path) -> bool:
    modele = ifcopenshell.open(str(chemin_ifc))
    exigences = charger_ids(chemin_ids)
    exigences.validate(modele)

    dossier_sortie.mkdir(parents=True, exist_ok=True)

    # Rapport JSON (sert aussi de source pour la synthèse et le CSV)
    rapport_json = reporter.Json(exigences)
    rapport_json.report()
    resultats = rapport_json.to_string()
    resultats = json.loads(resultats) if isinstance(resultats, str) else resultats
    (dossier_sortie / "rapport_ids.json").write_text(
        json.dumps(resultats, indent=2, ensure_ascii=False, default=str), encoding="utf-8"
    )

    # Rapport HTML
    rapport_html = reporter.Html(exigences)
    rapport_html.report()
    rapport_html.to_file(str(dossier_sortie / "rapport_ids.html"))

    # Liste des échecs en CSV (séparateur ; pour Excel en français)
    lignes = lignes_echecs(resultats)
    with open(dossier_sortie / "rapport_ids.csv", "w", newline="", encoding="utf-8-sig") as f:
        champs = ["exigence", "critere", "classe_ifc", "nom", "global_id", "raison"]
        ecrivain = csv.DictWriter(f, fieldnames=champs, delimiter=";")
        ecrivain.writeheader()
        ecrivain.writerows(lignes)

    afficher_synthese(resultats)
    print(f"\nRapports écrits dans : {dossier_sortie}")
    return bool(resultats["status"])


def main() -> None:
    parser = argparse.ArgumentParser(description="Valide un IFC contre un IDS.")
    parser.add_argument("--ifc", type=Path, default=IFC_PAR_DEFAUT, help="Fichier IFC à contrôler")
    parser.add_argument("--ids", type=Path, default=IDS_PAR_DEFAUT, help="Fichier IDS des exigences")
    parser.add_argument("--sortie", type=Path, default=SORTIE_PAR_DEFAUT, help="Dossier des rapports")
    args = parser.parse_args()

    for chemin in (args.ifc, args.ids):
        if not chemin.exists():
            sys.exit(f"Fichier introuvable : {chemin}")

    conforme = valider(args.ifc, args.ids, args.sortie)
    sys.exit(0 if conforme else 1)


if __name__ == "__main__":
    main()
