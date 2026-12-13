"""Génère 00_GUIDE_GENERAL/Programme_formation.docx depuis _sources/programme.md."""

from pathlib import Path

from docx_commun import DocumentCours, lire_markdown, markdown_vers_document

RACINE = Path(__file__).resolve().parent.parent


def generer(sortie: Path | None = None) -> Path:
    meta, lignes = lire_markdown(RACINE / "_sources" / "programme.md")
    doc = DocumentCours(meta["titre"], meta["sous_titre"], meta["version"])
    doc.page_de_garde()
    doc.table_des_matieres()
    markdown_vers_document(lignes, doc)
    return doc.enregistrer(sortie or RACINE / "00_GUIDE_GENERAL" / "Programme_formation.docx")


if __name__ == "__main__":
    print(generer())
