"""Génère le fascicule Word d'un module depuis _sources/modules/module_NN.md.

Usage : python generer_module.py 1        (un module)
        python generer_module.py --tous   (tous les modules rédigés)
"""

import sys
import tempfile
from pathlib import Path

import schemas
from docx_commun import DocumentCours, lire_markdown, markdown_vers_document

RACINE = Path(__file__).resolve().parent.parent
SOURCES = RACINE / "_sources" / "modules"


def generer(numero: int, sortie: Path | None = None) -> Path:
    meta, lignes = lire_markdown(SOURCES / f"module_{numero:02d}.md")
    doc = DocumentCours(f"Module {numero} — {meta['titre']}", meta["sous_titre"], meta["version"])
    doc.page_de_garde()
    doc.table_des_matieres()
    with tempfile.TemporaryDirectory() as dossier:
        markdown_vers_document(lignes, doc, images=lambda nom: schemas.produire(nom, Path(dossier)))
        chemin = sortie or RACINE / "01_MODULES" / meta["fichier"]
        return doc.enregistrer(chemin)


def modules_rediges() -> list[int]:
    return sorted(int(p.stem.split("_")[1]) for p in SOURCES.glob("module_*.md"))


if __name__ == "__main__":
    numeros = modules_rediges() if sys.argv[1:] == ["--tous"] else [int(a) for a in sys.argv[1:]]
    from sommaire import remplir  # LibreOffice requis : seulement pour les fichiers livrés
    for n in numeros:
        print(remplir(generer(n)))
