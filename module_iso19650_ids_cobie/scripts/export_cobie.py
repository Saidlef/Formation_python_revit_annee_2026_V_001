"""Export COBie simplifié d'un fichier IFC (onglets Facility, Floor, Space, Type, Component).

COBie (Construction Operations Building information exchange) est le format
tabulaire qui transmet à l'exploitant les données utiles à la GMAO : espaces,
types d'équipements, équipements installés, fabricants, numéros de série...

Ce script est PÉDAGOGIQUE : il remplit les colonnes principales de chaque
onglet, pas les 19 onglets de la norme complète. Pour un livrable officiel,
utiliser un outil dédié (ex. IfcCOBie de BlenderBIM / Bonsai, ou le plug-in
COBie Extension pour Revit).

Utilisation :
    python scripts/export_cobie.py
    python scripts/export_cobie.py --ifc mon_modele.ifc --sortie sorties/ --format csv

Sorties :
- cobie.xlsx (un onglet par feuille COBie) si openpyxl est installé ;
- sinon (ou avec --format csv) un fichier CSV par onglet : cobie_Facility.csv...
"""

from __future__ import annotations

import argparse
import csv
from datetime import datetime, timezone
from pathlib import Path

import ifcopenshell
import ifcopenshell.util.element as util_element

DOSSIER_MODULE = Path(__file__).resolve().parent.parent
IFC_PAR_DEFAUT = DOSSIER_MODULE / "exemples" / "batiment_exemple.ifc"
SORTIE_PAR_DEFAUT = DOSSIER_MODULE / "sorties"

AUTEUR = "formation@exemple.fr"  # COBie demande l'e-mail du créateur (CreatedBy)

# Classes IFC considérées comme des "Components" COBie (éléments à maintenir).
# Murs et dalles n'en font pas partie : on ne les maintient pas en GMAO.
CLASSES_COMPOSANTS = (
    "IfcDoor",
    "IfcWindow",
    "IfcFlowTerminal",
    "IfcAirTerminal",
    "IfcUnitaryEquipment",
    "IfcPump",
    "IfcBoiler",
    "IfcSanitaryTerminal",
    "IfcLightFixture",
)


def maintenant() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S")


def propriete(element, nom_pset: str, nom_prop: str, defaut: str = "n/a"):
    """Lit une propriété ; get_psets fusionne les Psets du type et de l'occurrence."""
    valeur = util_element.get_psets(element).get(nom_pset, {}).get(nom_prop)
    return defaut if valeur in (None, "") else valeur


def onglet_facility(modele) -> list[dict]:
    projet = modele.by_type("IfcProject")[0]
    site = (modele.by_type("IfcSite") or [None])[0]
    lignes = []
    for batiment in modele.by_type("IfcBuilding"):
        lignes.append(
            {
                "Name": batiment.Name,
                "CreatedBy": AUTEUR,
                "CreatedOn": maintenant(),
                "Category": "n/a",
                "ProjectName": projet.Name,
                "SiteName": site.Name if site else "n/a",
                "LinearUnits": "meters",
                "AreaUnits": "square meters",
                "Phase": projet.Phase or "n/a",
                "ExtSystem": "IfcOpenShell",
                "ExtObject": batiment.is_a(),
                "ExtIdentifier": batiment.GlobalId,
            }
        )
    return lignes


def onglet_floor(modele) -> list[dict]:
    return [
        {
            "Name": niveau.Name,
            "CreatedBy": AUTEUR,
            "CreatedOn": maintenant(),
            "Category": "Floor",
            "ExtSystem": "IfcOpenShell",
            "ExtObject": niveau.is_a(),
            "ExtIdentifier": niveau.GlobalId,
            "Elevation": niveau.Elevation if niveau.Elevation is not None else "n/a",
        }
        for niveau in sorted(modele.by_type("IfcBuildingStorey"), key=lambda n: n.Elevation or 0)
    ]


def onglet_space(modele) -> list[dict]:
    lignes = []
    for espace in modele.by_type("IfcSpace"):
        niveau = util_element.get_aggregate(espace)
        lignes.append(
            {
                "Name": espace.Name,
                "CreatedBy": AUTEUR,
                "CreatedOn": maintenant(),
                "Category": "n/a",
                "FloorName": niveau.Name if niveau else "n/a",
                "Description": espace.LongName or "n/a",
                "ExtSystem": "IfcOpenShell",
                "ExtObject": espace.is_a(),
                "ExtIdentifier": espace.GlobalId,
                "RoomTag": propriete(espace, "Pset_SpaceCommon", "Reference"),
                "NetArea": propriete(espace, "Pset_SpaceCommon", "NetPlannedArea"),
            }
        )
    return lignes


def composants(modele) -> list:
    vus, resultat = set(), []
    for classe in CLASSES_COMPOSANTS:
        try:
            elements = modele.by_type(classe)
        except RuntimeError:  # classe absente du schéma (ex. IfcAirTerminal en IFC2X3)
            continue
        for element in elements:
            if element.id() not in vus:
                vus.add(element.id())
                resultat.append(element)
    return resultat


def onglet_type(modele) -> list[dict]:
    types = {}
    for element in composants(modele):
        type_ifc = util_element.get_type(element)
        if type_ifc is not None:
            types[type_ifc.id()] = type_ifc
    return [
        {
            "Name": type_ifc.Name,
            "CreatedBy": AUTEUR,
            "CreatedOn": maintenant(),
            "Category": getattr(type_ifc, "PredefinedType", None) or "n/a",
            "Description": type_ifc.Description or type_ifc.Name,
            "AssetType": "Fixed",
            "Manufacturer": propriete(type_ifc, "Pset_ManufacturerTypeInformation", "Manufacturer"),
            "ModelNumber": propriete(type_ifc, "Pset_ManufacturerTypeInformation", "ModelReference"),
            "ExtSystem": "IfcOpenShell",
            "ExtObject": type_ifc.is_a(),
            "ExtIdentifier": type_ifc.GlobalId,
        }
        for type_ifc in types.values()
    ]


def onglet_component(modele) -> list[dict]:
    lignes = []
    for element in composants(modele):
        type_ifc = util_element.get_type(element)
        conteneur = util_element.get_container(element)
        lignes.append(
            {
                "Name": element.Name,
                "CreatedBy": AUTEUR,
                "CreatedOn": maintenant(),
                "TypeName": type_ifc.Name if type_ifc else "n/a",
                # COBie attend l'espace ; ici les éléments sont rangés par niveau.
                "Space": conteneur.Name if conteneur else "n/a",
                "Description": element.Description or element.Name,
                "ExtSystem": "IfcOpenShell",
                "ExtObject": element.is_a(),
                "ExtIdentifier": element.GlobalId,
                "SerialNumber": propriete(element, "Pset_ManufacturerOccurrence", "SerialNumber"),
                "TagNumber": element.Tag or element.Name,
            }
        )
    return lignes


def ecrire_xlsx(onglets: dict[str, list[dict]], chemin: Path) -> None:
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill

    classeur = Workbook()
    classeur.remove(classeur.active)
    entete = PatternFill("solid", fgColor="FFFF99")  # jaune = colonne obligatoire en COBie
    for nom, lignes in onglets.items():
        feuille = classeur.create_sheet(nom)
        if not lignes:
            continue
        colonnes = list(lignes[0].keys())
        feuille.append(colonnes)
        for cellule in feuille[1]:
            cellule.font = Font(bold=True)
            cellule.fill = entete
        for ligne in lignes:
            feuille.append([str(ligne[c]) if not isinstance(ligne[c], (int, float)) else ligne[c] for c in colonnes])
        for i, colonne in enumerate(colonnes, start=1):
            largeur = max(len(str(colonne)), *(len(str(l[colonne])) for l in lignes)) + 2
            feuille.column_dimensions[feuille.cell(1, i).column_letter].width = min(largeur, 45)
    classeur.save(chemin)


def ecrire_csv(onglets: dict[str, list[dict]], dossier: Path) -> list[Path]:
    fichiers = []
    for nom, lignes in onglets.items():
        chemin = dossier / f"cobie_{nom}.csv"
        with open(chemin, "w", newline="", encoding="utf-8-sig") as f:
            if lignes:
                ecrivain = csv.DictWriter(f, fieldnames=list(lignes[0].keys()), delimiter=";")
                ecrivain.writeheader()
                ecrivain.writerows(lignes)
        fichiers.append(chemin)
    return fichiers


def exporter(chemin_ifc: Path, dossier_sortie: Path, format_sortie: str = "auto") -> list[Path]:
    modele = ifcopenshell.open(str(chemin_ifc))
    onglets = {
        "Facility": onglet_facility(modele),
        "Floor": onglet_floor(modele),
        "Space": onglet_space(modele),
        "Type": onglet_type(modele),
        "Component": onglet_component(modele),
    }
    dossier_sortie.mkdir(parents=True, exist_ok=True)

    for nom, lignes in onglets.items():
        print(f"  {nom:<10} {len(lignes)} ligne(s)")

    if format_sortie in ("auto", "xlsx"):
        try:
            chemin = dossier_sortie / "cobie.xlsx"
            ecrire_xlsx(onglets, chemin)
            return [chemin]
        except ImportError:
            if format_sortie == "xlsx":
                raise
            print("  openpyxl absent : export en CSV.")
    return ecrire_csv(onglets, dossier_sortie)


def main() -> None:
    parser = argparse.ArgumentParser(description="Export COBie simplifié depuis un IFC.")
    parser.add_argument("--ifc", type=Path, default=IFC_PAR_DEFAUT, help="Fichier IFC source")
    parser.add_argument("--sortie", type=Path, default=SORTIE_PAR_DEFAUT, help="Dossier de sortie")
    parser.add_argument("--format", choices=("auto", "xlsx", "csv"), default="auto")
    args = parser.parse_args()

    print(f"Export COBie de : {args.ifc}")
    fichiers = exporter(args.ifc, args.sortie, args.format)
    for fichier in fichiers:
        print(f"Écrit : {fichier}")


if __name__ == "__main__":
    main()
