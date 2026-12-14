"""Étape 7 : les contrôles des modèles Excel détectent les erreurs prévues (recalcul LibreOffice)."""

import shutil
import subprocess
import sys
from pathlib import Path

import pytest
from openpyxl import load_workbook

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "_scripts"))

import generer_templates as gt  # noqa: E402

pytestmark = pytest.mark.skipif(shutil.which("soffice") is None, reason="LibreOffice requis pour recalculer")

OK = ["EX-CVC-001", "D-03", "Entreprise CVC", "IfcUnitaryEquipment", "Fabricant", "IFC", "LOIN-CVC-01", "DOE", "IDS", "100 %"]

CAS = {
    "Matrice_Exigences.xlsx": ("Exigences", "L", {
        3: (OK, "Identifiant en double"),
        4: (["EXI-01"] + OK[1:], "Identifiant hors format EX-DOM-NNN"),
        5: (["EX-XYZ-001"] + OK[1:], "Domaine inconnu"),
        6: (["EX-ARC-002", "D-01"], "Attribut manquant"),
        7: (["EX-ARC-003"] + OK[1:6] + [None] + OK[7:], "Ligne LOIN manquante"),
        8: (["EX-ARC-004"] + OK[1:9] + ["conforme"], "Critère non mesurable"),
        9: (["EX-ARC-005"] + OK[1:], "OK"),
    }),
    "Matrice_LOIN.xlsx": ("LOIN", "O", {
        3: (["X-01", "EX-CVC-001"], "Identifiant hors format LOIN-DOM-NN"),
        4: (["LOIN-ARC-01", "EX-ZZZ-999"], "Exigence inexistante"),
        5: (["LOIN-ARC-02", "EX-CVC-001", "IfcDoor", "1. Conception architecturale", "APD", "Architecte",
             "LOD 400", "3D", None, None, None, None, "FireRating", "PV"], "LOD global interdit : décrire le besoin"),
        6: (["LOIN-ARC-03", "EX-CVC-001", "IfcDoor", "1. Conception architecturale", "APD", "Architecte"],
            "Composante manquante"),
    }),
    "Table_Classification.xlsx": ("Classification", "I", {
        3: (["Poutre", "IfcBeam", "BEAM", "Uniclass 2015", "EF_20_20", None, gt.BPU, "non exigé"], "Code Uniclass non en usage"),
        4: (["Poutre", "IfcBeam", "BEAM", "Uniclass 2015", "Pr_99_99", None, gt.BPU, "non exigé"], "Code Uniclass non vérifié"),
        5: (["Objet", "IfcBuildingElementProxy"], "Objet générique : choisir une classe"),
        6: (["Transfo", "IfcTransformer", "VOLTAGE", "Classification propre au MOA", "TR-01 / art. 4.2", None, gt.BPU, "PS-XXX"],
            "Champs fusionnés : séparer BPU et classification"),
        7: (["Porte", "IfcDoor", "DOOR", "Uniclass 2015", "Ss_25_30_20_39", None, None, "non exigé"],
            f"Code BPU vide : écrire « {gt.BPU} »"),
    }),
    "Dictionnaire_Proprietes.xlsx": ("Dictionnaire", "P", {
        3: (["PR-ARC-001-01", "Code", "Propre au MOA", "Pset_MOA", "Code", "IfcLabel", None, "liste", "IfcDoor", None, None, "EX-CVC-001"],
            "Préfixe Pset_ réservé : utiliser MOA_"),
        4: (["PR-ARC-001-02", "Degré", "Standard IFC 4.3", "MOA_Portes", "FireRating", "IfcLabel", None, "liste", "IfcDoor", None, None, "EX-CVC-001"],
            "Propriété standard : jeu Pset_ attendu"),
        5: (["PR-ARC-001-03", "Degré", "Standard IFC 4.3", "Pset_DoorCommon", "FireRating", "Float", None, "liste", "IfcDoor", None, None, "EX-CVC-001"],
            "Type IFC hors liste"),
        6: (["PR-ARC-001-04", "Degré", "Standard IFC 4.3", "Pset_DoorCommon", "FireRating", "IfcLabel", None, "liste", "IfcDoor", None, None, "EX-ZZZ-999"],
            "Exigence inexistante"),
    }),
    "Matrice_Usages_BIM.xlsx": ("Usages", "M", {
        2: ([None, "Non"], "Justifier le non-retenu"),
        3: ([None, "Oui", "aucune"], "Aucune décision servie"),
        4: ([None, "Oui", "D-01"], "Une des sept questions sans réponse"),
        5: ([None, "Non", None, "Pas de besoin"], "OK"),
    }),
}


@pytest.fixture(scope="module")
def recalcules(tmp_path_factory):
    gt.generer()
    entree = tmp_path_factory.mktemp("entree")
    sortie = tmp_path_factory.mktemp("sortie")
    for nom, (feuille, _, lignes) in CAS.items():
        wb = load_workbook(gt.DOSSIER / nom)
        ws = wb[feuille]
        for r, (valeurs, _) in lignes.items():
            for c, v in enumerate(valeurs, start=1):
                if v is not None:
                    ws.cell(row=r, column=c, value=v)
        wb.save(entree / nom)
    subprocess.run(["soffice", "--headless", "--convert-to", "xlsx", "--outdir", str(sortie),
                    *[str(entree / n) for n in CAS]], check=True, capture_output=True, timeout=300)
    return sortie


@pytest.mark.parametrize("nom", list(CAS))
def test_controles_detectent_les_erreurs(recalcules, nom):
    feuille, colonne, lignes = CAS[nom]
    ws = load_workbook(recalcules / nom, data_only=True)[feuille]
    for r, (_, attendu) in lignes.items():
        assert ws[f"{colonne}{r}"].value == attendu, (nom, r, ws[f"{colonne}{r}"].value)


@pytest.mark.parametrize("nom", list(CAS))
def test_synthese_signale_le_classeur(recalcules, nom):
    ws = load_workbook(recalcules / nom, data_only=True)["Controles"]
    verdicts = [r[3] for r in ws.iter_rows(min_row=2, values_only=True) if r[3]]
    assert verdicts[-1] == "Classeur à corriger"


def test_modeles_word():
    from docx import Document
    q = Document(gt.DOSSIER / "Questionnaire_MOA.docx")
    questions = [t for t in q.tables if t.rows[0].cells[0].text == "N°"]
    assert len(questions) == 8 and sum(len(t.rows) - 1 for t in questions) == 64
    e = Document(gt.DOSSIER / "Modele_EIR.docx")
    titres = [p.text for p in e.paragraphs if p.style.name == "Heading 1" and not p.text.startswith("Mode d")]
    assert len(titres) == 18
