"""Vérifie que les scripts du module tournent sur les exemples fournis.

Lancer depuis le dossier du module :
    python -m pytest tests -q
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import ifcopenshell
import pytest

DOSSIER_MODULE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(DOSSIER_MODULE / "scripts"))

import export_cobie  # noqa: E402
import generer_ifc_exemple  # noqa: E402
import valider_ids  # noqa: E402

IFC = DOSSIER_MODULE / "exemples" / "batiment_exemple.ifc"
IDS = DOSSIER_MODULE / "exemples" / "exigences_exemple.ids"


def test_generation_ifc(tmp_path):
    chemin = generer_ifc_exemple.generer(tmp_path / "test.ifc")
    modele = ifcopenshell.open(str(chemin))
    assert len(modele.by_type("IfcBuildingStorey")) == 2
    assert len(modele.by_type("IfcSpace")) == 5
    assert len(modele.by_type("IfcWall")) == 5
    assert len(modele.by_type("IfcDoor")) == 4


def test_validation_ids_detecte_les_erreurs_volontaires(tmp_path):
    conforme = valider_ids.valider(IFC, IDS, tmp_path)
    assert conforme is False
    resultats = json.loads((tmp_path / "rapport_ids.json").read_text(encoding="utf-8"))
    statuts = {spec["name"][:6]: spec["status"] for spec in resultats["specifications"]}
    assert statuts == {
        "EXI-01": False,
        "EXI-02": False,
        "EXI-03": False,
        "EXI-04": False,
        "EXI-05": False,
        "EXI-06": True,
    }
    assert (tmp_path / "rapport_ids.html").stat().st_size > 0
    lignes_csv = (tmp_path / "rapport_ids.csv").read_text(encoding="utf-8-sig").splitlines()
    assert len(lignes_csv) == 1 + 5  # en-tête + 5 échecs


@pytest.mark.parametrize("format_sortie", ["csv", "xlsx"])
def test_export_cobie(tmp_path, format_sortie):
    if format_sortie == "xlsx":
        pytest.importorskip("openpyxl")
    fichiers = export_cobie.exporter(IFC, tmp_path, format_sortie)
    assert fichiers and all(f.exists() for f in fichiers)
    if format_sortie == "csv":
        composants = (tmp_path / "cobie_Component.csv").read_text(encoding="utf-8-sig").splitlines()
        assert len(composants) == 1 + 8  # 4 portes + 1 CTA + 3 bouches
