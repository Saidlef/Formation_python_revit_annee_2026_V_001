"""Exemple du module 17 : la chaîne de données BIM appliquée au CHU fictif.

Le script écrit dans 03_EXEMPLES/Chaine_Donnees_CHU :
- Elements.csv, Locaux.csv, Controles.csv, Tableau_de_bord.xlsx : inventaire et contrôles de la
  maquette fautive du CHU (tables à charger dans Power BI) ;
- Registre_actifs_exemple.csv : extrait fictif du registre des actifs du maître d'ouvrage ;
- Cas_CHU_IFC4X3_enrichi.ifc et son journal : la maquette complétée depuis le registre ;
- Controles_apres_enrichissement.csv : les contrôles rejoués sur la maquette enrichie ;
- Chaine_donnees_IFC_Colab.ipynb : le carnet Google Colab du module.

Source : 03_EXEMPLES/Cas_CHU/IFC_Test/Cas_CHU_IFC4X3_fautif.ifc. Toutes les valeurs sont des exemples
pédagogiques.
"""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import ifcopenshell

import chaine_donnees_bim as chaine

RACINE = Path(__file__).resolve().parent.parent
IFC_SOURCE = RACINE / "03_EXEMPLES" / "Cas_CHU" / "IFC_Test" / "Cas_CHU_IFC4X3_fautif.ifc"
DOSSIER = RACINE / "03_EXEMPLES" / "Chaine_Donnees_CHU"
NOM_CARNET = "Chaine_donnees_IFC_Colab.ipynb"

# Registre fictif du maître d'ouvrage : code d'actif et criticité, par nom d'équipement.
REGISTRE = {
    "Groupe electrogene GE1": ("CHU-GE-001", "A"),
    "Groupe electrogene GE2": ("CHU-GE-002", "A"),
    "CTA bloc 01": ("CHU-CTA-001", "A"),
    "CTA bloc 02": ("CHU-CTA-002", "A"),
    "Ascenseur brancards A1": ("CHU-ASC-001", "B"),
    "Ascenseur brancards A2": ("CHU-ASC-002", "B"),
}


def ecrire_registre(modele: ifcopenshell.file, chemin: Path) -> Path:
    """Le registre est relié à la maquette par le GlobalId : la GMAO garde ce lien (module 16)."""
    lignes = [{"GlobalId": e.GlobalId, "Nom": e.Name, "AssetIdentifier": REGISTRE[e.Name][0],
               "Criticite": REGISTRE[e.Name][1]}
              for e in modele.by_type("IfcElement") if e.Name in REGISTRE]
    with open(chemin, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["GlobalId", "Nom", "AssetIdentifier", "Criticite"], delimiter=";")
        w.writeheader()
        w.writerows(sorted(lignes, key=lambda l: l["Nom"]))
    return chemin


# --- Carnet Colab -------------------------------------------------------------------------

def _md(texte: str) -> dict:
    return {"cell_type": "markdown", "metadata": {}, "source": texte.strip("\n").splitlines(keepends=True)}


def _code(texte: str) -> dict:
    return {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [],
            "source": texte.strip("\n").splitlines(keepends=True)}


CELLULES = [
    _md("""
# Chaîne de données BIM : interroger une maquette IFC dans Google Colab

Cours EIR, module 17. Exemple pédagogique : CHU fictif.

Étapes : **extraire** (ouvrir l'IFC, lister les éléments), **transformer** (contrôler les règles du maître
d'ouvrage), **charger** (écrire les tables pour Power BI), **enrichir** (compléter la maquette depuis le
registre des actifs). Exécutez les cellules dans l'ordre.

Fichiers à déposer : `Cas_CHU_IFC4X3_fautif.ifc` (03_EXEMPLES/Cas_CHU/IFC_Test) et
`Registre_actifs_exemple.csv` (03_EXEMPLES/Chaine_Donnees_CHU).
"""),
    _md("## 1. Installer les bibliothèques\n\nVersion figée pour que le résultat soit reproductible."),
    _code("""
!pip install -q ifcopenshell==0.9.0.post1 pandas openpyxl
"""),
    _md("## 2. Déposer la maquette et le registre"),
    _code("""
CHEMIN_IFC = "Cas_CHU_IFC4X3_fautif.ifc"
CHEMIN_REGISTRE = "Registre_actifs_exemple.csv"
try:
    from google.colab import files  # disponible seulement dans Colab
    for nom in files.upload():
        if nom.endswith(".ifc"):
            CHEMIN_IFC = nom
        elif nom.endswith(".csv"):
            CHEMIN_REGISTRE = nom
except ImportError:
    pass  # hors Colab : les fichiers sont à côté du carnet
print(CHEMIN_IFC, CHEMIN_REGISTRE)
"""),
    _md("## 3. Extraire : ouvrir la maquette et l'interroger"),
    _code("""
import ifcopenshell
import ifcopenshell.util.element as ue
import pandas as pd

modele = ifcopenshell.open(CHEMIN_IFC)
print("Schéma :", modele.schema)
print("Projet :", modele.by_type("IfcProject")[0].Name)
print("Niveaux :", [n.Name for n in modele.by_type("IfcBuildingStorey")])
print("Locaux :", [s.Name for s in modele.by_type("IfcSpace")])
pd.Series([e.is_a() for e in modele.by_type("IfcElement")]).value_counts()
"""),
    _code("""
def valeur(psets, jeu, prop):
    return psets.get(jeu, {}).get(prop)

lignes = []
for e in modele.by_type("IfcElement"):
    p = ue.get_psets(e)
    conteneur = ue.get_container(e)
    lignes.append({
        "GlobalId": e.GlobalId, "Classe": e.is_a(), "Nom": e.Name,
        "Niveau": conteneur.Name if conteneur else None,
        "CodeActif": valeur(p, "Pset_ConstructionOccurence", "AssetIdentifier"),
        "NumeroSerie": valeur(p, "Pset_ManufacturerOccurrence", "SerialNumber"),
        "DegreCoupeFeu": valeur(p, "Pset_DoorCommon", "FireRating"),
    })
inventaire = pd.DataFrame(lignes).sort_values(["Classe", "Nom"])
inventaire
"""),
    _md("## 4. Transformer : contrôler les règles du maître d'ouvrage\n\nLes règles sont des paramètres : on les modifie ici, pas dans le code des contrôles."),
    _code("""
MOTIF_ACTIF = r"CHU-[A-Z]{2,3}-[0-9]{3}"
EQUIPEMENTS = ["IfcElectricGenerator", "IfcUnitaryEquipment", "IfcTransportElement", "IfcPump"]
DEGRES_ADMIS = ["EI 30", "EI 60", "EI 90", "EI 120"]

def vide(v):
    return v is None or pd.isna(v) or v == ""  # pandas remplace None par NaN

def controler(ligne):
    ecarts = []
    if ligne.Classe == "IfcBuildingElementProxy":
        ecarts.append("EX-GEN-001 classe interdite")
    if ligne.Classe in EQUIPEMENTS:
        if vide(ligne.CodeActif) or not pd.Series([ligne.CodeActif]).str.fullmatch(MOTIF_ACTIF)[0]:
            ecarts.append(f"EX-GMAO-002 code d'actif « {ligne.CodeActif} »")
        if vide(ligne.NumeroSerie):
            ecarts.append("EX-GMAO-003 numéro de série absent")
    if ligne.Classe == "IfcDoor" and ligne.DegreCoupeFeu not in DEGRES_ADMIS:
        ecarts.append(f"EX-ARC-001 degré « {ligne.DegreCoupeFeu} »")
    return "; ".join(ecarts)

inventaire["Ecarts"] = inventaire.apply(controler, axis=1)
ecarts = inventaire[inventaire["Ecarts"] != ""]
print(len(ecarts), "élément(s) en écart sur", len(inventaire))
ecarts[["Nom", "Classe", "Ecarts"]]
"""),
    _md("## 5. Enrichir : compléter la maquette depuis le registre des actifs\n\nLa maquette source n'est pas modifiée : on écrit une copie et un journal."),
    _code("""
import ifcopenshell.api.pset

registre = pd.read_csv(CHEMIN_REGISTRE, sep=";", encoding="utf-8-sig")
journal = []
for r in registre.itertuples():
    element = modele.by_guid(r.GlobalId)
    p = ue.get_psets(element)
    for jeu, prop, nouvelle in [("Pset_ConstructionOccurence", "AssetIdentifier", r.AssetIdentifier),
                                ("MOA_Exploitation", "Criticite", r.Criticite)]:
        ancienne = valeur(p, jeu, prop)
        if ancienne == nouvelle:
            continue
        cible = modele.by_id(p[jeu]["id"]) if jeu in p else ifcopenshell.api.pset.add_pset(modele, product=element, name=jeu)
        ifcopenshell.api.pset.edit_pset(modele, pset=cible, properties={prop: nouvelle})
        journal.append({"GlobalId": r.GlobalId, "Nom": element.Name, "Champ": f"{jeu}.{prop}",
                        "Avant": ancienne, "Apres": nouvelle})
modele.write("Cas_CHU_IFC4X3_enrichi.ifc")
journal = pd.DataFrame(journal)
journal
"""),
    _md("## 6. Charger : écrire les tables pour Power BI et les télécharger"),
    _code("""
with pd.ExcelWriter("Tableau_de_bord.xlsx") as classeur:
    inventaire.to_excel(classeur, sheet_name="Elements", index=False)
    journal.to_excel(classeur, sheet_name="Journal", index=False)
inventaire.to_csv("Elements.csv", sep=";", index=False, encoding="utf-8-sig")
try:
    from google.colab import files
    for nom in ["Tableau_de_bord.xlsx", "Elements.csv", "Cas_CHU_IFC4X3_enrichi.ifc"]:
        files.download(nom)
except ImportError:
    print("Fichiers écrits à côté du carnet.")
"""),
]


def ecrire_carnet(chemin: Path) -> Path:
    carnet = {"cells": CELLULES, "metadata": {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python"}, "colab": {"provenance": []}},
        "nbformat": 4, "nbformat_minor": 5}
    for i, c in enumerate(carnet["cells"]):
        c["id"] = f"cellule-{i:02d}"
    chemin.write_text(json.dumps(carnet, ensure_ascii=False, indent=1), encoding="utf-8")
    return chemin


def generer(dossier: Path = DOSSIER, source: Path = IFC_SOURCE) -> dict:
    dossier.mkdir(parents=True, exist_ok=True)
    modele = ifcopenshell.open(source)
    elements, locaux = chaine.extraire(modele)
    controles = chaine.controler(modele)
    chaine.charger(elements, locaux, controles, dossier, source.name)
    registre = ecrire_registre(modele, dossier / "Registre_actifs_exemple.csv")
    enrichi = dossier / "Cas_CHU_IFC4X3_enrichi.ifc"
    modifications = chaine.enrichir(source, registre, enrichi, dossier / "Journal_enrichissement.csv")
    apres = chaine.controler(ifcopenshell.open(enrichi))
    chaine._ecrire_csv(apres, dossier / "Controles_apres_enrichissement.csv",
                       ["GlobalId", "Nom", "Classe", "Exigence", "Regle", "Statut", "Detail"])
    ecrire_carnet(dossier / NOM_CARNET)
    return {"elements": elements, "locaux": locaux, "controles": controles,
            "modifications": modifications, "apres": apres}


if __name__ == "__main__":
    r = generer()
    for etape in ("controles", "apres"):
        echecs = [c for c in r[etape] if c["Statut"] != "conforme"]
        print(f"{etape} : {len(r[etape])} contrôles, {len(echecs)} en échec")
        for c in echecs:
            print(f"   {c['Exigence']} {c['Nom']} : {c['Detail']}")
    print("modifications :", sum(m["Statut"] == "modifié" for m in r["modifications"]))
    sys.exit(0)
