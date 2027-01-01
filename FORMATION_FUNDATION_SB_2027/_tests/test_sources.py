"""Contrôles automatiques du référentiel et des documents générés."""

import sys
import zipfile
from datetime import date
from pathlib import Path

import pytest
import yaml

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "_scripts"))

import generer_bibliographie  # noqa: E402
import generer_programme  # noqa: E402

CHAMPS_OBLIGATOIRES = {
    "id", "reference", "titre", "editeur", "edition", "statut", "nature",
    "portee", "modules", "url", "date_consultation", "verification", "note",
}
NATURES = {"norme", "projet_de_norme", "standard_buildingsmart", "guide",
           "reglementaire", "classification", "exemple", "article", "outil"}


def references():
    return yaml.safe_load((RACINE / "_sources" / "references.yaml").read_text(encoding="utf-8"))["references"]


def test_chaque_reference_est_complete():
    for r in references():
        manquants = CHAMPS_OBLIGATOIRES - r.keys()
        assert not manquants, f"{r.get('id')} : champs manquants {manquants}"
        assert r["url"].startswith("https://"), r["id"]
        assert isinstance(r["date_consultation"], date), r["id"]
        assert r["verification"] in {"verifie", "partiel", "non_verifie"}, r["id"]
        assert r["nature"] in NATURES, r["id"]
        assert all(1 <= m <= 17 for m in r["modules"]), r["id"]


def test_identifiants_uniques():
    ids = [r["id"] for r in references()]
    assert len(ids) == len(set(ids))


def test_reference_non_verifiee_explique_quoi_faire():
    for r in references():
        if r["verification"] != "verifie":
            assert r["note"].strip(), f"{r['id']} : préciser ce qui reste à vérifier"


def test_un_projet_de_norme_n_est_jamais_normatif():
    for r in references():
        if r["nature"] == "projet_de_norme":
            assert r["portee"] == "information", r["id"]


def test_glossaire_renvoie_a_des_references_connues():
    ids = {r["id"] for r in references()}
    termes = yaml.safe_load((RACINE / "_sources" / "glossaire.yaml").read_text(encoding="utf-8"))["termes"]
    for t in termes:
        assert t["source"] == "" or t["source"] in ids, t["sigle"]


def test_chaque_reference_a_une_famille():
    familles = generer_bibliographie.repartir_par_famille(references())
    assert sum(len(refs) for _, refs in familles) == len(references())


@pytest.mark.parametrize("module", [generer_programme, generer_bibliographie])
def test_document_genere_avec_table_des_matieres_et_pagination(module, tmp_path):
    chemin = module.generer(tmp_path / "sortie.docx")
    with zipfile.ZipFile(chemin) as archive:
        corps = archive.read("word/document.xml").decode("utf-8")
        pieds = "".join(archive.read(n).decode("utf-8") for n in archive.namelist() if "footer" in n)
    assert "TOC \\o" in corps
    assert "PAGE" in pieds and "NUMPAGES" in pieds


# --- Fascicules des modules ------------------------------------------------------------

import generer_module  # noqa: E402

RUBRIQUES = [
    "Objectifs pédagogiques", "Prérequis", "Explication théorique approfondie", "Schémas explicatifs",
    "Exemple simple", "Exemple professionnel", "Application sur un projet marocain",
    "Procédure étape par étape", "Tableau récapitulatif", "Erreurs fréquentes", "Bonnes pratiques",
    "Exercice d'application", "Corrigé détaillé", "Questions d'auto-évaluation", "Résumé du module",
]


@pytest.mark.parametrize("numero", generer_module.modules_rediges())
def test_module_contient_les_15_rubriques_dans_l_ordre(numero):
    texte = (RACINE / "_sources" / "modules" / f"module_{numero:02d}.md").read_text(encoding="utf-8")
    titres = [l[2:].strip() for l in texte.splitlines() if l.startswith("# ")]
    assert titres == RUBRIQUES


@pytest.mark.parametrize("numero", generer_module.modules_rediges())
def test_module_genere_avec_schemas(numero, tmp_path):
    chemin = generer_module.generer(numero, tmp_path / "module.docx")
    with zipfile.ZipFile(chemin) as archive:
        images = [n for n in archive.namelist() if n.startswith("word/media/")]
    texte = (RACINE / "_sources" / "modules" / f"module_{numero:02d}.md").read_text(encoding="utf-8")
    assert len(images) == texte.count("](schema:")


# --- Règle du cours : aucun code Uniclass non vérifié dans les fascicules ---------

def test_codes_uniclass_cites_sont_verifies():
    import re
    import yaml
    racine = Path(__file__).resolve().parents[1]
    verifies = {c["code"] for c in yaml.safe_load(
        (racine / "_sources" / "uniclass_verifies.yaml").read_text(encoding="utf-8"))["codes"]}
    motif = re.compile(r"\b(?:EF|Ss|Pr|SL|Co|En|Ac|Zz|FI|PM|Ro|TE)_\d{2}(?:_\d{2}){0,3}\b")
    sources = sorted((racine / "_sources" / "modules").glob("module_*.md")) + [
        racine / "_sources" / "cas_chu" / "eir_chu.md", racine / "_scripts" / "generer_cas_chu.py"]
    for source in sources:
        cites = set(motif.findall(source.read_text(encoding="utf-8")))
        # Ss_20_20_75 est cité comme groupe, sur la page officielle vers laquelle renvoie EF_20_20
        inconnus = cites - verifies - {"Ss_20_20_75"}
        assert not inconnus, f"{source.name} : codes non vérifiés {sorted(inconnus)}"
