"""Génère le fichier IFC d'exemple du module ISO 19650.

Le modèle est volontairement petit (un bâtiment, deux niveaux, quelques
espaces, murs, portes et équipements) et contient des ERREURS VOLONTAIRES
pour que la validation IDS ait quelque chose à signaler :

- le mur "MUR-EXT-04" n'a pas de résistance au feu (FireRating) ;
- la porte "P-R+1-02" n'a pas de propriété Pset_DoorCommon ;
- l'espace "R+1-03" n'a pas de nom long (LongName) ;
- la bouche de soufflage "CTA-BS-03" n'a pas de référence fabricant (ModelLabel) ;
- le niveau "Etage 1" ne respecte pas la convention de nommage (N00, N01...).

Utilisation :
    python scripts/generer_ifc_exemple.py
    python scripts/generer_ifc_exemple.py --sortie exemples/mon_batiment.ifc
"""

from __future__ import annotations

import argparse
from pathlib import Path

import ifcopenshell
import ifcopenshell.api.aggregate
import ifcopenshell.api.context
import ifcopenshell.api.pset
import ifcopenshell.api.root
import ifcopenshell.api.spatial
import ifcopenshell.api.type
import ifcopenshell.api.unit

DOSSIER_MODULE = Path(__file__).resolve().parent.parent
SORTIE_PAR_DEFAUT = DOSSIER_MODULE / "exemples" / "batiment_exemple.ifc"


def creer_element(modele, classe, nom, conteneur, **attributs):
    """Crée un élément IFC, le nomme et le range dans un conteneur spatial."""
    element = ifcopenshell.api.root.create_entity(modele, ifc_class=classe, name=nom)
    for cle, valeur in attributs.items():
        setattr(element, cle, valeur)
    ifcopenshell.api.spatial.assign_container(
        modele, products=[element], relating_structure=conteneur
    )
    return element


def ajouter_pset(modele, element, nom_pset, proprietes):
    """Ajoute un jeu de propriétés (Pset) à un élément ou à un type."""
    pset = ifcopenshell.api.pset.add_pset(modele, product=element, name=nom_pset)
    ifcopenshell.api.pset.edit_pset(modele, pset=pset, properties=proprietes)
    return pset


def generer(sortie: Path) -> Path:
    modele = ifcopenshell.file(schema="IFC4")
    projet = ifcopenshell.api.root.create_entity(
        modele, ifc_class="IfcProject", name="Formation ISO 19650"
    )
    projet.LongName = "Projet pédagogique - Bâtiment de bureaux"
    projet.Phase = "DCE"

    ifcopenshell.api.unit.assign_unit(modele)
    ifcopenshell.api.context.add_context(modele, context_type="Model")

    # --- Structure spatiale : Site > Bâtiment > Niveaux > Espaces -----------
    site = ifcopenshell.api.root.create_entity(modele, ifc_class="IfcSite", name="Parcelle A")
    batiment = ifcopenshell.api.root.create_entity(
        modele, ifc_class="IfcBuilding", name="Bâtiment Bureaux"
    )
    ifcopenshell.api.aggregate.assign_object(modele, products=[site], relating_object=projet)
    ifcopenshell.api.aggregate.assign_object(modele, products=[batiment], relating_object=site)

    niveaux = {}
    for nom, altitude in (("N00", 0.0), ("Etage 1", 3.20)):  # "Etage 1" : erreur volontaire
        niveau = ifcopenshell.api.root.create_entity(
            modele, ifc_class="IfcBuildingStorey", name=nom
        )
        niveau.Elevation = altitude
        ifcopenshell.api.aggregate.assign_object(
            modele, products=[niveau], relating_object=batiment
        )
        niveaux[nom] = niveau

    espaces = [
        ("N00", "RDC-01", "Accueil", 42.5),
        ("N00", "RDC-02", "Local technique CVC", 18.0),
        ("Etage 1", "R+1-01", "Bureau paysager", 85.0),
        ("Etage 1", "R+1-02", "Salle de réunion", 24.0),
        ("Etage 1", "R+1-03", None, 6.5),  # pas de LongName : erreur volontaire
    ]
    for nom_niveau, numero, nom_long, surface in espaces:
        espace = ifcopenshell.api.root.create_entity(modele, ifc_class="IfcSpace", name=numero)
        espace.LongName = nom_long
        ifcopenshell.api.aggregate.assign_object(
            modele, products=[espace], relating_object=niveaux[nom_niveau]
        )
        ajouter_pset(
            modele, espace, "Pset_SpaceCommon", {"Reference": numero, "NetPlannedArea": surface}
        )

    # --- Murs -----------------------------------------------------------------
    murs = [
        ("N00", "MUR-EXT-01", True, "REI 60"),
        ("N00", "MUR-EXT-02", True, "REI 60"),
        ("N00", "MUR-INT-01", False, "EI 30"),
        ("Etage 1", "MUR-EXT-03", True, "REI 60"),
        ("Etage 1", "MUR-EXT-04", True, None),  # pas de FireRating : erreur volontaire
    ]
    for nom_niveau, nom, exterieur, feu in murs:
        mur = creer_element(modele, "IfcWall", nom, niveaux[nom_niveau], PredefinedType="STANDARD")
        proprietes = {"IsExternal": exterieur, "LoadBearing": exterieur}
        if feu:
            proprietes["FireRating"] = feu
        ajouter_pset(modele, mur, "Pset_WallCommon", proprietes)

    # --- Portes ---------------------------------------------------------------
    portes = [
        ("N00", "P-RDC-01", "EI 30"),
        ("N00", "P-RDC-02", "EI 60"),
        ("Etage 1", "P-R+1-01", "EI 30"),
        ("Etage 1", "P-R+1-02", None),  # pas de Pset_DoorCommon : erreur volontaire
    ]
    for nom_niveau, nom, feu in portes:
        porte = creer_element(modele, "IfcDoor", nom, niveaux[nom_niveau], PredefinedType="DOOR")
        porte.OverallHeight = 2.10
        porte.OverallWidth = 0.90
        if feu:
            ajouter_pset(modele, porte, "Pset_DoorCommon", {"FireRating": feu, "IsExternal": False})

    # --- Équipements CVC (avec types, utiles pour COBie Type / Component) -----
    type_bouche = ifcopenshell.api.root.create_entity(
        modele, ifc_class="IfcAirTerminalType", name="Bouche de soufflage 600x600"
    )
    type_bouche.PredefinedType = "DIFFUSER"
    ajouter_pset(
        modele,
        type_bouche,
        "Pset_ManufacturerTypeInformation",
        {"Manufacturer": "AeroDiff", "ModelReference": "AD-600"},
    )

    type_cta = ifcopenshell.api.root.create_entity(
        modele, ifc_class="IfcUnitaryEquipmentType", name="Centrale de traitement d'air 5000 m3/h"
    )
    type_cta.PredefinedType = "AIRHANDLER"
    ajouter_pset(
        modele,
        type_cta,
        "Pset_ManufacturerTypeInformation",
        {"Manufacturer": "ClimaPro", "ModelReference": "CTA-5000"},
    )

    equipements = [
        ("N00", "IfcUnitaryEquipment", type_cta, "CTA-01", "CP-5000-2026-001", "CTA-5000-DF"),
        ("N00", "IfcAirTerminal", type_bouche, "CTA-BS-01", "AD-0001", "AD-600-B"),
        ("Etage 1", "IfcAirTerminal", type_bouche, "CTA-BS-02", "AD-0002", "AD-600-B"),
        ("Etage 1", "IfcAirTerminal", type_bouche, "CTA-BS-03", "AD-0003", None),  # erreur volontaire
    ]
    for nom_niveau, classe, type_ifc, nom, numero_serie, modele_label in equipements:
        equipement = creer_element(modele, classe, nom, niveaux[nom_niveau])
        # Le fabricant est porté par le TYPE : l'occurrence en hérite.
        ifcopenshell.api.type.assign_type(
            modele, related_objects=[equipement], relating_type=type_ifc
        )
        ajouter_pset(modele, equipement, "Pset_ManufacturerOccurrence", {"SerialNumber": numero_serie})
        if modele_label:
            ajouter_pset(
                modele, equipement, "Pset_ManufacturerTypeInformation", {"ModelLabel": modele_label}
            )

    sortie.parent.mkdir(parents=True, exist_ok=True)
    modele.write(str(sortie))
    return sortie


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--sortie", type=Path, default=SORTIE_PAR_DEFAUT, help="Fichier IFC à écrire")
    args = parser.parse_args()
    chemin = generer(args.sortie)
    modele = ifcopenshell.open(str(chemin))
    print(f"IFC écrit : {chemin}")
    for classe in ("IfcBuildingStorey", "IfcSpace", "IfcWall", "IfcDoor", "IfcAirTerminal", "IfcUnitaryEquipment"):
        print(f"  {classe:<22} {len(modele.by_type(classe))}")


if __name__ == "__main__":
    main()
