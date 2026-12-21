"""Cas CHU : IDS valides (XSD), résultats attendus sur les IFC de test, cohérence des matrices."""

import sys
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "_scripts"))

import generer_cas_chu as chu  # noqa: E402
from ifctester import ids  # noqa: E402


@pytest.fixture(scope="module")
def sortie():
    return chu.generer()


def test_ids_valides_contre_le_schema(sortie):
    fichiers = sorted((chu.DOSSIER / "IDS").glob("*/*.ids"))
    assert len(fichiers) == 8
    for f in fichiers:
        ids.open(str(f), validate=True)


def test_conformes_passent_et_fautifs_echouent(sortie):
    for r in sortie["resultats"]:
        attendu = "Conforme" if r["ifc"].endswith("conforme.ifc") else "Non conforme"
        assert r["statut"] == attendu, r


def test_tracabilite_des_matrices():
    exigences = {e[0] for e in chu.EXIGENCES}
    assert {d[5] for d in chu.DICTIONNAIRE} <= exigences
    assert {l[1] for l in chu.LOIN} <= exigences
    for _, _, a, b, _, _ in chu.DICTIONNAIRE:
        for jeu in (a[0], b[0]):
            assert jeu.startswith(("Pset_", "MOA_"))
