"""Crée les fichiers IFC de test des cas A et B (version conforme et version fautive).

Référence : IFC 4.3 (IFC4X3_ADD2). Variante : IFC2X3, pour les fichiers IDS du dossier
IDS_Exemples_IFC2X3 (mêmes exigences, traduites avec les classes et propriétés d'IFC2x3).

Les maquettes sont volontairement minimales (sans géométrie) : elles servent à tester
les fichiers IDS, pas à représenter un projet. Toutes les valeurs sont des exemples
pédagogiques ; aucune n'est une prescription technique.
"""

from pathlib import Path

import ifcopenshell
import ifcopenshell.api.aggregate
import ifcopenshell.api.classification
import ifcopenshell.api.context
import ifcopenshell.api.material
import ifcopenshell.api.owner
import ifcopenshell.api.owner.settings
import ifcopenshell.api.project
import ifcopenshell.api.pset
import ifcopenshell.api.root
import ifcopenshell.api.spatial
import ifcopenshell.api.type
import ifcopenshell.api.unit

RACINE = Path(__file__).resolve().parent.parent
DOSSIER = RACINE / "04_IDS" / "Fichiers_IFC_Test"


_UTILISATEUR_PAR_DEFAUT = ifcopenshell.api.owner.settings.get_user
_APPLICATION_PAR_DEFAUT = ifcopenshell.api.owner.settings.get_application


def _historique(f) -> None:
    """IFC2X3 impose un historique (OwnerHistory) sur chaque objet : on déclare un auteur fictif."""
    personne = ifcopenshell.api.owner.add_person(f, identification="FORMATION", family_name="Formation", given_name="EIR")
    organisme = ifcopenshell.api.owner.add_organisation(f, identification="FORMATION", name="Formation EIR (exemple)")
    auteur = ifcopenshell.api.owner.add_person_and_organisation(f, person=personne, organisation=organisme)
    application = ifcopenshell.api.owner.add_application(f)
    ifcopenshell.api.owner.settings.get_user = lambda _f: auteur
    ifcopenshell.api.owner.settings.get_application = lambda _f: application


def _nouveau_projet(nom: str, version: str = "IFC4X3_ADD2"):
    f = ifcopenshell.api.project.create_file(version=version)
    if version == "IFC2X3":
        _historique(f)
    else:  # IFC4 et suivants : historique facultatif, on revient au réglage par défaut
        ifcopenshell.api.owner.settings.get_user = _UTILISATEUR_PAR_DEFAUT
        ifcopenshell.api.owner.settings.get_application = _APPLICATION_PAR_DEFAUT
    projet = ifcopenshell.api.root.create_entity(f, ifc_class="IfcProject", name=nom)
    ifcopenshell.api.unit.assign_unit(f)  # unités SI par défaut (mètre, volt, watt...)
    ifcopenshell.api.context.add_context(f, context_type="Model")
    site = ifcopenshell.api.root.create_entity(f, ifc_class="IfcSite", name="Site")
    batiment = ifcopenshell.api.root.create_entity(f, ifc_class="IfcBuilding", name=nom)
    niveau = ifcopenshell.api.root.create_entity(f, ifc_class="IfcBuildingStorey", name="RDC")
    ifcopenshell.api.aggregate.assign_object(f, products=[site], relating_object=projet)
    ifcopenshell.api.aggregate.assign_object(f, products=[batiment], relating_object=site)
    ifcopenshell.api.aggregate.assign_object(f, products=[niveau], relating_object=batiment)
    return f, niveau


def _objet(f, niveau, classe, nom, type_predefini=None, psets=None):
    objet = ifcopenshell.api.root.create_entity(f, ifc_class=classe, name=nom, predefined_type=type_predefini)
    ifcopenshell.api.spatial.assign_container(f, products=[objet], relating_structure=niveau)
    for nom_pset, proprietes in (psets or {}).items():
        pset = ifcopenshell.api.pset.add_pset(f, product=objet, name=nom_pset)
        ifcopenshell.api.pset.edit_pset(f, pset=pset, properties=proprietes)
    return objet


def _type(f, classe, nom, type_predefini, occurrences, psets=None):
    """Objet type (ex. IfcTransformerType) affecté à des occurrences ; ses jeux de propriétés sont hérités."""
    objet_type = ifcopenshell.api.root.create_entity(f, ifc_class=classe, name=nom, predefined_type=type_predefini)
    for nom_pset, proprietes in (psets or {}).items():
        pset = ifcopenshell.api.pset.add_pset(f, product=objet_type, name=nom_pset)
        ifcopenshell.api.pset.edit_pset(f, pset=pset, properties=proprietes)
    ifcopenshell.api.type.assign_type(f, related_objects=occurrences, relating_type=objet_type)
    return objet_type


def _classer(f, systeme, objet, code, libelle):
    reference = ifcopenshell.api.classification.add_reference(
        f, products=[objet], identification=code, name=libelle, classification=systeme)
    return reference


def cas_a(conforme: bool) -> ifcopenshell.file:
    """Cas A, bâtiment tertiaire : portes, murs, poutres, poteaux, CTA."""
    f, niveau = _nouveau_projet("Cas A - Siege administratif (exemple pedagogique)")
    systeme = ifcopenshell.api.classification.add_classification(f, classification="CLASSIF_MOA_EXEMPLE")

    for i, degre in enumerate(["EI 30", "EI 60", "SANS"], start=1):
        valeur = degre if conforme or i != 2 else "60 minutes"  # fautif : hors liste
        _objet(f, niveau, "IfcDoor", f"Porte P0{i}", "DOOR", {"Pset_DoorCommon": {"FireRating": valeur}})

    for i in (1, 2):
        mur = _objet(f, niveau, "IfcWall", f"Mur M0{i}", "STANDARD",
                     {"Pset_WallCommon": {"LoadBearing": i == 1, "IsExternal": True}})
        if conforme or i == 1:  # fautif : le second mur n'est pas classé
            _classer(f, systeme, mur, f"ARC-MUR-0{i}", "Mur exterieur (classification fictive)")

    _objet(f, niveau, "IfcBeam", "Poutre B01", "BEAM",
           {"Pset_BeamCommon": {"LoadBearing": True},
            "Pset_ConcreteElementGeneral": {"StrengthClass": "C25/30" if conforme else "B25"}})
    poteau_psets = {"Pset_ColumnCommon": {"LoadBearing": True}}
    if conforme:  # fautif : classe de résistance absente
        poteau_psets["Pset_ConcreteElementGeneral"] = {"StrengthClass": "C30/37"}
    _objet(f, niveau, "IfcColumn", "Poteau C01", "COLUMN", poteau_psets)

    cta = {"Pset_ManufacturerTypeInformation": {"Manufacturer": "Fabricant Exemple", "ModelReference": "CTA-X200"},
           "Pset_ManufacturerOccurrence": {"SerialNumber": "SN-0001"},
           "Pset_ConstructionOccurence": {"InstallationDate": "2027-06-15"}}
    if not conforme:  # fautif : numéro de série manquant
        del cta["Pset_ManufacturerOccurrence"]
    _objet(f, niveau, "IfcUnitaryEquipment", "CTA 01", "AIRHANDLER", cta)

    if not conforme:  # fautif : un objet générique non typé
        _objet(f, niveau, "IfcBuildingElementProxy", "Objet sans classe")
    return f


def cas_b(conforme: bool) -> ifcopenshell.file:
    """Cas B, poste source HT/MT générique : transformateurs, semelles, charpente métallique."""
    f, niveau = _nouveau_projet("Cas B - Poste source HT/MT (exemple pedagogique)")

    for i in (1, 2):
        identifiant = f"PS-XYZ-TR-00{i}" if conforme or i == 1 else "TR2"  # fautif : identifiant hors format
        # fautif : notation courante « YNd11 » absente de la liste fermée IFC 4.3 (valeur attendue : YD11)
        couplage = "YD11" if conforme or i == 1 else "YNd11"
        psets = {
            "Pset_TransformerTypeCommon": {
                "PrimaryVoltage": 60000.0, "SecondaryVoltage": 22000.0,
                "MaximumApparentPower": 40e6, "TransformerVectorGroup": couplage},
            "Pset_ManufacturerTypeInformation": {"Manufacturer": "Fabricant Exemple"},
            "Pset_ManufacturerOccurrence": {"SerialNumber": f"TR-SN-00{i}"},
            "Pset_ConstructionOccurence": {"AssetIdentifier": identifiant},
        }
        _objet(f, niveau, "IfcTransformer", f"Transformateur TR{i}", "VOLTAGE", psets)

    _objet(f, niveau, "IfcFooting", "Semelle S01", "PAD_FOOTING" if conforme else "STRIP_FOOTING",
           {"Pset_FootingCommon": {"LoadBearing": True}})

    acier = ifcopenshell.api.material.add_material(f, name="Acier S355 (exemple)")
    for i in (1, 2):
        membre = _objet(f, niveau, "IfcMember", f"Portique M0{i}", "MEMBER",
                        {"Pset_MemberCommon": {"Span": 12.0}} if conforme or i == 1 else {})
        ifcopenshell.api.material.assign_material(f, products=[membre], material=acier)
    return f


def cas_a_ifc2x3(conforme: bool) -> ifcopenshell.file:
    """Cas A en IFC2X3. Différences : pas de type prédéfini sur portes, murs, poutres et poteaux ;
    classe de résistance dans un jeu propre au MOA ; CTA = IfcEnergyConversionDevice typé AIRHANDLER."""
    f, niveau = _nouveau_projet("Cas A - Siege administratif (exemple pedagogique, IFC2X3)", "IFC2X3")
    systeme = ifcopenshell.api.classification.add_classification(f, classification="CLASSIF_MOA_EXEMPLE")

    for i, degre in enumerate(["EI 30", "EI 60", "SANS"], start=1):
        valeur = degre if conforme or i != 2 else "60 minutes"  # fautif : hors liste
        _objet(f, niveau, "IfcDoor", f"Porte P0{i}", psets={"Pset_DoorCommon": {"FireRating": valeur}})

    # Un mur IfcWall et un mur IfcWallStandardCase, classe très courante dans les exports IFC2x3
    for i, classe in ((1, "IfcWall"), (2, "IfcWallStandardCase")):
        mur = _objet(f, niveau, classe, f"Mur M0{i}", psets={"Pset_WallCommon": {"LoadBearing": i == 1, "IsExternal": True}})
        if conforme or i == 1:  # fautif : le second mur n'est pas classé
            _classer(f, systeme, mur, f"ARC-MUR-0{i}", "Mur exterieur (classification fictive)")

    _objet(f, niveau, "IfcBeam", "Poutre B01",
           psets={"Pset_BeamCommon": {"LoadBearing": True},
                  "MOA_Beton": {"ClasseResistance": "C25/30" if conforme else "B25"}})
    poteau_psets = {"Pset_ColumnCommon": {"LoadBearing": True}}
    if conforme:  # fautif : classe de résistance absente
        poteau_psets["MOA_Beton"] = {"ClasseResistance": "C30/37"}
    _objet(f, niveau, "IfcColumn", "Poteau C01", psets=poteau_psets)

    cta_psets = {"Pset_ManufacturerTypeInformation": {"Manufacturer": "Fabricant Exemple", "ModelReference": "CTA-X200"},
                 "Pset_ManufacturerOccurrence": {"SerialNumber": "SN-0001"},
                 "MOA_Exploitation": {"DateMiseEnService": "2027-06-15"}}
    if not conforme:  # fautif : numéro de série manquant
        del cta_psets["Pset_ManufacturerOccurrence"]
    cta = _objet(f, niveau, "IfcEnergyConversionDevice", "CTA 01", psets=cta_psets)
    _type(f, "IfcUnitaryEquipmentType", "CTA type X200", "AIRHANDLER", [cta])

    if not conforme:  # fautif : un objet générique non typé
        _objet(f, niveau, "IfcBuildingElementProxy", "Objet sans classe")
    return f


def cas_b_ifc2x3(conforme: bool) -> ifcopenshell.file:
    """Cas B en IFC2X3. Différences : transformateur = IfcEnergyConversionDevice typé par un
    IfcTransformerType VOLTAGE qui porte les caractéristiques ; identifiant d'actif dans un jeu propre au MOA."""
    f, niveau = _nouveau_projet("Cas B - Poste source HT/MT (exemple pedagogique, IFC2X3)", "IFC2X3")

    transformateurs = []
    for i in (1, 2):
        identifiant = f"PS-XYZ-TR-00{i}" if conforme or i == 1 else "TR2"  # fautif : identifiant hors format
        transformateurs.append(_objet(f, niveau, "IfcEnergyConversionDevice", f"Transformateur TR{i}", psets={
            "Pset_ManufacturerTypeInformation": {"Manufacturer": "Fabricant Exemple"},
            "Pset_ManufacturerOccurrence": {"SerialNumber": f"TR-SN-00{i}"},
            "MOA_Exploitation": {"IdentifiantActif": identifiant}}))
    _type(f, "IfcTransformerType", "Transformateur 60/22 kV 40 MVA (exemple)", "VOLTAGE", transformateurs,
          {"Pset_TransformerTypeCommon": {"PrimaryVoltage": 60000.0, "SecondaryVoltage": 22000.0,
                                          "MaximumApparentPower": 40e6}})

    _objet(f, niveau, "IfcFooting", "Semelle S01", "PAD_FOOTING" if conforme else "STRIP_FOOTING")

    acier = ifcopenshell.api.material.add_material(f, name="Acier S355 (exemple)")
    for i in (1, 2):
        membre = _objet(f, niveau, "IfcMember", f"Portique M0{i}",
                        psets={"Pset_MemberCommon": {"Span": 12.0}} if conforme or i == 1 else {})
        ifcopenshell.api.material.assign_material(f, products=[membre], material=acier)
    return f


CAS = (("Cas_A_Batiment", cas_a), ("Cas_B_Poste_Source", cas_b),
       ("Cas_A_Batiment_IFC2X3", cas_a_ifc2x3), ("Cas_B_Poste_Source_IFC2X3", cas_b_ifc2x3))


def generer() -> list[Path]:
    DOSSIER.mkdir(parents=True, exist_ok=True)
    chemins = []
    for nom, fabrique in CAS:
        for conforme in (True, False):
            chemin = DOSSIER / f"{nom}_{'conforme' if conforme else 'fautif'}.ifc"
            fabrique(conforme).write(str(chemin))
            chemins.append(chemin)
    return chemins


if __name__ == "__main__":
    for c in generer():
        print(c)
