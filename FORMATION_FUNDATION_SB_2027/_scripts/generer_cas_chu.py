"""Cas complet « CHU hospitalier » (exemple pédagogique) : les dix livrables du projet final.

Produit dans 03_EXEMPLES/Cas_CHU/ :
  - IDS/IFC4X3/*.ids et IDS/IFC2X3/*.ids : exigences contrôlables, validées contre le XSD IDS 1.0 ;
  - IFC_Test/ : un IFC conforme et un IFC fautif par version (sans géométrie) ;
  - Rapports/IFC4X3 et Rapports/IFC2X3 : rapports IfcTester (HTML, JSON, BCF) ;
  - Cas_CHU_Matrices.xlsx : questionnaire, registre, usages, exigences, LOIN, classification,
    dictionnaire, différences IFC 4.3 / IFC2x3, contrôles de cohérence ;
  - Cas_CHU_EIR.docx : l'EIR en dix-huit chapitres, avec les clauses types en annexe ;
  - Cas_CHU_Rapport_Controle.docx : protocole de contrôle et rapport de conformité (résultats réels).

Le CHU est fictif et générique : aucun maître d'ouvrage réel n'est désigné. Toutes les valeurs
techniques sont des exemples pédagogiques. Les classes, types prédéfinis et propriétés IFC ont été
vérifiés dans les schémas IFC4X3_ADD2 et IFC2X3 d'IfcOpenShell 0.9.0.
"""

from __future__ import annotations

import json
from pathlib import Path

import ifcopenshell
import ifcopenshell.api.aggregate
import ifcopenshell.api.material
import ifcopenshell.api.pset
import ifcopenshell.api.root
import ifcopenshell.api.spatial
import ifcopenshell.api.type
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

import controler_ids
from docx_commun import DocumentCours, lire_markdown, markdown_vers_document
from generer_ifc_test import _nouveau_projet

RACINE = Path(__file__).resolve().parent.parent
DOSSIER = RACINE / "03_EXEMPLES" / "Cas_CHU"
SOURCE_EIR = RACINE / "_sources" / "cas_chu" / "eir_chu.md"
VERSIONS = {"IFC4X3": "IFC4X3_ADD2", "IFC2X3": "IFC2X3"}
BPU = "à renseigner depuis le BPU du marché"

# ---------------------------------------------------------------------------------------------
# 1. Données du cas (une seule source pour le classeur, les IDS et l'EIR)
# ---------------------------------------------------------------------------------------------

QUESTIONNAIRE = [
    ("Stratégie", "Quelles décisions le CHU doit-il prendre pendant le projet, puis en exploitation ?", "Direction générale"),
    ("Programme", "Comment vérifiez-vous aujourd'hui les surfaces par unité fonctionnelle (UF) ?", "Direction des projets"),
    ("Sécurité", "Quels contrôles réglementaires planifiez-vous, et à partir de quelles données ?", "Service sécurité"),
    ("Exploitation", "Quels équipements suivez-vous en GMAO ? Quelle codification d'actifs utilisez-vous ?", "Services techniques"),
    ("Continuité", "Quelles informations sur l'alimentation de secours vous manquent lors d'un incident ?", "Services techniques"),
    ("Biomédical", "Quelles informations par local vous faut-il pour installer les équipements biomédicaux ?", "Service biomédical"),
    ("Marchés", "Les quantités de la maquette doivent-elles être rapprochées du BPU ? Sont-elles contractuelles ?", "Service des marchés"),
    ("Outils", "Quelle GMAO, quel format d'import, quelle plateforme documentaire utilisez-vous ?", "Système d'information"),
]

REGISTRE = [
    ("D-01", "Vérifier les surfaces et les affectations des locaux par unité fonctionnelle", "Direction des projets", "APD"),
    ("D-02", "Planifier les contrôles réglementaires de sécurité incendie", "Service sécurité", "DOE"),
    ("D-03", "Démarrer la maintenance des CTA des zones à environnement maîtrisé", "Services techniques", "DOE"),
    ("D-04", "Assurer la continuité électrique : maintenance des groupes électrogènes", "Services techniques", "Réception"),
    ("D-05", "Maintenir les ascenseurs de brancardage", "Services techniques", "Réception"),
    ("D-06", "Créer les actifs en GMAO sans ressaisie", "Services techniques", "Réception"),
    ("D-07", "Rapprocher les métrés des articles du BPU", "Service des marchés", "DCE"),
    ("D-08", "Préparer l'installation des équipements biomédicaux par local", "Service biomédical", "APD, EXE"),
]

USAGES = [
    ("1. Conception architecturale", "Oui", "D-01", "Surfaces et affectations par UF"),
    ("2. Études structurelles", "Oui", "—", "Coordination (pas d'exigence de données dans cet extrait)"),
    ("3. Études MEP", "Oui", "D-03, D-04", "CVC, fluides médicaux, courants forts et secours"),
    ("4. Coordination", "Oui", "—", "Plateau technique dense : coordination indispensable"),
    ("5. Détection des conflits", "Oui", "—", "Blocs opératoires et réanimation"),
    ("6. Quantification", "Oui", "D-07", "Rapprochement BPU ; quantités informatives"),
    ("7. Planification 4D", "Non", "—", "Construction neuve sans contrainte de site en activité (exemple)"),
    ("8. Coûts 5D", "Non", "—", "Suivi des coûts à partir des quantités et du BPU"),
    ("9. Suivi de chantier", "Non", "—", "Suivi traditionnel"),
    ("10. DOE numérique", "Oui", "D-02, D-06", "Modèle tel que construit et documents liés"),
    ("11. Exploitation-maintenance", "Oui", "D-03, D-04, D-05", "Équipements maintenables"),
    ("12. GMAO et patrimoine", "Oui", "D-06", "Import des actifs"),
    ("13. Jumeau numérique", "Non", "—", "Pas de plateforme de supervision reliée au projet"),
]

# id, décision, responsable, objet (IFC 4.3), information, format, jalon, contrôle, critère
EXIGENCES = [
    ("EX-ARC-101", "D-01", "Architecte", "IfcSpace", "Nom, surface nette prévue, code d'unité fonctionnelle", "IFC + tableur", "APD", "IDS-CHU-ARC-001", "100 % des locaux"),
    ("EX-ARC-102", "D-02", "Entreprise menuiserie", "IfcDoor", "Degré coupe-feu (liste fermée)", "IFC", "DOE", "IDS-CHU-ARC-001", "100 % des portes"),
    ("EX-CVC-101", "D-03, D-06", "Entreprise CVC", "IfcUnitaryEquipment AIRHANDLER", "Fabricant, référence, n° de série, date de mise en service, identifiant d'actif", "IFC + tableur", "DOE", "IDS-CHU-CVC-001", "100 % des CTA"),
    ("EX-ELE-101", "D-04, D-06", "Entreprise électricité", "IfcElectricGenerator ENGINEGENERATOR", "Puissance maximale, fabricant, n° de série, identifiant d'actif", "IFC", "Réception", "IDS-CHU-ELE-001", "100 % des groupes"),
    ("EX-ASC-101", "D-05, D-06", "Ascensoriste", "IfcTransportElement ELEVATOR", "Fabricant, n° de série, identifiant d'actif, profondeur utile de cabine", "IFC", "Réception", "IDS-CHU-GEN-001", "100 % des ascenseurs"),
    ("EX-GEN-101", "Qualité", "Tous", "IfcBuildingElementProxy", "Aucun objet générique", "IFC", "Toutes", "IDS-CHU-GEN-001", "Zéro"),
    ("EX-GEN-102", "D-07", "Maîtrise d'œuvre", "Objets métrés", "Code article BPU (propriété du MOA)", "IFC + tableur", "DCE", "Revue", BPU),
    ("EX-BIO-101", "D-08", "Maîtrise d'œuvre", "IfcSpace", "Liste des équipements biomédicaux fixes par local", "Tableur", "APD", "Revue", "100 % des locaux du plateau technique"),
    ("EX-DOC-101", "D-02 à D-06", "Entreprises", "Équipements maintenables", "PV d'essais, notices, certificats liés", "PDF", "DOE", "Revue", "100 % des équipements exigés"),
]

LOIN = [
    ("LOIN-ARC-101", "EX-ARC-101", "IfcSpace", "Conception", "APD", "Architecte", "3D volume, localisé par niveau", "Name, NetPlannedArea, CodeUF", "Aucune"),
    ("LOIN-ARC-102", "EX-ARC-102", "IfcDoor", "Contrôles réglementaires", "DOE", "Entreprise menuiserie", "3D simplifiée, localisée", "FireRating", "PV de classement"),
    ("LOIN-CVC-101", "EX-CVC-101", "CTA", "Maintenance, GMAO", "DOE", "Entreprise CVC", "3D encombrement + zones d'accès", "Manufacturer, ModelReference, SerialNumber, date de mise en service, identifiant d'actif", "Notice, PV de mise en service"),
    ("LOIN-ELE-101", "EX-ELE-101", "Groupe électrogène", "Continuité, GMAO", "Réception", "Entreprise électricité", "3D encombrement + zones d'accès", "MaximumPowerOutput, Manufacturer, SerialNumber, identifiant d'actif", "PV d'essais, notice"),
    ("LOIN-ASC-101", "EX-ASC-101", "Ascenseur", "Maintenance, GMAO", "Réception", "Ascensoriste", "3D gaine et cabine", "Manufacturer, SerialNumber, identifiant d'actif, ClearDepth", "Déclaration de conformité, notice"),
    ("LOIN-BIO-101", "EX-BIO-101", "Local du plateau technique", "Biomédical", "APD", "Maîtrise d'œuvre", "Aucune géométrie supplémentaire", "Liste d'équipements (tableur)", "Fiches techniques des équipements"),
]

CLASSIFICATION = [
    ("Porte battante", "IfcDoor, DOOR", "IfcDoor", "Ss_25_30_20_39 (Uniclass 2015, vérifié le 13/12/2026)", BPU, "non exigé"),
    ("Local", "IfcSpace, SPACE", "IfcSpace", "Code UF du CHU (UF-NNNN, fictif)", BPU, "non exigé"),
    ("Centrale de traitement d'air", "IfcUnitaryEquipment, AIRHANDLER", "IfcEnergyConversionDevice + IfcUnitaryEquipmentType AIRHANDLER", "Pr_60_65_03_87 Supply and return air-handling units (Uniclass 2015, Products v1.44, vérifié le 13/12/2026)", BPU, "CHU-CTA-NNN"),
    ("Groupe électrogène", "IfcElectricGenerator, ENGINEGENERATOR", "IfcEnergyConversionDevice + IfcElectricGeneratorType USERDEFINED (ElementType ENGINEGENERATOR)", "Pr_60_70_65_34 Generator sets (Uniclass 2015, Products v1.44, vérifié le 13/12/2026)", BPU, "CHU-GE-NNN"),
    ("Ascenseur", "IfcTransportElement, ELEVATOR", "IfcTransportElement, OperationType ELEVATOR", "Ss_80_50_60_26 Electric passenger and goods-passenger lift systems (Uniclass 2015, Systems v1.44, vérifié le 13/12/2026)", BPU, "CHU-ASC-NNN"),
]

# id, nom métier, (jeu, nom, type) IFC 4.3, (jeu, nom, type) IFC2x3, valeurs admises, exigence
DICTIONNAIRE = [
    ("PR-ARC-101-01", "Surface nette prévue", ("Pset_SpaceCommon", "NetPlannedArea", "IfcAreaMeasure"), ("Pset_SpaceCommon", "NetPlannedArea", "IfcAreaMeasure"), "> 0", "EX-ARC-101"),
    ("PR-ARC-101-02", "Code d'unité fonctionnelle", ("MOA_Hopital", "CodeUF", "IfcLabel"), ("MOA_Hopital", "CodeUF", "IfcLabel"), "motif UF-NNNN (fictif)", "EX-ARC-101"),
    ("PR-ARC-102-01", "Degré coupe-feu", ("Pset_DoorCommon", "FireRating", "IfcLabel"), ("Pset_DoorCommon", "FireRating", "IfcLabel"), "SANS, EI 30, EI 60, EI 120", "EX-ARC-102"),
    ("PR-CVC-101-01", "Fabricant", ("Pset_ManufacturerTypeInformation", "Manufacturer", "IfcLabel"), ("Pset_ManufacturerTypeInformation", "Manufacturer", "IfcLabel"), "non vide", "EX-CVC-101"),
    ("PR-CVC-101-02", "Référence du modèle", ("Pset_ManufacturerTypeInformation", "ModelReference", "IfcLabel"), ("Pset_ManufacturerTypeInformation", "ModelReference", "IfcLabel"), "non vide", "EX-CVC-101"),
    ("PR-CVC-101-03", "Numéro de série", ("Pset_ManufacturerOccurrence", "SerialNumber", "IfcIdentifier"), ("Pset_ManufacturerOccurrence", "SerialNumber", "IfcIdentifier"), "non vide", "EX-CVC-101"),
    ("PR-CVC-101-04", "Date de mise en service", ("Pset_ConstructionOccurence", "InstallationDate", "IfcDate"), ("MOA_Exploitation", "DateMiseEnService", "IfcLabel"), "date AAAA-MM-JJ", "EX-CVC-101"),
    ("PR-CVC-101-05", "Identifiant d'actif", ("Pset_ConstructionOccurence", "AssetIdentifier", "IfcLabel"), ("MOA_Exploitation", "IdentifiantActif", "IfcLabel"), "motif CHU-CTA-NNN (fictif)", "EX-CVC-101"),
    ("PR-ELE-101-01", "Puissance maximale", ("Pset_ElectricGeneratorTypeCommon", "MaximumPowerOutput", "IfcPowerMeasure"), ("Pset_ElectricGeneratorTypeCommon", "MaximumPowerOutput", "IfcPowerMeasure"), "> 0 (en W)", "EX-ELE-101"),
    ("PR-ELE-101-02", "Fabricant", ("Pset_ManufacturerTypeInformation", "Manufacturer", "IfcLabel"), ("Pset_ManufacturerTypeInformation", "Manufacturer", "IfcLabel"), "non vide", "EX-ELE-101"),
    ("PR-ELE-101-03", "Numéro de série", ("Pset_ManufacturerOccurrence", "SerialNumber", "IfcIdentifier"), ("Pset_ManufacturerOccurrence", "SerialNumber", "IfcIdentifier"), "non vide", "EX-ELE-101"),
    ("PR-ELE-101-04", "Identifiant d'actif", ("Pset_ConstructionOccurence", "AssetIdentifier", "IfcLabel"), ("MOA_Exploitation", "IdentifiantActif", "IfcLabel"), "motif CHU-GE-NNN (fictif)", "EX-ELE-101"),
    ("PR-ASC-101-01", "Fabricant", ("Pset_ManufacturerTypeInformation", "Manufacturer", "IfcLabel"), ("Pset_ManufacturerTypeInformation", "Manufacturer", "IfcLabel"), "non vide", "EX-ASC-101"),
    ("PR-ASC-101-02", "Numéro de série", ("Pset_ManufacturerOccurrence", "SerialNumber", "IfcIdentifier"), ("Pset_ManufacturerOccurrence", "SerialNumber", "IfcIdentifier"), "non vide", "EX-ASC-101"),
    ("PR-ASC-101-03", "Identifiant d'actif", ("Pset_ConstructionOccurence", "AssetIdentifier", "IfcLabel"), ("MOA_Exploitation", "IdentifiantActif", "IfcLabel"), "motif CHU-ASC-NNN (fictif)", "EX-ASC-101"),
    ("PR-ASC-101-04", "Profondeur utile de cabine", ("Pset_TransportElementElevator", "ClearDepth", "IfcPositiveLengthMeasure"), ("Pset_TransportElementElevator", "ClearDepth", "IfcPositiveLengthMeasure"), "> 0 (seuil fixé par le programme)", "EX-ASC-101"),
    ("PR-GEN-102-01", "Code article BPU", ("MOA_Marche", "CodeArticleBPU", "IfcLabel"), ("MOA_Marche", "CodeArticleBPU", "IfcLabel"), BPU, "EX-GEN-102"),
]

DIFFERENCES = [
    ("CTA", "IfcUnitaryEquipment, AIRHANDLER", "IfcEnergyConversionDevice typé par un IfcUnitaryEquipmentType AIRHANDLER"),
    ("Groupe électrogène", "IfcElectricGenerator, ENGINEGENERATOR", "IfcEnergyConversionDevice typé par un IfcElectricGeneratorType ; en IFC2x3 ce type n'a que USERDEFINED/NOTDEFINED (ENGINEGENERATOR apparaît à partir d'IFC4) : convention validée, ElementType = ENGINEGENERATOR"),
    ("Ascenseur", "IfcTransportElement, PredefinedType ELEVATOR", "IfcTransportElement, attribut OperationType ELEVATOR (contrôlé par une facette attribute) ; l'attribut devient PredefinedType à partir d'IFC4"),
    ("Porte", "IfcDoor, DOOR", "IfcDoor sans type prédéfini"),
    ("Date de mise en service", "Pset_ConstructionOccurence.InstallationDate (IfcDate)", "Absente : MOA_Exploitation.DateMiseEnService (texte AAAA-MM-JJ)"),
    ("Identifiant d'actif", "Pset_ConstructionOccurence.AssetIdentifier", "Absent : MOA_Exploitation.IdentifiantActif"),
    ("Puissance du groupe", "Pset_ElectricGeneratorTypeCommon sur l'occurrence ou le type", "Pset_ElectricGeneratorTypeCommon sur le type seulement"),
    ("Profondeur de cabine", "Pset_TransportElementElevator.ClearDepth", "Identique"),
    ("Surface des locaux", "Pset_SpaceCommon.NetPlannedArea", "Identique"),
]

# ---------------------------------------------------------------------------------------------
# 2. Fichiers IDS (IFC 4.3 et IFC2X3)
# ---------------------------------------------------------------------------------------------

ENTETE_IDS = """<?xml version="1.0" encoding="UTF-8"?>
<!--
  Cas complet CHU hospitalier (exemple pédagogique, CHU fictif et générique) — version {version}.
  {note}
-->
<ids:ids xmlns:ids="http://standards.buildingsmart.org/IDS" xmlns:xs="http://www.w3.org/2001/XMLSchema"
         xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
         xsi:schemaLocation="http://standards.buildingsmart.org/IDS http://standards.buildingsmart.org/IDS/1.0/ids.xsd">
  <ids:info>
    <ids:title>{titre}</ids:title>
    <ids:version>1.0</ids:version>
    <ids:description>Exemple pédagogique du cours EIR : cas CHU.</ids:description>
    <ids:date>2026-12-13</ids:date>
    <ids:milestone>{jalon}</ids:milestone>
  </ids:info>
  <ids:specifications>
{specs}
  </ids:specifications>
</ids:ids>
"""


def _r(base: str, corps: str) -> str:
    return f'<xs:restriction base="xs:{base}">{corps}</xs:restriction>'


def _motif(m: str) -> str:
    return _r("string", f'<xs:pattern value="{m}"/>')


POSITIF = _r("double", '<xs:minExclusive value="0"/>')
DATE = _motif("[0-9]{4}-[0-9]{2}-[0-9]{2}")
DEGRES = _r("string", "".join(f'<xs:enumeration value="{v}"/>' for v in ("SANS", "EI 30", "EI 60", "EI 120")))


def _prop(pset: str, nom: str, dt: str, valeur: str = "") -> str:
    v = f"\n          <ids:value>{valeur}</ids:value>" if valeur else ""
    return (f'        <ids:property dataType="{dt}" cardinality="required">\n'
            f"          <ids:propertySet><ids:simpleValue>{pset}</ids:simpleValue></ids:propertySet>\n"
            f"          <ids:baseName><ids:simpleValue>{nom}</ids:simpleValue></ids:baseName>{v}\n"
            "        </ids:property>")


def _entite(nom: str, type_predefini: str | None = None) -> str:
    t = (f"\n          <ids:predefinedType><ids:simpleValue>{type_predefini}</ids:simpleValue></ids:predefinedType>"
         if type_predefini else "")
    return f"        <ids:entity>\n          <ids:name><ids:simpleValue>{nom}</ids:simpleValue></ids:name>{t}\n        </ids:entity>"


def _attribut(nom: str, valeur: str | None = None) -> str:
    v = f"\n          <ids:value><ids:simpleValue>{valeur}</ids:simpleValue></ids:value>" if valeur else ""
    return f"        <ids:attribute>\n          <ids:name><ids:simpleValue>{nom}</ids:simpleValue></ids:name>{v}\n        </ids:attribute>"


def _spec(nom: str, ident: str, version: str, applicabilite: list[str], exigences: list[str],
          mini: str = "1", maxi: str = "unbounded") -> str:
    req = ("\n      <ids:requirements>\n" + "\n".join(exigences) + "\n      </ids:requirements>") if exigences else ""
    return (f'    <ids:specification name="{nom}" ifcVersion="{version}" identifier="{ident}">\n'
            f'      <ids:applicability minOccurs="{mini}" maxOccurs="{maxi}">\n' + "\n".join(applicabilite) +
            f"\n      </ids:applicability>{req}\n    </ids:specification>")


def fichiers_ids(variante: str) -> dict[str, dict]:
    v = VERSIONS[variante]
    x3 = variante == "IFC2X3"
    actif = (lambda motif: _prop("MOA_Exploitation", "IdentifiantActif", "IFCLABEL", _motif(motif))) if x3 else \
            (lambda motif: _prop("Pset_ConstructionOccurence", "AssetIdentifier", "IFCLABEL", _motif(motif)))
    fabricant = _prop("Pset_ManufacturerTypeInformation", "Manufacturer", "IFCLABEL")
    serie = _prop("Pset_ManufacturerOccurrence", "SerialNumber", "IFCIDENTIFIER")
    return {
        "IDS-CHU-ARC-001_Locaux_et_portes.ids": dict(
            titre=f"IDS-CHU-ARC-001 Locaux et portes ({variante})", jalon="APD et DOE",
            note=("IFC2X3 : IfcDoor sans type prédéfini." if x3 else "Référence du cours : IFC 4.3."),
            specs="\n".join([
                _spec("EX-ARC-101 Locaux : surface et unité fonctionnelle", "IDS-CHU-ARC-101", v, [_entite("IFCSPACE")],
                      [_attribut("Name"), _prop("Pset_SpaceCommon", "NetPlannedArea", "IFCAREAMEASURE", POSITIF),
                       _prop("MOA_Hopital", "CodeUF", "IFCLABEL", _motif("UF-[0-9]{4}"))]),
                _spec("EX-ARC-102 Degré coupe-feu des portes", "IDS-CHU-ARC-102", v,
                      [_entite("IFCDOOR", None if x3 else "DOOR")],
                      [_prop("Pset_DoorCommon", "FireRating", "IFCLABEL", DEGRES)]),
            ])),
        "IDS-CHU-CVC-001_CTA_zones_maitrisees.ids": dict(
            titre=f"IDS-CHU-CVC-001 CTA des zones a environnement maitrise ({variante})", jalon="DOE",
            note=("IFC2X3 : CTA = IfcEnergyConversionDevice typé AIRHANDLER ; date et identifiant dans MOA_Exploitation."
                  if x3 else "Référence du cours : IFC 4.3."),
            specs=_spec("EX-CVC-101 Données GMAO des CTA", "IDS-CHU-CVC-101", v,
                        [_entite("IFCENERGYCONVERSIONDEVICE" if x3 else "IFCUNITARYEQUIPMENT", "AIRHANDLER")],
                        [fabricant, _prop("Pset_ManufacturerTypeInformation", "ModelReference", "IFCLABEL"), serie,
                         _prop("MOA_Exploitation", "DateMiseEnService", "IFCLABEL", DATE) if x3 else
                         _prop("Pset_ConstructionOccurence", "InstallationDate", "IFCDATE"),
                         actif("CHU-CTA-[0-9]{3}")])),
        "IDS-CHU-ELE-001_Groupes_electrogenes.ids": dict(
            titre=f"IDS-CHU-ELE-001 Groupes electrogenes ({variante})", jalon="Reception",
            note=("IFC2X3 : IfcElectricGenerator n'existe pas ; groupe = IfcEnergyConversionDevice typé par un "
                  "IfcElectricGeneratorType USERDEFINED dont l'ElementType vaut ENGINEGENERATOR (convention du cas)."
                  if x3 else "Référence du cours : IFC 4.3."),
            specs=_spec("EX-ELE-101 Groupes électrogènes", "IDS-CHU-ELE-101", v,
                        [_entite("IFCENERGYCONVERSIONDEVICE" if x3 else "IFCELECTRICGENERATOR", "ENGINEGENERATOR")],
                        [_prop("Pset_ElectricGeneratorTypeCommon", "MaximumPowerOutput", "IFCPOWERMEASURE", POSITIF),
                         fabricant, serie, actif("CHU-GE-[0-9]{3}")])),
        "IDS-CHU-GEN-001_Ascenseurs_et_objets_generiques.ids": dict(
            titre=f"IDS-CHU-GEN-001 Ascenseurs et objets generiques ({variante})", jalon="Reception",
            note=("IFC2X3 : l'ascenseur se reconnaît à l'attribut OperationType = ELEVATOR (pas de PredefinedType)."
                  if x3 else "Référence du cours : IFC 4.3."),
            specs="\n".join([
                _spec("EX-ASC-101 Ascenseurs", "IDS-CHU-ASC-101", v,
                      [_entite("IFCTRANSPORTELEMENT"), _attribut("OperationType", "ELEVATOR")] if x3 else
                      [_entite("IFCTRANSPORTELEMENT", "ELEVATOR")],
                      [fabricant, serie, actif("CHU-ASC-[0-9]{3}"),
                       _prop("Pset_TransportElementElevator", "ClearDepth", "IFCPOSITIVELENGTHMEASURE")]),
                _spec("EX-GEN-101 Aucun objet générique", "IDS-CHU-GEN-101", v,
                      [_entite("IFCBUILDINGELEMENTPROXY")], [], mini="0", maxi="0"),
            ])),
    }


def ecrire_ids() -> None:
    for variante in VERSIONS:
        dossier = DOSSIER / "IDS" / variante
        dossier.mkdir(parents=True, exist_ok=True)
        for nom, d in fichiers_ids(variante).items():
            (dossier / nom).write_text(ENTETE_IDS.format(version=variante, **d), encoding="utf-8")


# ---------------------------------------------------------------------------------------------
# 3. IFC de test (sans géométrie)
# ---------------------------------------------------------------------------------------------

def _poser(f, niveau, classe, nom, type_predefini=None, psets=None):
    objet = ifcopenshell.api.root.create_entity(f, ifc_class=classe, name=nom, predefined_type=type_predefini)
    if classe == "IfcSpace":
        ifcopenshell.api.aggregate.assign_object(f, products=[objet], relating_object=niveau)
    else:
        ifcopenshell.api.spatial.assign_container(f, products=[objet], relating_structure=niveau)
    for nom_pset, proprietes in (psets or {}).items():
        pset = ifcopenshell.api.pset.add_pset(f, product=objet, name=nom_pset)
        ifcopenshell.api.pset.edit_pset(f, pset=pset, properties=proprietes)
    return objet


def _type(f, classe, nom, type_predefini, occurrences, psets=None, element_type=None):
    objet_type = ifcopenshell.api.root.create_entity(f, ifc_class=classe, name=nom, predefined_type=type_predefini)
    if element_type:
        objet_type.ElementType = element_type
    for nom_pset, proprietes in (psets or {}).items():
        pset = ifcopenshell.api.pset.add_pset(f, product=objet_type, name=nom_pset)
        ifcopenshell.api.pset.edit_pset(f, pset=pset, properties=proprietes)
    ifcopenshell.api.type.assign_type(f, related_objects=occurrences, relating_type=objet_type)


def maquette(variante: str, conforme: bool) -> ifcopenshell.file:
    x3 = variante == "IFC2X3"
    f, niveau = _nouveau_projet(f"CHU fictif - plateau technique (exemple pedagogique, {variante})", VERSIONS[variante])

    def exploitation(identifiant, date=None):
        if x3:
            d = {"IdentifiantActif": identifiant}
            if date:
                d["DateMiseEnService"] = date
            return {"MOA_Exploitation": d}
        d = {"AssetIdentifier": identifiant}
        if date:
            d["InstallationDate"] = date
        return {"Pset_ConstructionOccurence": d}

    # Locaux (fautif : code UF hors format sur le bloc opératoire)
    for nom, surface, uf in (("Bloc operatoire 01", 42.0, "UF-2101"), ("Box reanimation 01", 24.0, "UF-2301"),
                             ("Chambre 101", 18.5, "UF-3105")):
        code = uf if conforme or not nom.startswith("Bloc") else "BLOC"
        _poser(f, niveau, "IfcSpace", nom, None if x3 else "SPACE",
               {"Pset_SpaceCommon": {"NetPlannedArea": surface}, "MOA_Hopital": {"CodeUF": code}})

    # Portes coupe-feu (fautif : « 1 h » hors liste)
    for i, degre in enumerate(("EI 60", "EI 30"), start=1):
        valeur = degre if conforme or i != 1 else "1 h"
        _poser(f, niveau, "IfcDoor", f"Porte recoupement P0{i}", None if x3 else "DOOR",
               {"Pset_DoorCommon": {"FireRating": valeur}})

    # CTA (fautif : n° de série absent sur la seconde)
    ctas = []
    for i in (1, 2):
        psets = {"Pset_ManufacturerTypeInformation": {"Manufacturer": "Fabricant Exemple", "ModelReference": "CTA-H500"},
                 **exploitation(f"CHU-CTA-00{i}", "2028-03-01")}
        if conforme or i == 1:
            psets["Pset_ManufacturerOccurrence"] = {"SerialNumber": f"CTA-SN-00{i}"}
        ctas.append(_poser(f, niveau, "IfcEnergyConversionDevice" if x3 else "IfcUnitaryEquipment",
                           f"CTA bloc 0{i}", None if x3 else "AIRHANDLER", psets))
    if x3:
        _type(f, "IfcUnitaryEquipmentType", "CTA H500 (exemple)", "AIRHANDLER", ctas)

    # Groupes électrogènes (fautif : identifiant « GE2 » hors format)
    groupes = []
    puissance = {"Pset_ElectricGeneratorTypeCommon": {"MaximumPowerOutput": 1.25e6}}  # 1 250 kW, exemple
    for i in (1, 2):
        identifiant = f"CHU-GE-00{i}" if conforme or i == 1 else "GE2"
        psets = {"Pset_ManufacturerTypeInformation": {"Manufacturer": "Fabricant Exemple"},
                 "Pset_ManufacturerOccurrence": {"SerialNumber": f"GE-SN-00{i}"}, **exploitation(identifiant)}
        if not x3:
            psets.update(puissance)
        groupes.append(_poser(f, niveau, "IfcEnergyConversionDevice" if x3 else "IfcElectricGenerator",
                              f"Groupe electrogene GE{i}", None if x3 else "ENGINEGENERATOR", psets))
    if x3:
        _type(f, "IfcElectricGeneratorType", "Groupe 1250 kW (exemple)", "USERDEFINED", groupes, puissance,
              element_type="ENGINEGENERATOR")

    # Ascenseurs de brancardage (fautif : fabricant absent sur le second)
    for i in (1, 2):
        psets = {"Pset_ManufacturerOccurrence": {"SerialNumber": f"ASC-SN-00{i}"},
                 "Pset_TransportElementElevator": {"ClearDepth": 2.6},
                 **exploitation(f"CHU-ASC-00{i}")}
        if conforme or i == 1:
            psets["Pset_ManufacturerTypeInformation"] = {"Manufacturer": "Fabricant Exemple"}
        asc = _poser(f, niveau, "IfcTransportElement", f"Ascenseur brancards A{i}", None if x3 else "ELEVATOR", psets)
        if x3:
            asc.OperationType = "ELEVATOR"

    if not conforme:  # fautif : un objet générique
        _poser(f, niveau, "IfcBuildingElementProxy", "Equipement non classe")
    return f


def ecrire_ifc() -> list[Path]:
    dossier = DOSSIER / "IFC_Test"
    dossier.mkdir(parents=True, exist_ok=True)
    chemins = []
    for variante in VERSIONS:
        for conforme in (True, False):
            chemin = dossier / f"Cas_CHU_{variante}_{'conforme' if conforme else 'fautif'}.ifc"
            maquette(variante, conforme).write(str(chemin))
            chemins.append(chemin)
    return chemins


# ---------------------------------------------------------------------------------------------
# 4. Contrôle (validation XSD + IfcTester)
# ---------------------------------------------------------------------------------------------

def controler() -> list[dict]:
    lignes = []
    for variante in VERSIONS:
        for chemin_ids in sorted((DOSSIER / "IDS" / variante).glob("*.ids")):
            for etat in ("conforme", "fautif"):
                chemin_ifc = DOSSIER / "IFC_Test" / f"Cas_CHU_{variante}_{etat}.ifc"
                resultat = controler_ids.controler(chemin_ids, chemin_ifc, DOSSIER / "Rapports" / variante)
                for s in resultat["specifications"]:
                    echecs = []
                    for r in s["requirements"]:
                        for e in r["failed_entities"]:
                            echecs.append(f"{e['name']} : {e.get('reason', '')}")
                    if not s["status"] and not echecs and s.get("cardinality") == "prohibited":
                        echecs.append("présence interdite d'un objet de cette classe")
                    lignes.append({"variante": variante, "ids": chemin_ids.name, "ifc": chemin_ifc.name,
                                   "specification": s["name"], "statut": "Conforme" if s["status"] else "Non conforme",
                                   "controles": s.get("total_applicable", 0), "conformes": s.get("total_applicable_pass", 0),
                                   "non_conformes": s.get("total_applicable_fail", 0), "echecs": echecs})
    (DOSSIER / "Rapports").mkdir(parents=True, exist_ok=True)
    (DOSSIER / "Rapports" / "Synthese_controles.json").write_text(
        json.dumps(lignes, ensure_ascii=False, indent=1), encoding="utf-8")
    return lignes


# ---------------------------------------------------------------------------------------------
# 5. Classeur Excel
# ---------------------------------------------------------------------------------------------

ENTETE = PatternFill("solid", fgColor="1F3A5F")


def _feuille(wb, titre, colonnes, lignes, largeurs):
    ws = wb.create_sheet(titre)
    ws.append(colonnes)
    for ligne in lignes:
        ws.append(list(ligne))
    for i, c in enumerate(ws[1], start=1):
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = ENTETE
        ws.column_dimensions[get_column_letter(i)].width = largeurs[i - 1] if i <= len(largeurs) else 18
    for row in ws.iter_rows(min_row=1):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "A2"
    return ws


def ecrire_classeur(resultats: list[dict]) -> Path:
    wb = Workbook()
    lisez = wb.active
    lisez.title = "Lisez-moi"
    for ligne in [
        ["Cas complet CHU hospitalier — exemple pédagogique du cours EIR"],
        ["CHU fictif et générique : aucun maître d'ouvrage réel n'est désigné."],
        ["Toutes les valeurs techniques sont des exemples pédagogiques."],
        ["Classes et propriétés IFC vérifiées dans IFC4X3_ADD2 et IFC2X3 (IfcOpenShell 0.9.0, 13/12/2026)."],
        ["Codes BPU : « à renseigner depuis le BPU du marché ». Codes Uniclass : seuls les codes vérifiés sur uniclass.thenbs.com (13/12/2026) sont cités."],
        ["Feuille Controles : vérifications de cohérence calculées par formules."],
    ]:
        lisez.append(ligne)
    lisez.column_dimensions["A"].width = 110

    _feuille(wb, "Questionnaire", ["Thème", "Question au maître d'ouvrage", "Interlocuteur"], QUESTIONNAIRE, [16, 80, 26])
    _feuille(wb, "Registre", ["ID", "Décision", "Utilisateur", "Jalon"], REGISTRE, [8, 70, 26, 14])
    _feuille(wb, "Usages", ["Usage", "Retenu", "Décisions servies", "Justification"], USAGES, [32, 9, 18, 60])
    _feuille(wb, "Exigences", ["ID", "Décision", "Responsable", "Objet (IFC 4.3)", "Information", "Format", "Jalon",
                               "Contrôle", "Critère"], EXIGENCES, [12, 12, 20, 30, 45, 14, 11, 18, 24])
    _feuille(wb, "LOIN", ["ID LOIN", "Exigence", "Objet", "Usage", "Jalon", "Producteur", "Géométrie",
                          "Alphanumérique", "Documentation"], LOIN, [14, 12, 22, 22, 11, 20, 28, 40, 26])
    _feuille(wb, "Classification", ["Objet", "Classe IFC 4.3", "Classe IFC2x3", "Classification", "Code article BPU",
                                    "Identifiant d'actif (format)"], CLASSIFICATION, [26, 30, 40, 40, 32, 22])
    _feuille(wb, "Dictionnaire", ["ID", "Nom métier", "Jeu IFC 4.3", "Nom IFC 4.3", "Type IFC 4.3", "Jeu IFC2x3",
                                  "Nom IFC2x3", "Type IFC2x3", "Valeurs admises", "Exigence"],
             [(i, n, *a, *b, v, e) for i, n, a, b, v, e in DICTIONNAIRE], [15, 26, 30, 20, 24, 30, 20, 24, 30, 12])
    _feuille(wb, "Differences_IFC2x3", ["Sujet", "IFC 4.3 (référence)", "IFC2x3 (variante)"], DIFFERENCES, [24, 45, 70])
    _feuille(wb, "Resultats_controle", ["Version", "IDS", "IFC", "Spécification", "Contrôlés", "Conformes",
                                        "Non conformes", "Statut", "Anomalies"],
             [(r["variante"], r["ids"], r["ifc"], r["specification"], r["controles"], r["conformes"],
               r["non_conformes"], r["statut"], " | ".join(r["echecs"])) for r in resultats],
             [9, 40, 30, 40, 10, 10, 12, 13, 70])

    ctl = wb.create_sheet("Controles")
    ctl.append(["Vérification", "Résultat", "Attendu"])
    n_ex = len(EXIGENCES) + 1
    n_dic = len(DICTIONNAIRE) + 1
    n_loin = len(LOIN) + 1
    verifs = [
        ("Exigences sans contrôle", f'=COUNTBLANK(Exigences!H2:H{n_ex})', 0),
        ("Exigences sans jalon", f'=COUNTBLANK(Exigences!G2:G{n_ex})', 0),
        ("Propriétés du dictionnaire rattachées à une exigence inexistante",
         f'=SUMPRODUCT(--(COUNTIF(Exigences!A2:A{n_ex},Dictionnaire!J2:J{n_dic})=0))', 0),
        ("Lignes LOIN rattachées à une exigence inexistante",
         f'=SUMPRODUCT(--(COUNTIF(Exigences!A2:A{n_ex},LOIN!B2:B{n_loin})=0))', 0),
        ("Propriétés du dictionnaire sans exigence", f'=COUNTBLANK(Dictionnaire!J2:J{n_dic})', 0),
        ("Spécifications en échec sur les IFC conformes",
         f'=COUNTIFS(Resultats_controle!C:C,"*conforme.ifc",Resultats_controle!H:H,"Non conforme")', 0),
        ("Spécifications conformes sur les IFC fautifs",
         f'=COUNTIFS(Resultats_controle!C:C,"*fautif.ifc",Resultats_controle!H:H,"Conforme")', 0),
    ]
    for v in verifs:
        ctl.append(list(v))
    for c in ctl[1]:
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = ENTETE
    ctl.column_dimensions["A"].width = 70
    chemin = DOSSIER / "Cas_CHU_Matrices.xlsx"
    wb.save(chemin)
    return chemin


# ---------------------------------------------------------------------------------------------
# 6. Documents Word : EIR et rapport de contrôle
# ---------------------------------------------------------------------------------------------

def _table_md(colonnes, lignes) -> list[str]:
    def propre(x):
        return str(x).replace("|", "/")
    return (["| " + " | ".join(colonnes) + " |", "| " + " | ".join("---" for _ in colonnes) + " |"]
            + ["| " + " | ".join(propre(x) for x in l) + " |" for l in lignes] + [""])


def ecrire_eir() -> Path:
    meta, lignes = lire_markdown(SOURCE_EIR)
    remplacements = {
        "{{REGISTRE}}": _table_md(["ID", "Décision", "Utilisateur", "Jalon"], REGISTRE),
        "{{USAGES}}": _table_md(["Usage", "Retenu", "Décisions", "Justification"], USAGES),
        "{{EXIGENCES}}": _table_md(["ID", "Décision", "Responsable", "Objet", "Information", "Jalon", "Contrôle", "Critère"],
                                   [(a, b, c, d, e, g, h, i) for a, b, c, d, e, f, g, h, i in EXIGENCES]),
        "{{LOIN}}": _table_md(["ID", "Exigence", "Objet", "Jalon", "Géométrie", "Alphanumérique", "Documentation"],
                              [(a, b, c, e, g, h, i) for a, b, c, d, e, f, g, h, i in LOIN]),
        "{{CLASSIFICATION}}": _table_md(["Objet", "IFC 4.3", "IFC2x3", "Classification", "BPU", "Identifiant d'actif"],
                                        CLASSIFICATION),
        "{{DICTIONNAIRE}}": _table_md(["ID", "Nom", "IFC 4.3", "IFC2x3", "Valeurs", "Exigence"],
                                      [(i, n, f"{a[0]}.{a[1]} ({a[2]})", f"{b[0]}.{b[1]} ({b[2]})", v, e)
                                       for i, n, a, b, v, e in DICTIONNAIRE]),
        "{{DIFFERENCES}}": _table_md(["Sujet", "IFC 4.3", "IFC2x3"], DIFFERENCES),
    }
    sortie = []
    for l in lignes:
        sortie.extend(remplacements.get(l.strip(), [l]))
    doc = DocumentCours(meta["titre"], meta["sous_titre"], meta["version"])
    doc.page_de_garde()
    doc.table_des_matieres()
    markdown_vers_document(sortie, doc)
    return doc.enregistrer(DOSSIER / "Cas_CHU_EIR.docx")


def ecrire_rapport(resultats: list[dict]) -> Path:
    doc = DocumentCours("CHU — Protocole et rapport de contrôle",
                        "Contrôle automatique des livraisons IFC du cas CHU (exemple pédagogique)",
                        "1.0 — cas complet CHU")
    doc.page_de_garde()
    doc.table_des_matieres()
    md = [
        "# Protocole de contrôle", "",
        "> [Exemple pédagogique] CHU fictif. Le protocole applique le chapitre 14 de l'EIR du cas.", "",
        "1. Réception de la livraison IFC dans l'état « partagé » du CDE ; vérification du nom, du jalon et de la version IFC (4.3 ou 2x3).",
        "2. Chargement des IDS de la même version IFC que le fichier (dossier IDS/IFC4X3 ou IDS/IFC2X3).",
        "3. Validation des IDS contre le schéma XSD IDS 1.0, puis contrôle avec IfcTester 0.9.0.",
        "4. Production des rapports HTML et JSON et du fichier BCF des anomalies (dossier Rapports).",
        "5. Revue manuelle des exigences non couvertes par IDS : EX-GEN-102 (code BPU), EX-BIO-101 (équipements biomédicaux), EX-DOC-101 (documents liés).",
        "6. Décision : accepté, accepté avec réserves ou refusé ; délai de correction de dix jours ouvrés (exemple).", "",
        "## Moyens", "",
        *_table_md(["Élément", "Valeur"], [
            ("Outil", "IfcTester 0.9.0 (IfcOpenShell 0.9.0)"), ("Schéma IDS", "IDS 1.0, XSD officiel buildingSMART"),
            ("Versions IFC contrôlées", "IFC4X3_ADD2 (référence) et IFC2X3 (variante)"),
            ("Fichiers contrôlés", "IFC_Test/Cas_CHU_<version>_conforme.ifc et _fautif.ifc"), ("Date", "13/12/2026")]),
        "# Rapport de conformité", "",
        "Résultats réels produits par le script _scripts/generer_cas_chu.py. Sur les fichiers conformes, toutes les "
        "spécifications doivent être conformes ; sur les fichiers fautifs, chacune doit échouer.", "",
    ]
    for variante in VERSIONS:
        md += [f"## Version {variante}", ""]
        md += _table_md(["IFC", "Spécification", "Contrôlés", "Conformes", "Non conformes", "Statut"],
                        [(r["ifc"], r["specification"], r["controles"], r["conformes"], r["non_conformes"], r["statut"])
                         for r in resultats if r["variante"] == variante])
        md += [f"### Anomalies détectées ({variante}, fichier fautif)", ""]
        md += _table_md(["Spécification", "Objet : raison donnée par IfcTester"],
                        [(r["specification"], " ; ".join(r["echecs"]) or "—")
                         for r in resultats if r["variante"] == variante and "fautif" in r["ifc"]])
    md += ["# Décision (exemple)", "",
           "« Livraison DOE du [date] : refusée pour non-conformité aux exigences EX-ARC-101, EX-ARC-102, EX-CVC-101, "
           "EX-ELE-101, EX-ASC-101 et EX-GEN-101 (seuil 100 %, zéro objet générique). Livraison corrigée attendue sous "
           "dix jours ouvrés. Rapports et fichier BCF joints. »", ""]
    markdown_vers_document(md, doc)
    return doc.enregistrer(DOSSIER / "Cas_CHU_Rapport_Controle.docx")


def generer() -> dict:
    DOSSIER.mkdir(parents=True, exist_ok=True)
    ecrire_ids()
    ecrire_ifc()
    resultats = controler()
    return {"classeur": ecrire_classeur(resultats), "eir": ecrire_eir(), "rapport": ecrire_rapport(resultats),
            "resultats": resultats}


if __name__ == "__main__":
    sortie = generer()
    for r in sortie["resultats"]:
        print(r["variante"], r["ifc"], r["specification"], r["statut"], r["echecs"])
    print(sortie["classeur"], sortie["eir"], sortie["rapport"], sep="\n")
