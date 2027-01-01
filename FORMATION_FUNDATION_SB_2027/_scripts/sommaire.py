"""Remplit la table des matières d'un fascicule avec les vrais numéros de page.

Word ne calcule la table qu'à la demande, et sa mise à jour à l'ouverture peut se faire
avant la pagination : toutes les lignes affichent alors la page 1. Ce script écrit donc
la table à l'avance, à partir d'un rendu PDF par LibreOffice. Le champ TOC reste en
place : dans Word, clic droit puis « Mettre à jour le champ » le recalcule.

Prérequis : LibreOffice (commande soffice), pypdf et une police de même chasse que
Calibri (Carlito). La pagination de Word peut différer d'une page.
"""

from __future__ import annotations

import copy
import subprocess
import tempfile
from pathlib import Path

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt
from pypdf import PdfReader

LARGEUR_TEXTE_CM = 16.6


def _pages_des_titres(chemin: Path) -> list[int]:
    """Page de chaque titre, dans l'ordre, lue dans les signets du PDF."""
    with tempfile.TemporaryDirectory() as dossier:
        subprocess.run(["soffice", f"-env:UserInstallation=file://{dossier}/profil", "--headless",
                        "--convert-to", "pdf", "--outdir", dossier, str(chemin)],
                       check=True, capture_output=True, timeout=180)
        lecteur = PdfReader(Path(dossier) / f"{chemin.stem}.pdf")

        def parcourir(signets):
            for s in signets:
                if isinstance(s, list):
                    yield from parcourir(s)
                else:
                    yield lecteur.get_destination_page_number(s) + 1
        return list(parcourir(lecteur.outline))


def _styles_de_table(document) -> None:
    for niveau in (1, 2, 3):
        nom = f"toc {niveau}"
        if nom in [s.name for s in document.styles]:
            continue
        style = document.styles.add_style(nom, WD_STYLE_TYPE.PARAGRAPH)
        style.base_style = document.styles["Normal"]
        style.font.size = Pt(11 if niveau == 1 else 10)
        style.font.bold = niveau == 1
        mise_en_forme = style.paragraph_format
        mise_en_forme.left_indent = Cm(0.5 * (niveau - 1))
        mise_en_forme.space_before = Pt(4 if niveau == 1 else 0)
        mise_en_forme.space_after = Pt(1)
        mise_en_forme.line_spacing = 1.0
        mise_en_forme.tab_stops.add_tab_stop(Cm(LARGEUR_TEXTE_CM), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)


def _ecrire(source: Path, sortie: Path, pages: list[int] | None) -> int:
    """Écrit la table dans une copie du document ; sans pages, met un numéro provisoire."""
    document = Document(source)
    _styles_de_table(document)
    for element in document.settings.element.findall(qn("w:updateFields")):
        document.settings.element.remove(element)

    titres = [p for p in document.paragraphs if p.style.name in ("Heading 1", "Heading 2", "Heading 3")]
    if pages is not None and len(pages) != len(titres):
        raise ValueError(f"{source.name} : {len(titres)} titres, {len(pages)} signets")
    champ = next(p for p in document.paragraphs
                 if any("TOC" in (i.text or "") for i in p._p.iter(qn("w:instrText"))))
    runs = champ._p.findall(qn("w:r"))
    debut, fin = [copy.deepcopy(r) for r in runs[:3]], copy.deepcopy(runs[-1])

    for rang, titre in enumerate(titres):
        signet = f"_Toc{rang + 1:06d}"
        ouverture, fermeture = OxmlElement("w:bookmarkStart"), OxmlElement("w:bookmarkEnd")
        for e in (ouverture, fermeture):
            e.set(qn("w:id"), str(1000 + rang))
        ouverture.set(qn("w:name"), signet)
        premier = titre._p.find(qn("w:r"))
        premier.addprevious(ouverture)
        titre._p.append(fermeture)

        ligne = champ.insert_paragraph_before(style=f"toc {titre.style.name[-1]}")
        if rang == 0:
            for r in debut:
                ligne._p.append(r)
        lien = OxmlElement("w:hyperlink")
        lien.set(qn("w:anchor"), signet)
        lien.set(qn("w:history"), "1")
        run = ligne.add_run(f"{titre.text}\t{pages[rang] if pages else 99}")
        lien.append(run._r)
        ligne._p.append(lien)
        if rang == len(titres) - 1:
            ligne._p.append(fin)
    champ._p.getparent().remove(champ._p)
    document.save(sortie)
    return len(titres)


def remplir(chemin: Path) -> Path:
    """Deux passes : la table occupe des pages, qui décalent les titres."""
    with tempfile.TemporaryDirectory() as dossier:
        essai = Path(dossier) / chemin.name
        _ecrire(chemin, essai, None)
        pages = _pages_des_titres(essai)
    _ecrire(chemin, chemin, pages)
    return chemin
