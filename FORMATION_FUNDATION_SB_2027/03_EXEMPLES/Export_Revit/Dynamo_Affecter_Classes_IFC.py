# -*- coding: utf-8 -*-
"""Nœud Python Dynamo : réduire les IfcBuildingElementProxy en affectant la classe IFC des types.

Module 11, partie A. Script pédagogique NON TESTÉ dans Revit par le cours :
le lancer d'abord en simulation, sur une copie du modèle.

Entrées du nœud Python (Dynamo pour Revit 2023 ou plus récent, moteur CPython3) :
    IN[0] : chemin du fichier Correspondance_Classes_IFC.csv (séparateur « ; », UTF-8)
    IN[1] : "IFC4X3" ou "IFC2X3" : quelles colonnes du tableau utiliser
    IN[2] : False = simulation (rien n'est écrit) ; True = écriture dans le modèle
Sortie OUT : liste de lignes de compte rendu, à afficher dans un nœud Watch.

Principe : pour chaque type dont la catégorie et le nom de famille correspondent à une
ligne du tableau, le script renseigne les paramètres de type intégrés à Revit depuis 2023
(libellés anglais « Export Type to IFC As » et « Type IFC Predefined Type »).
Les anciens paramètres partagés IfcExportAs / IfcExportType ne sont plus lus par
l'exportateur depuis Revit 2023 : ne pas les utiliser.
"""

import csv

import clr

clr.AddReference("RevitAPI")
from Autodesk.Revit.DB import BuiltInParameter, ElementType, FilteredElementCollector, ParameterTypeId  # noqa: E402

clr.AddReference("RevitServices")
from RevitServices.Persistence import DocumentManager  # noqa: E402
from RevitServices.Transactions import TransactionManager  # noqa: E402

doc = DocumentManager.Instance.CurrentDBDocument
chemin_csv, schema, ecrire = IN[0], str(IN[1]).upper(), bool(IN[2])  # noqa: F821 (IN est fourni par Dynamo)

# Paramètres visés : d'abord par leur identifiant ParameterTypeId (API 2022+), puis par
# BuiltInParameter, sinon par leur libellé anglais. Seul ParameterTypeId.IfcExportElementType
# (« Export Type to IFC ») a été vérifié dans la documentation de l'API 2026 ; les autres
# identifiants sont essayés et le compte rendu signale « paramètre introuvable » s'ils manquent.
# Si votre Revit est en français, complétez les libellés après les avoir relevés
# dans la fenêtre Propriétés du type.
CIBLES = {
    "classe": (("IfcExportElementTypeAs", "IFC_EXPORT_ELEMENT_TYPE_AS"), ("Export Type to IFC As",)),
    "type_predefini": (("IfcExportPredefinedTypeType", "IFC_EXPORT_PREDEFINEDTYPE_TYPE"), ("Type IFC Predefined Type",)),
    "exporter": (("IfcExportElementType", "IFC_EXPORT_ELEMENT_TYPE"), ("Export Type to IFC",)),
}


def trouver_parametre(element, cle):
    noms_internes, libelles = CIBLES[cle]
    for nom in noms_internes:
        for source in (ParameterTypeId, BuiltInParameter):
            identifiant = getattr(source, nom, None)
            if identifiant is None:
                continue
            try:
                p = element.GetParameter(identifiant) if source is ParameterTypeId else element.get_Parameter(identifiant)
            except Exception:  # identifiant présent mais refusé par cette version de l'API
                p = None
            if p is not None:
                return p
    for libelle in libelles:
        p = element.LookupParameter(libelle)
        if p is not None:
            return p
    return None


def lire_regles(chemin):
    colonne_classe = "Classe IFC 4.3" if schema == "IFC4X3" else "Classe IFC2x3 (à saisir dans Revit)"
    colonne_type = "Type prédéfini IFC 4.3" if schema == "IFC4X3" else "Type prédéfini IFC2x3"
    with open(chemin, encoding="utf-8-sig") as f:
        for ligne in csv.DictReader(f, delimiter=";"):
            yield {
                "categorie": ligne["Catégorie Revit"].strip(),
                "famille": ligne["Famille (contient)"].strip().lower(),
                "type": ligne["Type (contient)"].strip().lower(),
                "classe": ligne[colonne_classe].strip(),
                # « USERDEFINED (ElementType ...) » : on ne garde que le premier mot
                "type_predefini": ligne[colonne_type].strip().split(" ")[0],
            }


def correspond(regle, type_revit):
    categorie = type_revit.Category.Name if type_revit.Category else ""
    famille = (getattr(type_revit, "FamilyName", "") or "").lower()
    nom = (type_revit.Name or "").lower() if hasattr(type_revit, "Name") else ""
    return (categorie == regle["categorie"]
            and regle["famille"] in famille
            and (not regle["type"] or regle["type"] in nom))


regles = list(lire_regles(chemin_csv))
compte_rendu = ["Mode : " + ("ÉCRITURE" if ecrire else "simulation") + " ; schéma : " + schema]
types = FilteredElementCollector(doc).WhereElementIsElementType().OfClass(ElementType).ToElements()

if ecrire:
    TransactionManager.Instance.EnsureInTransaction(doc)
for t in types:
    for regle in regles:
        if not correspond(regle, t):
            continue
        nom = "{} : {}".format(getattr(t, "FamilyName", ""), t.Name if hasattr(t, "Name") else t.Id)
        if regle["classe"].startswith("("):  # « (ne pas exporter) »
            p = trouver_parametre(t, "exporter")
            action = "ne pas exporter"
            if ecrire and p is not None and not p.IsReadOnly:
                p.Set(2)  # IFCExportElementType.No = 2 (API Revit 2026)
        else:
            p = trouver_parametre(t, "classe")
            p_type = trouver_parametre(t, "type_predefini")
            action = "{} . {}".format(regle["classe"], regle["type_predefini"] or "(aucun)")
            if ecrire and p is not None and not p.IsReadOnly:
                p.Set(regle["classe"])
                if p_type is not None and regle["type_predefini"]:
                    p_type.Set(regle["type_predefini"])
        etat = "paramètre introuvable" if p is None else ("écrit" if ecrire else "à écrire")
        compte_rendu.append("{} -> {} [{}]".format(nom, action, etat))
        break
if ecrire:
    TransactionManager.Instance.TransactionTaskDone()

OUT = compte_rendu
