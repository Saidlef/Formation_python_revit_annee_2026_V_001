"""Contrôles de la partie A du module 11 : diagnostic d'export, tables de correspondance, scripts Revit."""

import ast
import csv
import sys
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "_scripts"))

import diagnostic_export_ifc  # noqa: E402
import generer_psets_revit  # noqa: E402

IFC_CHU = RACINE / "03_EXEMPLES" / "Cas_CHU" / "IFC_Test"
EXPORT_REVIT = RACINE / "03_EXEMPLES" / "Export_Revit"


@pytest.mark.parametrize("schema", ["IFC2X3", "IFC4X3"])
def test_diagnostic_distingue_conforme_et_fautif(schema):
    conforme = diagnostic_export_ifc.diagnostiquer(IFC_CHU / f"Cas_CHU_{schema}_conforme.ifc")
    fautif = diagnostic_export_ifc.diagnostiquer(IFC_CHU / f"Cas_CHU_{schema}_fautif.ifc")
    assert conforme["bloquants"] == []
    assert conforme["proxies"] == 0 and fautif["proxies"] == 1
    assert any("IfcBuildingElementProxy" in b for b in fautif["bloquants"])
    assert diagnostic_export_ifc.main([str(IFC_CHU / f"Cas_CHU_{schema}_fautif.ifc")]) == 1


def test_diagnostic_decrit_l_arbre_spatial_et_les_jeux():
    r = diagnostic_export_ifc.diagnostiquer(IFC_CHU / "Cas_CHU_IFC4X3_conforme.ifc")
    assert r["schema"] == "IFC4X3_ADD2"
    assert [l.strip().split(" ")[0] for l in r["arbre_spatial"][:4]] == [
        "IfcProject", "IfcSite", "IfcBuilding", "IfcBuildingStorey"]
    assert r["nb_espaces"] == 3
    assert "MOA_Hopital" in r["jeux_de_proprietes"]["organisation"]
    assert all(n.startswith(("Pset_", "Qto_")) for n in r["jeux_de_proprietes"]["standard"])


def test_fichiers_de_jeux_utilisateur_a_jour(tmp_path):
    """Les fichiers livrés sont exactement ceux que produit la table de correspondance."""
    for variante in generer_psets_revit.VARIANTES:
        livre = (EXPORT_REVIT / f"MOA_Psets_{variante}.txt").read_text(encoding="utf-8")
        attendu = generer_psets_revit.ecrire(variante, tmp_path / f"{variante}.txt").read_text(encoding="utf-8")
        assert livre == attendu, f"régénérer {variante} avec _scripts/generer_psets_revit.py"
        for ligne in livre.splitlines():
            if ligne.startswith("PropertySet:"):
                nom = ligne.split("\t")[1]
                assert nom.startswith("MOA_"), nom


def test_generateur_refuse_un_jeu_d_organisation_sans_prefixe_moa():
    lignes = generer_psets_revit.lire_table()
    lignes[1] = {**lignes[1], "Jeu IFC 4.3": "Hopital"}
    with pytest.raises(ValueError):
        generer_psets_revit.jeux_organisation(lignes, "IFC4X3")


def test_variante_ifc2x3_range_l_identifiant_d_actif_dans_moa_exploitation():
    jeux = generer_psets_revit.jeux_organisation(generer_psets_revit.lire_table(), "IFC2X3")
    assert ("IdentifiantActif", "Text", "MOA_IdentifiantActif") in jeux["MOA_Exploitation"]["proprietes"]
    jeux43 = generer_psets_revit.jeux_organisation(generer_psets_revit.lire_table(), "IFC4X3")
    assert "MOA_Exploitation" not in jeux43  # en IFC 4.3, Pset_ConstructionOccurence suffit


def test_proprietes_standard_de_la_table_existent_dans_ifc():
    import ifcopenshell.util.pset as pset
    gabarits = {"IFC4X3": pset.get_template("IFC4X3"), "IFC2X3": pset.get_template("IFC2X3")}
    for ligne in generer_psets_revit.lire_table():
        for variante, (col_jeu, col_prop) in generer_psets_revit.VARIANTES.items():
            jeu = ligne[col_jeu]
            if jeu.startswith("Pset_"):
                gabarit = gabarits[variante].get_by_name(jeu)
                assert gabarit, f"{variante} : {jeu} inconnu"
                assert ligne[col_prop] in [p.Name for p in gabarit.HasPropertyTemplates], (variante, jeu, ligne[col_prop])


def test_noeud_dynamo_et_tableau_des_classes_concordent():
    code = (EXPORT_REVIT / "Dynamo_Affecter_Classes_IFC.py").read_text(encoding="utf-8")
    ast.parse(code)
    with (EXPORT_REVIT / "Correspondance_Classes_IFC.csv").open(encoding="utf-8-sig") as f:
        colonnes = csv.DictReader(f, delimiter=";").fieldnames
    for colonne in ["Catégorie Revit", "Famille (contient)", "Type (contient)", "Classe IFC 4.3",
                    "Type prédéfini IFC 4.3", "Classe IFC2x3 (à saisir dans Revit)", "Type prédéfini IFC2x3"]:
        assert colonne in colonnes and f'"{colonne}"' in code, colonne


# --- Module 10 : exemple des six facettes -----------------------------------------------

def test_exemple_six_facettes(tmp_path):
    import generer_exemple_six_facettes as ex
    resultats = ex.generer(tmp_path)
    conforme = resultats["Cas_CHU_Pompes_conforme"]["specifications"][0]
    fautif = resultats["Cas_CHU_Pompes_fautif"]["specifications"][0]
    assert conforme["status"] is True and conforme["total_applicable"] == 3
    assert fautif["status"] is False
    assert (fautif["total_applicable"], fautif["total_applicable_pass"]) == (3, 1)
    # chacune des six exigences détecte son défaut
    assert [r["status"] for r in fautif["requirements"]] == [False] * 6
    assert (tmp_path / "IDS-GMAO-001__Cas_CHU_Pompes_fautif.bcf").exists()


def test_motifs_xml_schema_portent_sur_toute_la_valeur():
    from ifctester.facet import Restriction
    motif = Restriction({"pattern": "CHU-B[0-9]{2}-N[0-9]{2}-PMP-[0-9]{4}"})
    assert motif == "CHU-B01-N00-PMP-0001"
    assert not motif == "XCHU-B01-N00-PMP-0001"
    assert not motif == "CHU-B01-N00-PMP-00011"
    # ^ et $ sont des caractères ordinaires en XML Schema : le motif « ancré » refuse la bonne valeur
    assert not Restriction({"pattern": "^CHU-[0-9]{2}$"}) == "CHU-01"
    cta = Restriction({"pattern": "CHU-B[0-9]{2}-(N[0-9]{2}|S[1-3])-CTA-[0-9]{3}"})
    assert cta == "CHU-B02-S2-CTA-014" and not cta == "CHU-B02-S4-CTA-014"
