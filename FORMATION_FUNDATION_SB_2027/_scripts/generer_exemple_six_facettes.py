"""Exemple du module 10 : un IDS qui utilise les six facettes et une expression régulière.

Cas CHU fictif, exigence EX-GMAO-001 : les pompes du système de chauffage doivent être
repérées, codées, classées, décrites par leur matériau et localisées dans un local.

Le script écrit dans 04_IDS/Exemple_Six_Facettes :
- IDS-GMAO-001_Pompes_six_facettes.ids (validé contre le XSD IDS 1.0) ;
- deux IFC de test (conforme et fautif), sans géométrie ;
- les rapports IfcTester (HTML, JSON) et le BCF des écarts du fichier fautif.

Toutes les valeurs sont des exemples pédagogiques. CLASSIF_MOA_EXEMPLE est une classification
fictive du cours (ce n'est ni Uniclass, ni OmniClass, ni un BPU).
"""

from __future__ import annotations

from pathlib import Path

import ifcopenshell
import ifcopenshell.api.aggregate
import ifcopenshell.api.classification
import ifcopenshell.api.group
import ifcopenshell.api.material
import ifcopenshell.api.root
import ifcopenshell.api.spatial
import ifcopenshell.api.system
from ifctester import ids, reporter

import generer_ifc_test as base

RACINE = Path(__file__).resolve().parent.parent
DOSSIER = RACINE / "04_IDS" / "Exemple_Six_Facettes"
NOM_IDS = "IDS-GMAO-001_Pompes_six_facettes.ids"

# Code d'actif du CHU fictif : CHU-B<bâtiment 2 chiffres>-N<niveau 2 chiffres>-<famille 3 lettres>-<numéro 4 chiffres>
MOTIF_CODE_ACTIF = "CHU-B[0-9]{2}-N[0-9]{2}-PMP-[0-9]{4}"
MOTIF_REPERE = "P-[0-9]{2}-[A-Z]"
MOTIF_CLASSE = "CVC-PMP-[0-9]{2}"
MOTIF_MATERIAU = "(Fonte|Acier|Inox).*"
URI_BSDD_ASSET = "https://identifier.buildingsmart.org/uri/buildingsmart/ifc/4.3/prop/AssetIdentifier"

IDS_XML = f"""<?xml version="1.0" encoding="UTF-8"?>
<!--
  Exemple pédagogique du cours EIR (module 10) : les six facettes et une expression régulière.
  EX-GMAO-001 : les pompes du système de chauffage sont prêtes pour la GMAO.
  Généré par _scripts/generer_exemple_six_facettes.py : ne pas modifier à la main.
  CLASSIF_MOA_EXEMPLE est une classification fictive du cours. Le motif du code d'actif est inventé.
-->
<ids:ids xmlns:ids="http://standards.buildingsmart.org/IDS" xmlns:xs="http://www.w3.org/2001/XMLSchema"
         xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
         xsi:schemaLocation="http://standards.buildingsmart.org/IDS http://standards.buildingsmart.org/IDS/1.0/ids.xsd">
  <ids:info>
    <ids:title>IDS-GMAO-001 Pompes de chauffage pretes pour la GMAO</ids:title>
    <ids:version>1.0</ids:version>
    <ids:description>Exemple pédagogique : six facettes, cardinalités et expressions régulières.</ids:description>
    <ids:date>2026-12-14</ids:date>
    <ids:purpose>Import des pompes dans la GMAO du CHU fictif</ids:purpose>
    <ids:milestone>DOE</ids:milestone>
  </ids:info>
  <ids:specifications>
    <ids:specification name="EX-GMAO-001 Pompes du chauffage" ifcVersion="IFC4X3_ADD2" identifier="IDS-GMAO-001"
                       description="Les pompes affectées au système de chauffage sont repérées, codées, classées, décrites et localisées."
                       instructions="Corriger dans la maquette d'origine puis réexporter. Le code d'actif suit le format CHU-Bnn-Nnn-PMP-nnnn.">
      <!-- APPLICABILITÉ : facette entity (obligatoire) + facette partOf (appartenance au système) -->
      <ids:applicability minOccurs="1" maxOccurs="unbounded">
        <ids:entity>
          <ids:name><ids:simpleValue>IFCPUMP</ids:simpleValue></ids:name>
        </ids:entity>
        <ids:partOf relation="IFCRELASSIGNSTOGROUP">
          <ids:entity><ids:name><ids:simpleValue>IFCDISTRIBUTIONSYSTEM</ids:simpleValue></ids:name></ids:entity>
        </ids:partOf>
      </ids:applicability>
      <ids:requirements>
        <!-- 1. attribute : le repère (Name) suit la convention P-nn-X -->
        <ids:attribute cardinality="required" instructions="Repère d'étiquetage sur site, format P-nn-X.">
          <ids:name><ids:simpleValue>Name</ids:simpleValue></ids:name>
          <ids:value><xs:restriction base="xs:string"><xs:pattern value="{MOTIF_REPERE}"/></xs:restriction></ids:value>
        </ids:attribute>
        <!-- 2. property : code d'actif, propriété standard IFC 4.3, contrôlée par expression régulière.
             L'attribut uri renvoie à la définition bSDD : information, non contrôlée. -->
        <ids:property dataType="IFCLABEL" cardinality="required" uri="{URI_BSDD_ASSET}"
                      instructions="Code d'actif attribué par le service patrimoine (format CHU-Bnn-Nnn-PMP-nnnn).">
          <ids:propertySet><ids:simpleValue>Pset_ConstructionOccurence</ids:simpleValue></ids:propertySet>
          <ids:baseName><ids:simpleValue>AssetIdentifier</ids:simpleValue></ids:baseName>
          <ids:value><xs:restriction base="xs:string"><xs:pattern value="{MOTIF_CODE_ACTIF}"/></xs:restriction></ids:value>
        </ids:property>
        <!-- 3. property optionnelle : si le numéro de série est fourni, il ne doit pas être vide ni trop court -->
        <ids:property dataType="IFCIDENTIFIER" cardinality="optional">
          <ids:propertySet><ids:simpleValue>Pset_ManufacturerOccurrence</ids:simpleValue></ids:propertySet>
          <ids:baseName><ids:simpleValue>SerialNumber</ids:simpleValue></ids:baseName>
          <ids:value><xs:restriction base="xs:string"><xs:minLength value="4"/></xs:restriction></ids:value>
        </ids:property>
        <!-- 4. classification : code de la classification contractuelle fictive -->
        <ids:classification cardinality="required">
          <ids:value><xs:restriction base="xs:string"><xs:pattern value="{MOTIF_CLASSE}"/></xs:restriction></ids:value>
          <ids:system><ids:simpleValue>CLASSIF_MOA_EXEMPLE</ids:simpleValue></ids:system>
        </ids:classification>
        <!-- 5. material : corps de pompe en fonte, acier ou inox -->
        <ids:material cardinality="required">
          <ids:value><xs:restriction base="xs:string"><xs:pattern value="{MOTIF_MATERIAU}"/></xs:restriction></ids:value>
        </ids:material>
        <!-- 6. partOf : la pompe est localisée dans un local (contenance spatiale directe) -->
        <ids:partOf relation="IFCRELCONTAINEDINSPATIALSTRUCTURE" cardinality="required">
          <ids:entity><ids:name><ids:simpleValue>IFCSPACE</ids:simpleValue></ids:name></ids:entity>
        </ids:partOf>
      </ids:requirements>
    </ids:specification>
  </ids:specifications>
</ids:ids>
"""

# Pompes : (repère, code d'actif, n° de série, code de classe, matériau, dans le local ?)
POMPES_CONFORMES = [
    ("P-01-A", "CHU-B01-N00-PMP-0001", "SN-48213", "CVC-PMP-01", "Fonte grise", True),
    ("P-01-B", "CHU-B01-N00-PMP-0002", None, "CVC-PMP-01", "Fonte grise", True),
    ("P-02-A", "CHU-B01-N00-PMP-0003", "SN-48299", "CVC-PMP-02", "Inox 316L", True),
]
POMPES_FAUTIVES = [
    ("P-01-A", "CHU-B01-N00-PMP-0001", "SN-48213", "CVC-PMP-01", "Fonte grise", True),   # conforme
    ("P-01-B", "CHU-B1-N00-PMP-12", None, "CVC-PMP-01", "Fonte grise", True),           # code d'actif hors format
    ("pompe 3", "CHU-B01-N00-PMP-0003", "SN", None, "PVC", False),                       # quatre défauts + série trop courte
]


def maquette(conforme: bool) -> ifcopenshell.file:
    f, niveau = base._nouveau_projet("CHU fictif - chaufferie (exemple pedagogique, IFC4X3)")
    local = ifcopenshell.api.root.create_entity(f, ifc_class="IfcSpace", name="N00-012", predefined_type="SPACE")
    local.LongName = "Chaufferie"
    ifcopenshell.api.aggregate.assign_object(f, products=[local], relating_object=niveau)
    chauffage = ifcopenshell.api.system.add_system(f, ifc_class="IfcDistributionSystem")
    chauffage.Name = "CHA-01 Chauffage"
    chauffage.PredefinedType = "HEATING"
    classif = ifcopenshell.api.classification.add_classification(f, classification="CLASSIF_MOA_EXEMPLE")
    for repere, code, serie, classe, materiau, dans_local in (POMPES_CONFORMES if conforme else POMPES_FAUTIVES):
        psets = {"Pset_ConstructionOccurence": {"AssetIdentifier": code}}
        if serie:
            psets["Pset_ManufacturerOccurrence"] = {"SerialNumber": serie}
        pompe = base._objet(f, niveau, "IfcPump", repere, "CIRCULATOR", psets)
        if dans_local:
            ifcopenshell.api.spatial.assign_container(f, products=[pompe], relating_structure=local)
        ifcopenshell.api.system.assign_system(f, products=[pompe], system=chauffage)
        if classe:
            base._classer(f, classif, pompe, classe, "Pompe de circulation (classe fictive)")
        mat = ifcopenshell.api.material.add_material(f, name=materiau)
        ifcopenshell.api.material.assign_material(f, products=[pompe], material=mat)
    return f


def generer(dossier: Path = DOSSIER) -> dict:
    dossier.mkdir(parents=True, exist_ok=True)
    chemin_ids = dossier / NOM_IDS
    chemin_ids.write_text(IDS_XML, encoding="utf-8")
    resultats = {}
    for conforme in (True, False):
        nom = f"Cas_CHU_Pompes_{'conforme' if conforme else 'fautif'}"
        chemin_ifc = dossier / f"{nom}.ifc"
        maquette(conforme).write(str(chemin_ifc))
        spec = ids.open(str(chemin_ids), validate=True)  # validation XSD IDS 1.0
        modele = ifcopenshell.open(str(chemin_ifc))  # garder une référence : le BCF relit les objets
        spec.validate(modele)
        html = reporter.Html(spec); html.report(); html.to_file(str(dossier / f"IDS-GMAO-001__{nom}.html"))
        json_ = reporter.Json(spec); json_.report(); json_.to_file(str(dossier / f"IDS-GMAO-001__{nom}.json"))
        if not conforme:
            bcf = reporter.Bcf(spec); bcf.report(); bcf.to_file(str(dossier / f"IDS-GMAO-001__{nom}.bcf"))
        resultats[nom] = json_.results
    return resultats


if __name__ == "__main__":
    for nom, r in generer().items():
        s = r["specifications"][0]
        print(nom, "statut", s["status"], "| exigences :",
              [(q["description"][:50], q["status"]) for q in s["requirements"]])
