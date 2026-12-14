"""Contrôles du module 16 : classeur COBie d'exemple et contrôle feuille par feuille."""

import sys
from pathlib import Path

import pytest
from openpyxl import load_workbook

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "_scripts"))

import controler_cobie  # noqa: E402
import generer_cobie_exemple  # noqa: E402


@pytest.fixture(scope="module")
def resultats(tmp_path_factory):
    dossier = tmp_path_factory.mktemp("cobie")
    return dossier, generer_cobie_exemple.generer(dossier)


def test_classeur_conforme_sans_anomalie(resultats):
    _, r = resultats
    assert r["conforme"] == []


def test_classeur_fautif_detecte_les_dix_erreurs(resultats):
    _, r = resultats
    regles = {(a.feuille, a.colonne, a.regle) for a in r["fautif"]}
    attendues = {
        ("Component", "Name", "clé unique"),
        ("Component", "TypeName", "renvoi vers Type"),
        ("Component", "Space", "renvoi vers Space"),
        ("Component", "CreatedBy", "renvoi vers Contact"),
        ("Component", "InstallationDate", "format de date"),
        ("Component", "SerialNumber", "cellule vide"),
        ("Component", "AssetIdentifier", "actif différent du GlobalId"),
        ("Component", "AssetIdentifier", "motif du maître d'ouvrage"),
        ("Space", "FloorName", "renvoi vers Floor"),
        ("Type", "AssetType", "colonne attendue"),
    }
    assert attendues <= regles
    bloquants = [a for a in r["fautif"] if a.gravite == "bloquant"]
    assert len(bloquants) == 12 and len(r["fautif"]) == 13


def test_le_classeur_reprend_les_identifiants_de_la_maquette(resultats):
    import ifcopenshell
    dossier, _ = resultats
    pompes = {p.Name: p.GlobalId for p in ifcopenshell.open(generer_cobie_exemple.IFC_SOURCE).by_type("IfcPump")}
    ws = load_workbook(dossier / "Cas_CHU_COBie_conforme.xlsx")["Component"]
    entetes = [c.value for c in ws[1]]
    lignes = [dict(zip(entetes, [c.value for c in l])) for l in ws.iter_rows(min_row=2)]
    assert {l["Name"]: l["ExtIdentifier"] for l in lignes} == pompes
    assert all(l["AssetIdentifier"] != l["ExtIdentifier"] for l in lignes)


def test_feuilles_et_colonnes_du_classeur(resultats):
    dossier, _ = resultats
    classeur = load_workbook(dossier / "Cas_CHU_COBie_conforme.xlsx")
    for nom, colonnes in controler_cobie.COLONNES.items():
        assert [c.value for c in classeur[nom][1]] == colonnes, nom
    assert "PickList" in classeur.sheetnames and "Instruction" in classeur.sheetnames


def test_ligne_de_commande(resultats, tmp_path):
    dossier, _ = resultats
    rapport = tmp_path / "rapport.csv"
    motif = generer_cobie_exemple.MOTIF_ACTIF
    assert controler_cobie.main([str(dossier / "Cas_CHU_COBie_conforme.xlsx"), "--motif-actif", motif]) == 0
    assert controler_cobie.main([str(dossier / "Cas_CHU_COBie_fautif.xlsx"), "--motif-actif", motif,
                                 "--rapport", str(rapport)]) == 1
    assert rapport.read_text(encoding="utf-8-sig").startswith("Feuille;Ligne;Colonne")


def test_feuille_exigee_absente(tmp_path):
    from openpyxl import Workbook
    classeur = Workbook()
    classeur.active.title = "Contact"
    classeur.active.append(controler_cobie.COLONNES["Contact"])
    classeur.save(tmp_path / "vide.xlsx")
    anomalies = controler_cobie.controler(tmp_path / "vide.xlsx")
    absentes = {a.feuille for a in anomalies if a.detail == "feuille absente du classeur"}
    assert absentes == {"Facility", "Floor", "Space", "Type", "Component"}
