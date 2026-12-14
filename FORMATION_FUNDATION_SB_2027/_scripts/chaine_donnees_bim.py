"""Chaîne de données BIM du module 17 : extraire, transformer (contrôler), charger, enrichir.

Usage :
    python chaine_donnees_bim.py inventaire maquette.ifc dossier_sortie
    python chaine_donnees_bim.py enrichir maquette.ifc registre.csv maquette_enrichie.ifc

« inventaire » lit la maquette, contrôle chaque élément avec les règles de REGLES et écrit les tables
destinées à Power BI : Elements.csv, Locaux.csv, Controles.csv et Tableau_de_bord.xlsx (une feuille
par table). Le code de sortie vaut 1 si au moins un contrôle est en échec.

« enrichir » complète la maquette à partir du registre des actifs du maître d'ouvrage (CSV avec les
colonnes GlobalId ; AssetIdentifier ; Criticite) et écrit une nouvelle maquette plus un journal des
modifications. La maquette source n'est jamais modifiée.

Règles de gouvernance appliquées (module 17) : les règles métier sont des paramètres (REGLES), pas du
code ; la source est lue seule ; chaque modification est journalisée ; les sorties portent la version
du script ; le script est testé (_tests/test_chaine_donnees.py).

Les valeurs des règles sont des exemples pédagogiques du CHU fictif.
"""

from __future__ import annotations

import csv
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import ifcopenshell
import ifcopenshell.api.pset
import ifcopenshell.util.element as util_element
from openpyxl import Workbook

VERSION = "1.0.0"

# Règles métier : un paramètre par exigence, avec l'identifiant de l'exigence qu'il contrôle.
REGLES = {
    "classes_interdites": {"exigence": "EX-GEN-001", "classes": ["IfcBuildingElementProxy"]},
    "code_actif": {"exigence": "EX-GMAO-002", "classes": ["IfcElectricGenerator", "IfcUnitaryEquipment",
                                                          "IfcTransportElement", "IfcPump"],
                   "pset": "Pset_ConstructionOccurence", "propriete": "AssetIdentifier",
                   "motif": r"CHU-[A-Z]{2,3}-[0-9]{3}"},
    "numero_serie": {"exigence": "EX-GMAO-003", "classes": ["IfcElectricGenerator", "IfcUnitaryEquipment",
                                                            "IfcTransportElement", "IfcPump"],
                     "pset": "Pset_ManufacturerOccurrence", "propriete": "SerialNumber"},
    "coupe_feu": {"exigence": "EX-ARC-001", "classes": ["IfcDoor"], "pset": "Pset_DoorCommon",
                  "propriete": "FireRating", "valeurs": ["EI 30", "EI 60", "EI 90", "EI 120"]},
}

COLONNES_ELEMENTS = ["GlobalId", "Classe", "TypePredefini", "Nom", "Niveau", "Local", "Systeme",
                     "CodeActif", "NumeroSerie", "Fabricant", "DateInstallation", "DegreCoupeFeu"]


def _valeur(psets: dict, pset: str, propriete: str):
    return psets.get(pset, {}).get(propriete)


def extraire(modele: ifcopenshell.file) -> tuple[list[dict], list[dict]]:
    """Extraire : une ligne par élément physique et une ligne par local."""
    elements = []
    for e in modele.by_type("IfcElement"):
        if e.is_a("IfcOpeningElement") or e.is_a("IfcFeatureElement"):
            continue
        psets = util_element.get_psets(e)
        conteneur = util_element.get_container(e)
        niveau = conteneur
        while niveau is not None and not niveau.is_a("IfcBuildingStorey"):
            niveau = util_element.get_aggregate(niveau)
        systemes = [s.Name for r in getattr(e, "HasAssignments", []) or []
                    if r.is_a("IfcRelAssignsToGroup") and r.RelatingGroup.is_a("IfcSystem")
                    for s in [r.RelatingGroup]]
        elements.append({
            "GlobalId": e.GlobalId, "Classe": e.is_a(), "TypePredefini": getattr(e, "PredefinedType", None) or "",
            "Nom": e.Name or "", "Niveau": niveau.Name if niveau else "",
            "Local": conteneur.Name if conteneur is not None and conteneur.is_a("IfcSpace") else "",
            "Systeme": ", ".join(systemes),
            "CodeActif": _valeur(psets, "Pset_ConstructionOccurence", "AssetIdentifier") or "",
            "NumeroSerie": _valeur(psets, "Pset_ManufacturerOccurrence", "SerialNumber") or "",
            "Fabricant": _valeur(psets, "Pset_ManufacturerTypeInformation", "Manufacturer") or "",
            "DateInstallation": _valeur(psets, "Pset_ConstructionOccurence", "InstallationDate") or "",
            "DegreCoupeFeu": _valeur(psets, "Pset_DoorCommon", "FireRating") or "",
        })
    locaux = [{"GlobalId": s.GlobalId, "Local": s.Name or "", "NomLong": s.LongName or "",
               "Niveau": (util_element.get_aggregate(s).Name if util_element.get_aggregate(s) else "")}
              for s in modele.by_type("IfcSpace")]
    return sorted(elements, key=lambda l: (l["Classe"], l["Nom"])), sorted(locaux, key=lambda l: l["Local"])


def controler(modele: ifcopenshell.file, regles: dict = REGLES) -> list[dict]:
    """Transformer : appliquer chaque règle à chaque élément concerné ; une ligne par contrôle."""
    resultats = []

    def noter(e, nom_regle, ok, detail):
        resultats.append({"GlobalId": e.GlobalId, "Nom": e.Name or "", "Classe": e.is_a(),
                          "Exigence": regles[nom_regle]["exigence"], "Regle": nom_regle,
                          "Statut": "conforme" if ok else "non conforme", "Detail": detail})

    for e in modele.by_type("IfcElement"):
        if e.is_a("IfcOpeningElement") or e.is_a("IfcFeatureElement"):
            continue
        psets = util_element.get_psets(e)
        r = regles["classes_interdites"]
        if e.is_a() in r["classes"]:
            noter(e, "classes_interdites", False, f"classe {e.is_a()} interdite à la livraison")
        for nom in ("code_actif", "numero_serie", "coupe_feu"):
            r = regles[nom]
            if e.is_a() not in r["classes"]:
                continue
            valeur = _valeur(psets, r["pset"], r["propriete"])
            champ = f"{r['pset']}.{r['propriete']}"
            if valeur in (None, ""):
                noter(e, nom, False, f"{champ} absent")
            elif "motif" in r and not re.fullmatch(r["motif"], str(valeur)):
                noter(e, nom, False, f"{champ} = « {valeur} » ne suit pas le motif {r['motif']}")
            elif "valeurs" in r and valeur not in r["valeurs"]:
                noter(e, nom, False, f"{champ} = « {valeur} » hors liste {', '.join(r['valeurs'])}")
            else:
                noter(e, nom, True, f"{champ} = « {valeur} »")
    return sorted(resultats, key=lambda l: (l["Statut"] == "conforme", l["Exigence"], l["Nom"]))


def _ecrire_csv(lignes: list[dict], chemin: Path, colonnes: list[str]) -> None:
    with open(chemin, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=colonnes, delimiter=";")
        w.writeheader()
        w.writerows(lignes)


def charger(elements: list[dict], locaux: list[dict], controles: list[dict], dossier: Path,
            source: str) -> dict[str, Path]:
    """Charger : tables CSV et classeur Excel pour Power BI, avec une feuille d'information."""
    dossier.mkdir(parents=True, exist_ok=True)
    tables = {
        "Elements": (elements, COLONNES_ELEMENTS),
        "Locaux": (locaux, ["GlobalId", "Local", "NomLong", "Niveau"]),
        "Controles": (controles, ["GlobalId", "Nom", "Classe", "Exigence", "Regle", "Statut", "Detail"]),
    }
    sorties = {}
    classeur = Workbook()
    info = classeur.active
    info.title = "Info"
    for ligne in (["Source", source], ["Script", f"chaine_donnees_bim.py {VERSION}"],
                  ["Règles", ", ".join(f"{k} ({v['exigence']})" for k, v in REGLES.items())],
                  ["Avertissement", "Exemple pédagogique : CHU fictif"]):
        info.append(ligne)
    for nom, (lignes, colonnes) in tables.items():
        sorties[nom] = dossier / f"{nom}.csv"
        _ecrire_csv(lignes, sorties[nom], colonnes)
        ws = classeur.create_sheet(nom)
        ws.append(colonnes)
        for l in lignes:
            ws.append([l.get(c, "") for c in colonnes])
    sorties["Tableau_de_bord"] = dossier / "Tableau_de_bord.xlsx"
    classeur.save(sorties["Tableau_de_bord"])
    return sorties


def lire_registre(chemin: Path) -> dict[str, dict]:
    with open(chemin, encoding="utf-8-sig", newline="") as f:
        return {l["GlobalId"]: l for l in csv.DictReader(f, delimiter=";")}


def enrichir(source: Path, registre: Path, sortie: Path, journal: Path | None = None) -> list[dict]:
    """Enrichir : écrire le code d'actif et la criticité du registre dans une copie de la maquette."""
    if Path(source).resolve() == Path(sortie).resolve():
        raise ValueError("la maquette source n'est jamais écrasée : choisir un autre fichier de sortie")
    modele = ifcopenshell.open(source)
    lignes_registre = lire_registre(registre)
    modifications = []
    for gid, ligne in lignes_registre.items():
        try:
            element = modele.by_guid(gid)
        except RuntimeError:
            modifications.append({"GlobalId": gid, "Nom": "", "Champ": "", "Avant": "", "Apres": "",
                                  "Statut": "ignoré : GlobalId absent de la maquette"})
            continue
        psets = util_element.get_psets(element)
        for pset, prop, nouvelle in (("Pset_ConstructionOccurence", "AssetIdentifier", ligne.get("AssetIdentifier")),
                                     ("MOA_Exploitation", "Criticite", ligne.get("Criticite"))):
            if not nouvelle:
                continue
            ancienne = _valeur(psets, pset, prop)
            if ancienne == nouvelle:
                continue
            existant = psets.get(pset)
            jeu = modele.by_id(existant["id"]) if existant else ifcopenshell.api.pset.add_pset(
                modele, product=element, name=pset)
            ifcopenshell.api.pset.edit_pset(modele, pset=jeu, properties={prop: nouvelle})
            modifications.append({"GlobalId": gid, "Nom": element.Name or "", "Champ": f"{pset}.{prop}",
                                  "Avant": ancienne or "", "Apres": nouvelle, "Statut": "modifié"})
    modele.write(str(sortie))
    if journal:
        horodatage = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        for m in modifications:
            m["Script"] = f"chaine_donnees_bim.py {VERSION}"
            m["Horodatage"] = horodatage
        _ecrire_csv(modifications, journal, ["GlobalId", "Nom", "Champ", "Avant", "Apres", "Statut",
                                             "Script", "Horodatage"])
    return modifications


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if args[:1] == ["inventaire"] and len(args) == 3:
        source, dossier = Path(args[1]), Path(args[2])
        modele = ifcopenshell.open(source)
        elements, locaux = extraire(modele)
        controles = controler(modele)
        charger(elements, locaux, controles, dossier, source.name)
        echecs = [c for c in controles if c["Statut"] != "conforme"]
        print(f"{len(elements)} éléments, {len(locaux)} locaux, {len(controles)} contrôles, {len(echecs)} en échec")
        for c in echecs:
            print(f"  {c['Exigence']} {c['Nom']} : {c['Detail']}")
        return 1 if echecs else 0
    if args[:1] == ["enrichir"] and len(args) == 4:
        sortie = Path(args[3])
        modifs = enrichir(Path(args[1]), Path(args[2]), sortie, sortie.with_suffix(".journal.csv"))
        print(f"{sum(m['Statut'] == 'modifié' for m in modifs)} modification(s) ; journal {sortie.with_suffix('.journal.csv').name}")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
