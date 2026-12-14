"""Contrôle feuille par feuille d'un classeur COBie 2.4 (module 16).

Usage : python controler_cobie.py classeur.xlsx [--motif-actif MOTIF] [--rapport rapport.csv]

Le script vérifie, pour chaque feuille :
- la présence des feuilles et des colonnes attendues ;
- les cellules vides (la convention COBie demande « n/a » plutôt qu'une cellule vide) ;
- l'unicité des clés (Contact.Email, Name des autres feuilles, clés composées de Zone et System) ;
- les renvois entre feuilles (CreatedBy vers Contact, FloorName vers Floor, Space vers Space,
  TypeName vers Type, ComponentNames vers Component, SheetName et RowName vers la ligne citée) ;
- le format des dates (AAAA-MM-JJThh:mm:ss) ;
- les identifiants : ExtIdentifier unique et au format GlobalId IFC, AssetIdentifier unique,
  différent du GlobalId, et conforme au motif du maître d'ouvrage s'il est donné ;
- les catégories, si une feuille PickList du maître d'ouvrage est présente.

Le code de sortie vaut 1 s'il reste au moins une anomalie bloquante.

Points à connaître :
- Les colonnes de la feuille Component suivent l'annexe A de COBie 2.4 (NBIMS-US V3).
  Les colonnes des autres feuilles reprennent le gabarit COBie 2.4 tel que l'utilisent les outils
  du marché ; comparez-les au gabarit livré avec votre outil avant un usage contractuel.
- La feuille PickList du cours est une liste de valeurs propre au maître d'ouvrage (exemple
  pédagogique) : une colonne par liste, nommée « <Feuille>.Category ».
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

from openpyxl import load_workbook

NA = "n/a"

# Colonnes attendues par feuille (COBie 2.4). Les colonnes obligatoires sont listées en premier
# dans OBLIGATOIRES ; les autres doivent exister mais peuvent valoir « n/a ».
COLONNES = {
    "Contact": ["Email", "CreatedBy", "CreatedOn", "Category", "Company", "Phone", "ExtSystem",
                "ExtObject", "ExtIdentifier", "Department", "OrganizationCode", "GivenName",
                "FamilyName", "Street", "PostalBox", "Town", "StateRegion", "PostalCode", "Country"],
    "Facility": ["Name", "CreatedBy", "CreatedOn", "Category", "ProjectName", "SiteName",
                 "LinearUnits", "AreaUnits", "VolumeUnits", "CurrencyUnit", "AreaMeasurement",
                 "ExternalSystem", "ExternalProjectObject", "ExternalProjectIdentifier",
                 "ExternalSiteObject", "ExternalSiteIdentifier", "ExternalFacilityObject",
                 "ExternalFacilityIdentifier", "Description", "ProjectDescription", "SiteDescription",
                 "Phase"],
    "Floor": ["Name", "CreatedBy", "CreatedOn", "Category", "ExtSystem", "ExtObject",
              "ExtIdentifier", "Description", "Elevation", "Height"],
    "Space": ["Name", "CreatedBy", "CreatedOn", "Category", "FloorName", "Description", "ExtSystem",
              "ExtObject", "ExtIdentifier", "RoomTag", "UsableHeight", "GrossArea", "NetArea"],
    "Zone": ["Name", "CreatedBy", "CreatedOn", "Category", "SpaceNames", "ExtSystem", "ExtObject",
             "ExtIdentifier", "Description"],
    "Type": ["Name", "CreatedBy", "CreatedOn", "Category", "Description", "AssetType",
             "Manufacturer", "ModelNumber", "WarrantyGuarantorParts", "WarrantyDurationParts",
             "WarrantyGuarantorLabor", "WarrantyDurationLabor", "WarrantyDurationUnit", "ExtSystem",
             "ExtObject", "ExtIdentifier", "ReplacementCost", "ExpectedLife", "DurationUnit"],
    "Component": ["Name", "CreatedBy", "CreatedOn", "TypeName", "Space", "Description",
                  "ExtSystem", "ExtObject", "ExtIdentifier", "SerialNumber", "InstallationDate",
                  "WarrantyStartDate", "TagNumber", "BarCode", "AssetIdentifier"],
    "System": ["Name", "CreatedBy", "CreatedOn", "Category", "ComponentNames", "ExtSystem",
               "ExtObject", "ExtIdentifier", "Description"],
    "Document": ["Name", "CreatedBy", "CreatedOn", "Category", "ApprovalBy", "Stage", "SheetName",
                 "RowName", "Directory", "File", "ExtSystem", "ExtObject", "ExtIdentifier",
                 "Description", "Reference"],
    "Attribute": ["Name", "CreatedBy", "CreatedOn", "Category", "SheetName", "RowName", "Value",
                  "Unit", "ExtSystem", "ExtObject", "ExtIdentifier", "Description", "AllowedValues"],
}

# Feuilles exigées dans tout livrable ; les autres ne le sont que si le contrat les demande.
FEUILLES_EXIGEES = ["Contact", "Facility", "Floor", "Space", "Type", "Component"]

# Colonnes qui ne peuvent jamais valoir « n/a ».
OBLIGATOIRES = {
    "Contact": ["Email", "CreatedBy", "CreatedOn", "Category", "Company"],
    "Facility": ["Name", "CreatedBy", "CreatedOn", "Category", "ProjectName", "SiteName",
                 "LinearUnits", "AreaUnits", "VolumeUnits", "CurrencyUnit"],
    "Floor": ["Name", "CreatedBy", "CreatedOn", "Category"],
    "Space": ["Name", "CreatedBy", "CreatedOn", "Category", "FloorName"],
    "Zone": ["Name", "CreatedBy", "CreatedOn", "Category", "SpaceNames"],
    "Type": ["Name", "CreatedBy", "CreatedOn", "Category", "AssetType"],
    "Component": ["Name", "CreatedBy", "CreatedOn", "TypeName", "Space", "ExtIdentifier"],
    "System": ["Name", "CreatedBy", "CreatedOn", "Category", "ComponentNames"],
    "Document": ["Name", "CreatedBy", "CreatedOn", "Category", "SheetName", "RowName"],
    "Attribute": ["Name", "CreatedBy", "CreatedOn", "SheetName", "RowName", "Value"],
}

# Clé de chaque feuille : une colonne, ou plusieurs pour une clé composée.
CLES = {
    "Contact": ("Email",), "Facility": ("Name",), "Floor": ("Name",), "Space": ("Name",),
    "Zone": ("Name", "Category", "SpaceNames"), "Type": ("Name",), "Component": ("Name",),
    "System": ("Name", "Category", "ComponentNames"), "Document": ("Name", "SheetName", "RowName"),
    "Attribute": ("Name", "SheetName", "RowName"),
}

DATE_ISO = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}")
GLOBALID = re.compile(r"[0-3][0-9A-Za-z_$]{21}")
COLONNES_DATE = {"CreatedOn", "InstallationDate", "WarrantyStartDate"}


@dataclass
class Anomalie:
    feuille: str
    ligne: int  # numéro de ligne Excel ; 0 pour une anomalie de feuille
    colonne: str
    regle: str
    gravite: str  # « bloquant » ou « avertissement »
    detail: str


def lire_classeur(chemin: Path) -> dict[str, list[dict]]:
    """Retourne {feuille: [ligne sous forme de dictionnaire]}, en texte, avec le numéro de ligne Excel."""
    classeur = load_workbook(chemin, read_only=True, data_only=True)
    feuilles = {}
    for ws in classeur.worksheets:
        lignes = list(ws.iter_rows(values_only=True))
        if not lignes:
            feuilles[ws.title] = []
            continue
        entetes = [str(c).strip() if c is not None else "" for c in lignes[0]]
        donnees = []
        for numero, valeurs in enumerate(lignes[1:], start=2):
            if all(v is None or str(v).strip() == "" for v in valeurs):
                continue
            ligne = {e: ("" if v is None else str(v).strip()) for e, v in zip(entetes, valeurs) if e}
            ligne["_ligne"] = numero
            donnees.append(ligne)
        feuilles[ws.title] = donnees
        feuilles.setdefault("_entetes", {})[ws.title] = entetes
    classeur.close()
    return feuilles


def _liste(valeur: str) -> list[str]:
    return [v.strip() for v in valeur.split(",") if v.strip()] if valeur and valeur != NA else []


def controler(chemin: Path, motif_actif: str | None = None) -> list[Anomalie]:
    feuilles = lire_classeur(Path(chemin))
    entetes = feuilles.pop("_entetes", {})
    anomalies: list[Anomalie] = []

    def ajouter(feuille, ligne, colonne, regle, gravite, detail):
        anomalies.append(Anomalie(feuille, ligne, colonne, regle, gravite, detail))

    # 1. Feuilles et colonnes
    for nom in FEUILLES_EXIGEES:
        if nom not in feuilles:
            ajouter(nom, 0, "", "feuille exigée", "bloquant", "feuille absente du classeur")
        elif not feuilles[nom]:
            ajouter(nom, 0, "", "feuille exigée", "bloquant", "feuille vide")
    for nom, colonnes in COLONNES.items():
        if nom not in feuilles:
            continue
        manquantes = [c for c in colonnes if c not in entetes.get(nom, [])]
        for c in manquantes:
            ajouter(nom, 1, c, "colonne attendue", "bloquant", "colonne absente")

    emails = {l.get("Email") for l in feuilles.get("Contact", [])}
    noms = {f: {l.get("Name") for l in feuilles.get(f, [])} for f in COLONNES}
    noms["Contact"] = emails  # la clé de Contact est l'adresse électronique
    picklist = feuilles.get("PickList", [])

    for nom, lignes in feuilles.items():
        if nom not in COLONNES:
            continue
        # 2. Cellules vides et colonnes obligatoires
        for l in lignes:
            for c in COLONNES[nom]:
                if c not in l:
                    continue
                v = l[c]
                if v == "":
                    ajouter(nom, l["_ligne"], c, "cellule vide", "bloquant" if c in OBLIGATOIRES[nom]
                            else "avertissement", "écrire la valeur ou « n/a »")
                elif v == NA and c in OBLIGATOIRES[nom]:
                    ajouter(nom, l["_ligne"], c, "valeur obligatoire", "bloquant", "« n/a » interdit dans cette colonne")
                elif c in COLONNES_DATE and v != NA and not DATE_ISO.fullmatch(v):
                    ajouter(nom, l["_ligne"], c, "format de date", "bloquant",
                            f"« {v} » n'est pas au format AAAA-MM-JJThh:mm:ss")
            # 3. CreatedBy renvoie à un contact
            if l.get("CreatedBy") and l["CreatedBy"] not in emails:
                ajouter(nom, l["_ligne"], "CreatedBy", "renvoi vers Contact", "bloquant",
                        f"« {l['CreatedBy']} » n'est pas un Email de la feuille Contact")
        # 4. Clés uniques
        cle = CLES[nom]
        compte = Counter(tuple(l.get(c, "") for c in cle) for l in lignes)
        for l in lignes:
            k = tuple(l.get(c, "") for c in cle)
            if compte[k] > 1:
                ajouter(nom, l["_ligne"], "+".join(cle), "clé unique", "bloquant",
                        f"clé {' / '.join(k)} présente {compte[k]} fois")
        # 5. Catégories et liste de valeurs du maître d'ouvrage
        valeurs_autorisees = {l.get(f"{nom}.Category") for l in picklist} - {None, ""}
        if valeurs_autorisees:
            for l in lignes:
                if l.get("Category") and l["Category"] not in valeurs_autorisees:
                    ajouter(nom, l["_ligne"], "Category", "liste de valeurs", "avertissement",
                            f"« {l['Category']} » absente de la colonne {nom}.Category de PickList")

    if len(feuilles.get("Facility", [])) > 1:
        ajouter("Facility", 0, "", "une seule installation", "bloquant", "un classeur décrit une seule installation")

    # 6. Renvois entre feuilles
    for l in feuilles.get("Space", []):
        if l.get("FloorName") and l["FloorName"] not in noms["Floor"]:
            ajouter("Space", l["_ligne"], "FloorName", "renvoi vers Floor", "bloquant",
                    f"niveau « {l['FloorName']} » absent de la feuille Floor")
    for l in feuilles.get("Zone", []):
        for s in _liste(l.get("SpaceNames", "")):
            if s not in noms["Space"]:
                ajouter("Zone", l["_ligne"], "SpaceNames", "renvoi vers Space", "bloquant", f"local « {s} » inconnu")
    for l in feuilles.get("Component", []):
        if l.get("TypeName") and l["TypeName"] not in noms["Type"]:
            ajouter("Component", l["_ligne"], "TypeName", "renvoi vers Type", "bloquant",
                    f"type « {l['TypeName']} » absent de la feuille Type")
        for s in _liste(l.get("Space", "")):
            if s not in noms["Space"]:
                ajouter("Component", l["_ligne"], "Space", "renvoi vers Space", "bloquant", f"local « {s} » inconnu")
    for l in feuilles.get("System", []):
        for c in _liste(l.get("ComponentNames", "")):
            if c not in noms["Component"]:
                ajouter("System", l["_ligne"], "ComponentNames", "renvoi vers Component", "bloquant",
                        f"composant « {c} » inconnu")
    for nom in ("Document", "Attribute"):
        for l in feuilles.get(nom, []):
            cible = l.get("SheetName", "")
            if cible not in COLONNES:
                ajouter(nom, l["_ligne"], "SheetName", "renvoi vers une feuille", "bloquant", f"feuille « {cible} » inconnue")
            elif l.get("RowName") not in noms[cible]:
                ajouter(nom, l["_ligne"], "RowName", "renvoi vers une ligne", "bloquant",
                        f"« {l.get('RowName')} » absent de la feuille {cible}")

    # 7. Types sans composant
    utilises = {l.get("TypeName") for l in feuilles.get("Component", [])}
    for l in feuilles.get("Type", []):
        if l.get("Name") not in utilises:
            ajouter("Type", l["_ligne"], "Name", "type utilisé", "avertissement", "aucun composant de ce type")

    # 8. Identifiants : GlobalId, étiquette, identifiant d'actif
    composants = feuilles.get("Component", [])
    ext = Counter(l.get("ExtIdentifier") for l in composants if l.get("ExtIdentifier") not in ("", NA))
    actifs = Counter(l.get("AssetIdentifier") for l in composants if l.get("AssetIdentifier") not in ("", NA))
    for l in composants:
        n = l["_ligne"]
        gid, actif = l.get("ExtIdentifier", ""), l.get("AssetIdentifier", "")
        if gid not in ("", NA):
            if not GLOBALID.fullmatch(gid):
                ajouter("Component", n, "ExtIdentifier", "format GlobalId", "avertissement",
                        f"« {gid} » n'a pas la forme d'un GlobalId IFC (22 caractères)")
            if ext[gid] > 1:
                ajouter("Component", n, "ExtIdentifier", "identifiant unique", "bloquant", f"GlobalId {gid} répété")
        if actif in ("", NA):
            ajouter("Component", n, "AssetIdentifier", "identifiant d'actif", "bloquant" if motif_actif else "avertissement",
                    "identifiant d'actif absent")
            continue
        if actifs[actif] > 1:
            ajouter("Component", n, "AssetIdentifier", "identifiant unique", "bloquant", f"identifiant d'actif {actif} répété")
        if actif == gid:
            ajouter("Component", n, "AssetIdentifier", "actif différent du GlobalId", "bloquant",
                    "l'identifiant d'actif recopie le GlobalId : il doit venir du registre des actifs")
        if motif_actif and not re.fullmatch(motif_actif, actif):
            ajouter("Component", n, "AssetIdentifier", "motif du maître d'ouvrage", "bloquant",
                    f"« {actif} » ne suit pas le motif {motif_actif}")
    return anomalies


def ecrire_rapport(anomalies: list[Anomalie], chemin: Path) -> None:
    with open(chemin, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["Feuille", "Ligne", "Colonne", "Règle", "Gravité", "Détail"])
        for a in sorted(anomalies, key=lambda a: (a.feuille, a.ligne, a.colonne)):
            w.writerow([a.feuille, a.ligne, a.colonne, a.regle, a.gravite, a.detail])


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("classeur", type=Path)
    p.add_argument("--motif-actif", help="expression régulière du code d'actif du maître d'ouvrage")
    p.add_argument("--rapport", type=Path, help="fichier CSV du rapport")
    args = p.parse_args(argv)
    anomalies = controler(args.classeur, args.motif_actif)
    bloquants = [a for a in anomalies if a.gravite == "bloquant"]
    print(f"{args.classeur.name} : {len(bloquants)} anomalie(s) bloquante(s), "
          f"{len(anomalies) - len(bloquants)} avertissement(s)")
    for a in anomalies:
        print(f"  [{a.gravite}] {a.feuille} ligne {a.ligne} {a.colonne} : {a.regle} : {a.detail}")
    if args.rapport:
        ecrire_rapport(anomalies, args.rapport)
    return 1 if bloquants else 0


if __name__ == "__main__":
    sys.exit(main())
