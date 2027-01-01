"""Briques communes pour générer les documents Word du cours EIR.

Charte sobre et neutre : page de garde, table des matières automatique,
titres numérotés, en-têtes et pieds de page avec numéro de page,
tableaux à en-tête ombré, encadrés Norme / Pratique / Exemple pédagogique.
"""

from __future__ import annotations

import re
from datetime import date
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

TITRE_FORMATION = "Formation EIR — Construire les exigences d'information du maître d'ouvrage"

COULEUR_TITRE = RGBColor(0x1F, 0x3A, 0x5F)  # bleu ardoise
COULEUR_TEXTE_DOUX = RGBColor(0x59, 0x59, 0x59)
OMBRE_EN_TETE_TABLEAU = "DCE3EC"
OMBRES_ENCADRE = {
    "Norme": "E3ECF7",
    "Pratique": "E8F3E8",
    "Exemple pédagogique": "FBF1DD",
    "Attention": "FBE9E7",
}


# --- Utilitaires XML -----------------------------------------------------------

def _champ(paragraphe, instruction: str, texte_provisoire: str = "") -> None:
    """Insère un champ Word (PAGE, NUMPAGES, TOC...) dans un paragraphe."""
    run = paragraphe.add_run()
    debut = OxmlElement("w:fldChar")
    debut.set(qn("w:fldCharType"), "begin")
    run._r.append(debut)

    run = paragraphe.add_run()
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = f" {instruction} "
    run._r.append(instr)

    run = paragraphe.add_run()
    separe = OxmlElement("w:fldChar")
    separe.set(qn("w:fldCharType"), "separate")
    run._r.append(separe)

    paragraphe.add_run(texte_provisoire)

    run = paragraphe.add_run()
    fin = OxmlElement("w:fldChar")
    fin.set(qn("w:fldCharType"), "end")
    run._r.append(fin)


def _ombrer_cellule(cellule, couleur_hex: str) -> None:
    proprietes = cellule._tc.get_or_add_tcPr()
    ombre = OxmlElement("w:shd")
    ombre.set(qn("w:val"), "clear")
    ombre.set(qn("w:color"), "auto")
    ombre.set(qn("w:fill"), couleur_hex)
    proprietes.append(ombre)


def _repeter_en_tete(ligne) -> None:
    proprietes = ligne._tr.get_or_add_trPr()
    element = OxmlElement("w:tblHeader")
    element.set(qn("w:val"), "true")
    proprietes.append(element)


def _ne_pas_couper(ligne) -> None:
    """Empêche une ligne de tableau d'être coupée entre deux pages."""
    proprietes = ligne._tr.get_or_add_trPr()
    element = OxmlElement("w:cantSplit")
    element.set(qn("w:val"), "true")
    proprietes.append(element)


def _fixer_largeurs(tableau, largeurs_cm: list[float]) -> None:
    """Fixe les largeurs de colonnes (Word lit les cellules, LibreOffice la grille)."""
    tableau.autofit = False
    for colonne, largeur in zip(tableau._tbl.tblGrid.findall(qn("w:gridCol")), largeurs_cm):
        colonne.set(qn("w:w"), str(int(Cm(largeur).twips)))
    for ligne in tableau.rows:
        for cellule, largeur in zip(ligne.cells, largeurs_cm):
            cellule.width = Cm(largeur)


def _mise_a_jour_champs_a_l_ouverture(document) -> None:
    """Demande à Word de mettre à jour la table des matières à l'ouverture."""
    reglages = document.settings.element
    element = OxmlElement("w:updateFields")
    element.set(qn("w:val"), "true")
    reglages.append(element)


# --- Document --------------------------------------------------------------------

class DocumentCours:
    """Document Word du cours, avec numérotation automatique des titres."""

    def __init__(self, titre: str, sous_titre: str, version: str, date_doc: date | None = None):
        self.titre = titre
        self.sous_titre = sous_titre
        self.version = version
        self.date_doc = date_doc or date.today()
        self.doc = Document()
        self.compteurs = [0, 0, 0]
        self._configurer_styles()
        self._configurer_page()
        _mise_a_jour_champs_a_l_ouverture(self.doc)

    # Mise en forme générale ------------------------------------------------------
    def _configurer_styles(self) -> None:
        styles = self.doc.styles
        normal = styles["Normal"]
        normal.font.name = "Calibri"
        normal.font.size = Pt(11)
        normal.paragraph_format.space_after = Pt(6)
        normal.paragraph_format.line_spacing = 1.15
        for niveau, taille in ((1, 16), (2, 13), (3, 12)):
            style = styles[f"Heading {niveau}"]
            style.font.name = "Calibri"
            style.font.size = Pt(taille)
            style.font.bold = True
            style.font.color.rgb = COULEUR_TITRE
            style.paragraph_format.space_before = Pt(18 if niveau == 1 else 12)
            style.paragraph_format.space_after = Pt(6)
            style.paragraph_format.keep_with_next = True

    def _configurer_page(self) -> None:
        section = self.doc.sections[0]
        section.page_height = Cm(29.7)
        section.page_width = Cm(21.0)
        for marge in ("left_margin", "right_margin"):
            setattr(section, marge, Cm(2.2))
        section.top_margin = Cm(2.5)
        section.bottom_margin = Cm(2.2)
        section.different_first_page_header_footer = True

        en_tete = section.header.paragraphs[0]
        en_tete.text = TITRE_FORMATION
        en_tete.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        for run in en_tete.runs:
            run.font.size = Pt(8.5)
            run.font.color.rgb = COULEUR_TEXTE_DOUX

        pied = section.footer.paragraphs[0]
        pied.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pied.add_run(f"{self.titre} — ")
        pied.add_run("Page ")
        _champ(pied, "PAGE", "1")
        pied.add_run(" / ")
        _champ(pied, "NUMPAGES", "1")
        for run in pied.runs:
            run.font.size = Pt(8.5)
            run.font.color.rgb = COULEUR_TEXTE_DOUX

    # Pages spéciales -------------------------------------------------------------
    def page_de_garde(self) -> None:
        for _ in range(6):
            self.doc.add_paragraph()
        p = self.doc.add_paragraph()
        run = p.add_run("FORMATION FUNDATION — BUILDING SMART 2027")
        run.font.size = Pt(11)
        run.font.color.rgb = COULEUR_TEXTE_DOUX
        run.font.bold = True

        p = self.doc.add_paragraph()
        run = p.add_run(self.titre)
        run.font.size = Pt(28)
        run.font.bold = True
        run.font.color.rgb = COULEUR_TITRE

        p = self.doc.add_paragraph()
        run = p.add_run(self.sous_titre)
        run.font.size = Pt(15)
        run.font.color.rgb = COULEUR_TEXTE_DOUX

        for _ in range(10):
            self.doc.add_paragraph()
        tableau = self.doc.add_table(rows=3, cols=2)
        lignes = (
            ("Version", self.version),
            ("Date", self.date_doc.strftime("%d/%m/%Y")),
            ("Référentiel", "ISO 19650, ISO 7817-1, IFC 4.3, IDS 1.0"),
        )
        for i, (cle, valeur) in enumerate(lignes):
            tableau.cell(i, 0).text = cle
            tableau.cell(i, 1).text = valeur
            tableau.cell(i, 0).paragraphs[0].runs[0].font.bold = True
        self.saut_de_page()

    def table_des_matieres(self) -> None:
        p = self.doc.add_paragraph()
        run = p.add_run("Table des matières")
        run.font.size = Pt(16)
        run.font.bold = True
        run.font.color.rgb = COULEUR_TITRE
        p = self.doc.add_paragraph()
        _champ(p, 'TOC \\o "1-3" \\h \\z \\u',
               "Table des matières : dans Word, clic droit puis « Mettre à jour le champ ».")
        self.saut_de_page()

    def saut_de_page(self) -> None:
        self.doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    # Contenu ---------------------------------------------------------------------
    def titre_numerote(self, texte: str, niveau: int) -> None:
        self.compteurs[niveau - 1] += 1
        for i in range(niveau, len(self.compteurs)):
            self.compteurs[i] = 0
        numero = ".".join(str(n) for n in self.compteurs[:niveau])
        self.doc.add_heading(f"{numero}. {texte}" if niveau == 1 else f"{numero} {texte}", level=niveau)

    def titre_non_numerote(self, texte: str) -> None:
        self.doc.add_heading(texte, level=1)

    def figure(self, chemin_png: Path, legende: str, largeur_cm: float = 16.0) -> None:
        self.compteur_figures = getattr(self, "compteur_figures", 0) + 1
        self.doc.add_picture(str(chemin_png), width=Cm(largeur_cm))
        self.doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
        self.doc.paragraphs[-1].paragraph_format.keep_with_next = True
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(f"Figure {self.compteur_figures} — {legende}")
        run.font.italic = True
        run.font.size = Pt(9)
        run.font.color.rgb = COULEUR_TEXTE_DOUX

    def paragraphe(self, texte: str, style: str | None = None):
        p = self.doc.add_paragraph(style=style)
        ajouter_texte_enrichi(p, texte)
        return p

    def puce(self, texte: str) -> None:
        self.paragraphe(texte, style="List Bullet")

    def numero(self, texte: str, rang: int) -> None:
        """Élément de liste numérotée. Le numéro vient de la source, ce qui
        évite que Word poursuive la numérotation d'une liste à l'autre."""
        p = self.doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.9)
        p.paragraph_format.first_line_indent = Cm(-0.6)
        p.paragraph_format.space_after = Pt(3)
        p.add_run(f"{rang}.\t")
        p.paragraph_format.tab_stops.add_tab_stop(Cm(0.9))
        ajouter_texte_enrichi(p, texte)

    def tableau(self, en_tetes: list[str], lignes: list[list[str]], largeurs_cm: list[float] | None = None) -> None:
        taille = 7.5 if len(en_tetes) >= 7 else 9.5  # un tableau large garde ses mots entiers
        tableau = self.doc.add_table(rows=1, cols=len(en_tetes))
        tableau.style = "Table Grid"
        tableau.alignment = WD_TABLE_ALIGNMENT.CENTER
        ligne_titre = tableau.rows[0]
        _repeter_en_tete(ligne_titre)
        for i, texte in enumerate(en_tetes):
            cellule = ligne_titre.cells[i]
            cellule.text = ""
            run = cellule.paragraphs[0].add_run(texte)
            run.font.bold = True
            run.font.size = Pt(taille)
            cellule.paragraphs[0].paragraph_format.keep_with_next = True
            _ombrer_cellule(cellule, OMBRE_EN_TETE_TABLEAU)
        for valeurs in lignes:
            cellules = tableau.add_row().cells
            for i, texte in enumerate(valeurs):
                cellules[i].text = ""
                ajouter_texte_enrichi(cellules[i].paragraphs[0], str(texte), taille=taille)
        for ligne in tableau.rows:
            _ne_pas_couper(ligne)
        if largeurs_cm:
            _fixer_largeurs(tableau, largeurs_cm)
        self.doc.add_paragraph()

    def encadre(self, type_encadre: str, texte: str) -> None:
        """Encadré coloré : Norme, Pratique ou Exemple pédagogique."""
        tableau = self.doc.add_table(rows=1, cols=1)
        tableau.style = "Table Grid"
        cellule = tableau.cell(0, 0)
        _ombrer_cellule(cellule, OMBRES_ENCADRE[type_encadre])
        _ne_pas_couper(tableau.rows[0])
        p = cellule.paragraphs[0]
        run = p.add_run(f"{type_encadre} — " if texte else type_encadre)
        run.font.bold = True
        ajouter_texte_enrichi(p, texte)
        suite = self.doc.add_paragraph()
        if len(texte) < 130:  # encadré qui sert de titre à ce qui suit
            p.paragraph_format.keep_with_next = True
            suite.paragraph_format.keep_with_next = True

    def code(self, lignes: list[str]) -> None:
        """Bloc de code (XML, Python) en police à chasse fixe, sur fond gris clair."""
        tableau = self.doc.add_table(rows=1, cols=1)
        tableau.style = "Table Grid"
        cellule = tableau.cell(0, 0)
        _ombrer_cellule(cellule, "F2F2F2")
        p = cellule.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        for rang, ligne in enumerate(lignes):
            run = p.add_run(ligne)
            run.font.name = "Consolas"
            run.font.size = Pt(8)
            if rang < len(lignes) - 1:
                run.add_break()
        self.doc.add_paragraph()

    def enregistrer(self, chemin: Path) -> Path:
        chemin.parent.mkdir(parents=True, exist_ok=True)
        self.doc.save(chemin)
        return chemin


def ajouter_texte_enrichi(paragraphe, texte: str, taille: float | None = None) -> None:
    """Ajoute un texte en interprétant **gras** et `code`."""
    for morceau in re.split(r"(\*\*[^*]+\*\*|`[^`]+`)", texte):
        if not morceau:
            continue
        if morceau.startswith("**"):
            run = paragraphe.add_run(morceau[2:-2])
            run.font.bold = True
        elif morceau.startswith("`"):
            run = paragraphe.add_run(morceau[1:-1])
            run.font.name = "Consolas"
        else:
            run = paragraphe.add_run(morceau)
        if taille:
            run.font.size = Pt(taille)


# --- Conversion Markdown simple ---------------------------------------------------------

def lire_markdown(chemin: Path) -> tuple[dict, list[str]]:
    """Sépare l'en-tête YAML (entre ---) du corps Markdown."""
    import yaml

    texte = chemin.read_text(encoding="utf-8")
    meta: dict = {}
    if texte.startswith("---"):
        _, entete, texte = texte.split("---", 2)
        meta = yaml.safe_load(entete) or {}
    return meta, texte.strip().splitlines()


def largeurs_selon_contenu(en_tetes: list[str], lignes: list[list[str]], total_cm: float = 16.6) -> list[float]:
    """Répartit la largeur du tableau selon le texte de chaque colonne.

    Une colonne ne descend pas sous la largeur de son mot le plus long (plafonnée) ;
    le reste est partagé selon la racine de la longueur moyenne des cellules.
    """
    colonnes = [[l[i] if i < len(l) else "" for l in [en_tetes, *lignes]] for i in range(len(en_tetes))]
    textes = [[re.sub(r"[*`]", "", c) for c in col] for col in colonnes]
    par_lettre = 0.155 if len(en_tetes) >= 7 else 0.19
    minis = [min(4.6, 0.5 + par_lettre * max((len(m) for c in col for m in re.split(r"[\s/]", c)), default=1)) for col in textes]
    if sum(minis) >= total_cm:
        return [m * total_cm / sum(minis) for m in minis]
    poids = [(sum(len(c) for c in col) / len(col)) ** 0.75 for col in textes]
    reste = total_cm - sum(minis)
    return [m + reste * p / (sum(poids) or 1) for m, p in zip(minis, poids)]


def markdown_vers_document(lignes: list[str], doc: DocumentCours, images=None) -> None:
    """Convertit un sous-ensemble de Markdown en document Word.

    Syntaxe reconnue : titres #, ##, ### (numérotés) et #! (non numéroté),
    paragraphes, listes - et 1., tableaux |, blocs de code ```, encadrés « > [Norme] texte »,
    « > [Pratique] texte », « > [Exemple pédagogique] texte », et figures
    « ![légende](schema:nom) », où images(nom) renvoie le chemin du PNG.
    """
    i = 0
    while i < len(lignes):
        ligne = lignes[i].rstrip()
        if not ligne:
            i += 1
            continue
        encadre = re.match(r"^>\s*\[([^\]]+)\]\s*(.*)$", ligne)
        figure = re.match(r"^!\[([^\]]*)\]\(schema:([\w-]+)\)$", ligne)
        titre = re.match(r"^(#{1,3})\s+(.*)$", ligne)
        if ligne.startswith("```"):
            bloc = []
            i += 1
            while i < len(lignes) and not lignes[i].startswith("```"):
                bloc.append(lignes[i].rstrip("\n"))
                i += 1
            doc.code(bloc)
        elif ligne.startswith("#! "):
            doc.titre_non_numerote(ligne[3:])
        elif encadre:
            doc.encadre(encadre.group(1), encadre.group(2))
        elif figure:
            doc.figure(images(figure.group(2)), figure.group(1))
        elif titre:
            doc.titre_numerote(titre.group(2), len(titre.group(1)))
        elif ligne.startswith("- "):
            doc.puce(ligne[2:])
        elif re.match(r"^\d+\.\s", ligne):
            rang, texte = ligne.split(".", 1)
            doc.numero(texte.strip(), int(rang))
        elif ligne.startswith("|"):
            bloc = []
            while i < len(lignes) and lignes[i].startswith("|"):
                bloc.append(lignes[i])
                i += 1
            cellules = [[c.strip() for c in l.strip().strip("|").split("|")] for l in bloc]
            doc.tableau(cellules[0], cellules[2:], largeurs_selon_contenu(cellules[0], cellules[2:]))
            continue
        else:
            doc.paragraphe(ligne)
        i += 1
