"""Contrôles du module 17 : chaîne de données BIM, carnet Colab et règles de gouvernance des scripts."""

import ast
import json
import os
import shutil
import sys
from pathlib import Path

import ifcopenshell
import pytest

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "_scripts"))

import chaine_donnees_bim as chaine  # noqa: E402
import generer_chaine_exemple  # noqa: E402


@pytest.fixture(scope="module")
def resultat(tmp_path_factory):
    dossier = tmp_path_factory.mktemp("chaine")
    return dossier, generer_chaine_exemple.generer(dossier)


def test_inventaire_et_controles(resultat):
    _, r = resultat
    assert len(r["elements"]) == 9 and len(r["locaux"]) == 3
    echecs = {c["Exigence"] for c in r["controles"] if c["Statut"] != "conforme"}
    assert echecs == {"EX-GEN-001", "EX-GMAO-002", "EX-GMAO-003", "EX-ARC-001"}


def test_enrichissement_corrige_le_code_d_actif(resultat):
    _, r = resultat
    assert sum(m["Statut"] == "modifié" for m in r["modifications"]) == 7
    echecs = {c["Exigence"] for c in r["apres"] if c["Statut"] != "conforme"}
    assert echecs == {"EX-GEN-001", "EX-GMAO-003", "EX-ARC-001"}


def test_tables_power_bi(resultat):
    from openpyxl import load_workbook
    dossier, _ = resultat
    classeur = load_workbook(dossier / "Tableau_de_bord.xlsx")
    assert classeur.sheetnames == ["Info", "Elements", "Locaux", "Controles"]
    assert [c.value for c in classeur["Elements"][1]] == chaine.COLONNES_ELEMENTS
    # Clé de relation entre Elements et Controles : le GlobalId
    gids = {r[0].value for r in classeur["Elements"].iter_rows(min_row=2)}
    assert {r[0].value for r in classeur["Controles"].iter_rows(min_row=2)} <= gids


def test_la_source_n_est_jamais_ecrasee(resultat, tmp_path):
    dossier, _ = resultat
    source = tmp_path / "source.ifc"
    shutil.copy(generer_chaine_exemple.IFC_SOURCE, source)
    with pytest.raises(ValueError):
        chaine.enrichir(source, dossier / "Registre_actifs_exemple.csv", source)


def test_ligne_de_commande(resultat, tmp_path):
    assert chaine.main(["inventaire", str(generer_chaine_exemple.IFC_SOURCE), str(tmp_path)]) == 1
    conforme = RACINE / "03_EXEMPLES" / "Cas_CHU" / "IFC_Test" / "Cas_CHU_IFC4X3_conforme.ifc"
    assert chaine.main(["inventaire", str(conforme), str(tmp_path / "c")]) == 0


def test_carnet_colab_s_execute_hors_colab(resultat, tmp_path):
    dossier, _ = resultat
    carnet = json.loads((dossier / generer_chaine_exemple.NOM_CARNET).read_text(encoding="utf-8"))
    assert carnet["nbformat"] == 4
    shutil.copy(generer_chaine_exemple.IFC_SOURCE, tmp_path / "Cas_CHU_IFC4X3_fautif.ifc")
    shutil.copy(dossier / "Registre_actifs_exemple.csv", tmp_path)
    espace: dict = {}
    dossier_courant = os.getcwd()
    os.chdir(tmp_path)
    try:
        for cellule in carnet["cells"]:
            if cellule["cell_type"] != "code":
                continue
            code = "".join(l for l in cellule["source"] if not l.lstrip().startswith("!"))
            exec(compile(code, "carnet", "exec"), espace)
    finally:
        os.chdir(dossier_courant)
    assert len(espace["ecarts"]) == 4
    assert len(espace["journal"]) == 7
    assert (tmp_path / "Tableau_de_bord.xlsx").exists()
    enrichi = ifcopenshell.open(str(tmp_path / "Cas_CHU_IFC4X3_enrichi.ifc"))
    assert enrichi.schema.startswith("IFC4X3")


# --- Gouvernance des scripts (module 17) ------------------------------------------------

SCRIPTS = sorted((RACINE / "_scripts").glob("*.py"))


@pytest.mark.parametrize("script", SCRIPTS, ids=lambda p: p.name)
def test_chaque_script_est_documente_et_sans_chemin_absolu(script):
    texte = script.read_text(encoding="utf-8")
    assert ast.get_docstring(ast.parse(texte)), f"{script.name} : docstring de module manquante"
    assert "/home/" not in texte and "C:\\\\" not in texte, f"{script.name} : chemin absolu"
