"""Exemple du module 16 : un classeur COBie 2.4 tiré de la maquette IFC du CHU fictif.

Le script lit 04_IDS/Exemple_Six_Facettes/Cas_CHU_Pompes_conforme.ifc (chaufferie, trois pompes)
et écrit dans 03_EXEMPLES/COBie_CHU :
- Cas_CHU_COBie_conforme.xlsx : classeur complet, sans anomalie bloquante ;
- Cas_CHU_COBie_fautif.xlsx : le même classeur avec dix erreurs typiques de livraison ;
- Rapport_COBie_conforme.csv et Rapport_COBie_fautif.csv : rapports de _scripts/controler_cobie.py.

Ce que la maquette fournit : installation, niveau, local, composants, système, GlobalId
(colonne ExtIdentifier), identifiant d'actif (Pset_ConstructionOccurence.AssetIdentifier) et numéro
de série (Pset_ManufacturerOccurrence.SerialNumber). Le reste (contacts, type, zone, documents,
attributs, liste de valeurs) est saisi ici : ce sont des exemples pédagogiques, sans valeur réelle.
Les adresses utilisent le domaine réservé example.org.
"""

from __future__ import annotations

import sys
from pathlib import Path

import ifcopenshell
import ifcopenshell.util.element as util_element
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

import controler_cobie as ctrl

RACINE = Path(__file__).resolve().parent.parent
IFC_SOURCE = RACINE / "04_IDS" / "Exemple_Six_Facettes" / "Cas_CHU_Pompes_conforme.ifc"
DOSSIER = RACINE / "03_EXEMPLES" / "COBie_CHU"
MOTIF_ACTIF = "CHU-B[0-9]{2}-N[0-9]{2}-[A-Z]{3}-[0-9]{4}"
NA = ctrl.NA
DATE = "2026-12-14T10:00:00"
CONCEPTEUR = "bet.fluides@example.org"
ENTREPRISE = "cvc.entreprise@example.org"
MOA = "patrimoine@example.org"
FABRICANT = "fabricant.pompes@example.org"
TYPE_POMPE = "Circulateur chauffage DN40"

# Couleurs usuelles des gabarits COBie : jaune = obligatoire, saumon = renvoi vers une autre
# feuille ou une liste, violet = rempli par le logiciel, vert = si le contrat le demande.
JAUNE, SAUMON, VIOLET, VERT = "FFFF99", "F8CBAD", "CCC0DA", "C6EFCE"
RENVOIS = {"CreatedBy", "Category", "FloorName", "SpaceNames", "TypeName", "Space", "ComponentNames",
           "SheetName", "RowName", "AssetType", "Manufacturer", "WarrantyGuarantorParts",
           "WarrantyGuarantorLabor", "WarrantyDurationUnit", "DurationUnit", "ApprovalBy", "Stage", "Unit"}


def _couleur(feuille: str, colonne: str) -> str:
    if colonne.startswith(("Ext", "External")):
        return VIOLET
    if colonne in RENVOIS:
        return SAUMON
    if colonne in ctrl.OBLIGATOIRES.get(feuille, []):
        return JAUNE
    return VERT


def _ligne(feuille: str, cree_par: str, **valeurs) -> dict:
    """Complète une ligne : CreatedBy et CreatedOn, puis « n/a » dans toutes les colonnes non saisies."""
    ligne = {c: NA for c in ctrl.COLONNES[feuille]}
    ligne.update(CreatedBy=cree_par, CreatedOn=DATE)
    ligne.update(valeurs)
    return ligne


def lire_maquette(chemin: Path = IFC_SOURCE) -> dict[str, list[dict]]:
    modele = ifcopenshell.open(chemin)
    ext = {"ExtSystem": "Exemple pédagogique (IfcOpenShell)"}
    batiment = modele.by_type("IfcBuilding")[0]
    feuilles: dict[str, list[dict]] = {nom: [] for nom in ctrl.COLONNES}

    feuilles["Contact"] = [
        _ligne("Contact", MOA, Email=MOA, Category="Maître d'ouvrage", Company="CHU fictif",
               Phone="+212 5 00 00 00 00", Department="Direction du patrimoine", Town="Rabat", Country="Maroc"),
        _ligne("Contact", MOA, Email=CONCEPTEUR, Category="Concepteur", Company="BET fluides fictif",
               Phone="+212 5 00 00 00 01", Town="Casablanca", Country="Maroc"),
        _ligne("Contact", MOA, Email=ENTREPRISE, Category="Entreprise", Company="Entreprise CVC fictive",
               Phone="+212 5 00 00 00 02", Town="Rabat", Country="Maroc"),
        _ligne("Contact", ENTREPRISE, Email=FABRICANT, Category="Fabricant", Company="Fabricant de pompes fictif",
               Phone="+212 5 00 00 00 03", Country="Maroc"),
    ]
    projet, site = modele.by_type("IfcProject")[0], modele.by_type("IfcSite")[0]
    feuilles["Facility"] = [_ligne(
        "Facility", CONCEPTEUR, Name="CHU fictif - bâtiment B01", Category="Établissement de santé",
        ProjectName=projet.Name, SiteName=site.Name, LinearUnits="millimètres", AreaUnits="mètres carrés",
        VolumeUnits="mètres cubes", CurrencyUnit="MAD", AreaMeasurement="Exemple pédagogique",
        ExternalSystem=ext["ExtSystem"], ExternalProjectObject="IfcProject",
        ExternalProjectIdentifier=projet.GlobalId, ExternalSiteObject="IfcSite",
        ExternalSiteIdentifier=site.GlobalId, ExternalFacilityObject="IfcBuilding",
        ExternalFacilityIdentifier=batiment.GlobalId, Description=batiment.Name, Phase="DOE")]
    for niveau in modele.by_type("IfcBuildingStorey"):
        feuilles["Floor"].append(_ligne(
            "Floor", CONCEPTEUR, Name=niveau.Name, Category="Niveau", ExtObject="IfcBuildingStorey",
            ExtIdentifier=niveau.GlobalId, Elevation="0", Height="4000", **ext))
    for local in modele.by_type("IfcSpace"):
        feuilles["Space"].append(_ligne(
            "Space", CONCEPTEUR, Name=local.Name, Category="Local technique",
            FloorName=util_element.get_aggregate(local).Name, Description=local.LongName or NA,
            ExtObject="IfcSpace", ExtIdentifier=local.GlobalId, RoomTag=local.Name,
            UsableHeight="3500", GrossArea="42", NetArea="40", **ext))
    noms_locaux = ",".join(l["Name"] for l in feuilles["Space"])
    feuilles["Zone"] = [_ligne("Zone", CONCEPTEUR, Name="ZN-TECH-N00", Category="Zone technique",
                               SpaceNames=noms_locaux, Description="Locaux techniques du rez-de-chaussée")]
    feuilles["Type"] = [_ligne(
        "Type", ENTREPRISE, Name=TYPE_POMPE, Category="Pompe de circulation", Description="Circulateur à rotor noyé",
        AssetType="Fixed", Manufacturer=FABRICANT, ModelNumber="CIRC-40-EXEMPLE",
        WarrantyGuarantorParts=FABRICANT, WarrantyDurationParts="2", WarrantyGuarantorLabor=ENTREPRISE,
        WarrantyDurationLabor="1", WarrantyDurationUnit="année", ExpectedLife="15", DurationUnit="année")]
    for pompe in sorted(modele.by_type("IfcPump"), key=lambda p: p.Name):
        psets = util_element.get_psets(pompe)
        feuilles["Component"].append(_ligne(
            "Component", ENTREPRISE, Name=pompe.Name, TypeName=TYPE_POMPE,
            Space=util_element.get_container(pompe).Name, Description=f"Pompe {pompe.Name}",
            ExtObject=pompe.is_a(), ExtIdentifier=pompe.GlobalId,
            SerialNumber=psets.get("Pset_ManufacturerOccurrence", {}).get("SerialNumber", NA),
            InstallationDate="2026-10-05T00:00:00", WarrantyStartDate="2026-11-30T00:00:00",
            TagNumber=pompe.Name, BarCode=NA,
            AssetIdentifier=psets.get("Pset_ConstructionOccurence", {}).get("AssetIdentifier", NA), **ext))
    for systeme in modele.by_type("IfcDistributionSystem"):
        membres = sorted(e.Name for e in util_element.get_grouped_by(systeme))
        feuilles["System"].append(_ligne(
            "System", CONCEPTEUR, Name=systeme.Name, Category="Chauffage", ComponentNames=",".join(membres),
            ExtObject=systeme.is_a(), ExtIdentifier=systeme.GlobalId, Description=systeme.LongName or NA, **ext))
    feuilles["Document"] = [_ligne(
        "Document", ENTREPRISE, Name="Notice circulateur DN40", Category="Notice de maintenance",
        ApprovalBy="Visa MOE", Stage="DOE", SheetName="Type", RowName=TYPE_POMPE,
        Directory="DOE/CVC/Notices", File="Notice_circulateur_DN40.pdf")]
    feuilles["Attribute"] = [
        _ligne("Attribute", ENTREPRISE, Name="DébitNominal", Category="Performance", SheetName="Type",
               RowName=TYPE_POMPE, Value="3.5", Unit="m3/h"),
        _ligne("Attribute", ENTREPRISE, Name="PériodicitéVisite", Category="Maintenance", SheetName="Type",
               RowName=TYPE_POMPE, Value="6", Unit="mois"),
    ]
    feuilles["PickList"] = [
        {"Contact.Category": "Maître d'ouvrage", "Space.Category": "Local technique", "Zone.Category": "Zone technique",
         "Type.Category": "Pompe de circulation", "System.Category": "Chauffage",
         "Document.Category": "Notice de maintenance", "Attribute.Category": "Performance"},
        {"Contact.Category": "Concepteur", "Space.Category": "Local de soins", "Zone.Category": "Zone de sécurité incendie",
         "Type.Category": "Centrale de traitement d'air", "System.Category": "Ventilation",
         "Document.Category": "Fiche technique", "Attribute.Category": "Maintenance"},
        {"Contact.Category": "Entreprise", "Space.Category": "Circulation", "Zone.Category": "Zone fonctionnelle",
         "Type.Category": "Groupe électrogène", "System.Category": "Production de froid",
         "Document.Category": "Certificat de garantie", "Attribute.Category": NA},
        {"Contact.Category": "Fabricant", "Space.Category": NA, "Zone.Category": NA, "Type.Category": NA,
         "System.Category": NA, "Document.Category": NA, "Attribute.Category": NA},
    ]
    return feuilles


def rendre_fautif(feuilles: dict[str, list[dict]]) -> dict[str, list[dict]]:
    """Introduit dix erreurs typiques, une par règle du contrôle."""
    import copy
    f = copy.deepcopy(feuilles)
    c = f["Component"]
    c[1]["Name"] = c[0]["Name"]                       # 1. deux composants portent le même nom
    c[2]["TypeName"] = "Circulateur DN40"              # 2. type mal recopié
    c[2]["Space"] = "N00-012 Chaufferie"               # 3. local désigné par son nom long
    c[0]["CreatedBy"] = "j.dupont@example.org"         # 4. auteur absent de la feuille Contact
    c[1]["InstallationDate"] = "05/10/2026"            # 5. date au format local
    c[1]["SerialNumber"] = ""                          # 6. cellule vide au lieu de « n/a »
    c[1]["AssetIdentifier"] = c[1]["ExtIdentifier"]    # 7. GlobalId recopié comme identifiant d'actif
    c[2]["AssetIdentifier"] = "PMP-3"                  # 8. code d'actif hors motif
    f["Space"][0]["FloorName"] = "Rez-de-chaussée"      # 9. niveau inconnu de la feuille Floor
    del f["Type"][0]["AssetType"]                      # 10. colonne obligatoire supprimée
    return f


def ecrire_classeur(feuilles: dict[str, list[dict]], chemin: Path) -> Path:
    classeur = Workbook()
    classeur.remove(classeur.active)
    instruction = classeur.create_sheet("Instruction")
    for ligne in [
        ["Classeur COBie 2.4 d'exemple — cours EIR, module 16"],
        ["Toutes les valeurs sont des exemples pédagogiques (CHU fictif)."],
        ["Couleurs des en-têtes : jaune = obligatoire ; saumon = renvoi vers une autre feuille ou une liste ;"],
        ["violet = rempli par le logiciel (Ext...) ; vert = à remplir si le contrat le demande."],
        ["Une cellule sans information contient « n/a » ; elle n'est jamais laissée vide."],
        ["ExtIdentifier = GlobalId IFC ; TagNumber = étiquette posée sur l'équipement ; "
         "AssetIdentifier = code du registre des actifs du maître d'ouvrage."],
    ]:
        instruction.append(ligne)
    instruction.column_dimensions["A"].width = 110
    for nom, lignes in feuilles.items():
        ws = classeur.create_sheet(nom)
        colonnes = list(lignes[0].keys()) if lignes else ctrl.COLONNES.get(nom, [])
        ws.append(colonnes)
        for i, col in enumerate(colonnes, start=1):
            cellule = ws.cell(row=1, column=i)
            cellule.font = Font(bold=True)
            cellule.fill = PatternFill("solid", fgColor=_couleur(nom, col) if nom != "PickList" else SAUMON)
            ws.column_dimensions[cellule.column_letter].width = max(14, len(col) + 2)
        for ligne in lignes:
            ws.append([ligne.get(col, "") for col in colonnes])
        ws.freeze_panes = "B2"
    chemin.parent.mkdir(parents=True, exist_ok=True)
    classeur.save(chemin)
    return chemin


def generer(dossier: Path = DOSSIER, ifc: Path = IFC_SOURCE) -> dict[str, list[ctrl.Anomalie]]:
    feuilles = lire_maquette(ifc)
    resultats = {}
    for variante, donnees in (("conforme", feuilles), ("fautif", rendre_fautif(feuilles))):
        classeur = ecrire_classeur(donnees, dossier / f"Cas_CHU_COBie_{variante}.xlsx")
        anomalies = ctrl.controler(classeur, MOTIF_ACTIF)
        ctrl.ecrire_rapport(anomalies, dossier / f"Rapport_COBie_{variante}.csv")
        resultats[variante] = anomalies
    return resultats


if __name__ == "__main__":
    for variante, anomalies in generer().items():
        bloquants = sum(a.gravite == "bloquant" for a in anomalies)
        print(f"{variante} : {bloquants} bloquant(s), {len(anomalies) - bloquants} avertissement(s)")
        for a in anomalies:
            print(f"  [{a.gravite}] {a.feuille} l.{a.ligne} {a.colonne} : {a.regle} : {a.detail}")
    sys.exit(0)
