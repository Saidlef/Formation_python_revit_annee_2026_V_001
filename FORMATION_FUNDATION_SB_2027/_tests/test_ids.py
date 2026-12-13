"""Les fichiers IDS sont valides (XSD IDS 1.0) et donnent le résultat attendu sur les IFC de test."""

import sys
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "_scripts"))

import controler_ids  # noqa: E402
import generer_ifc_test  # noqa: E402

FICHIERS_IDS = sorted((RACINE / "04_IDS" / "IDS_Exemples").glob("*.ids"))
FICHIERS_IDS_2X3 = sorted((RACINE / "04_IDS" / "IDS_Exemples_IFC2X3").glob("*.ids"))


@pytest.fixture(scope="module")
def resultats():
    generer_ifc_test.generer()
    return controler_ids.tout_controler()


@pytest.mark.parametrize("chemin", FICHIERS_IDS + FICHIERS_IDS_2X3, ids=lambda c: c.stem)
def test_ids_valide_contre_le_schema(chemin):
    controler_ids.valider_schema(chemin)  # lève une exception si le fichier est invalide


def test_chaque_ids_a_un_cas_de_test():
    codes = {controler_ids.code_ids(c) for c in FICHIERS_IDS}
    assert codes == set(controler_ids.CORRESPONDANCE)


def test_variante_ifc2x3_couvre_les_memes_exigences():
    assert {controler_ids.code_ids(c) for c in FICHIERS_IDS_2X3} == {controler_ids.code_ids(c) for c in FICHIERS_IDS}
    for chemin in FICHIERS_IDS_2X3:
        assert 'ifcVersion="IFC2X3"' in chemin.read_text(encoding="utf-8")


def test_ifc_de_test_dans_la_bonne_version(resultats):
    import ifcopenshell
    for chemin in (RACINE / "04_IDS" / "Fichiers_IFC_Test").glob("*.ifc"):
        attendu = "IFC2X3" if "_IFC2X3_" in chemin.name else "IFC4X3_ADD2"
        assert ifcopenshell.open(str(chemin)).schema_identifier == attendu, chemin.name


def test_ifc_conformes_passent_toutes_les_specifications(resultats):
    echecs = [r for r in resultats if "conforme.ifc" in r["ifc"] and "fautif" not in r["ifc"] and r["statut"] != "Conforme"]
    assert not echecs, echecs


def test_ifc_fautifs_echouent_a_chaque_specification(resultats):
    succes = [r for r in resultats if "fautif" in r["ifc"] and r["statut"] == "Conforme"]
    assert not succes, succes
