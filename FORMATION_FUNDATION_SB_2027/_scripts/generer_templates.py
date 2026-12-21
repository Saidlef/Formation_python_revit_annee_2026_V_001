"""Étape 7 : modèles Word et Excel du cours (dossier 02_TEMPLATES).

Classeurs Excel (listes déroulantes, contrôles par ligne, feuille « Controles » de synthèse) :
  Matrice_Exigences.xlsx, Matrice_Usages_BIM.xlsx, Matrice_LOIN.xlsx,
  Table_Classification.xlsx, Dictionnaire_Proprietes.xlsx
Modèles Word :
  Questionnaire_MOA.docx (64 questions du module 3), Modele_EIR.docx (18 chapitres du module 9)

Chaque classeur contient une ligne « EXEMPLE » à remplacer. Les formules n'utilisent que des fonctions
communes à Excel et LibreOffice (IF, AND, OR, COUNTIF, COUNTIFS, SUMPRODUCT, LEFT, LEN, ISNUMBER, SEARCH).
Les contrôles sont testés par _tests/test_templates.py (recalcul LibreOffice, cas justes et fautifs).
"""

from __future__ import annotations

import re
from pathlib import Path

import yaml
from docx.shared import Pt
from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

from docx_commun import DocumentCours, ajouter_texte_enrichi

RACINE = Path(__file__).resolve().parent.parent
DOSSIER = RACINE / "02_TEMPLATES"
LIGNES = 200          # lignes de saisie prévues (2 à 201)
DERNIERE = LIGNES + 1
BPU = "à renseigner depuis le BPU du marché"

BLEU = PatternFill("solid", fgColor="1F3A5F")
GRIS = PatternFill("solid", fgColor="F2F2F2")
ROUGE = PatternFill("solid", fgColor="F8D7DA")
VERT = PatternFill("solid", fgColor="D4EDDA")

DOMAINES = ["ARC", "STR", "ELE", "CVC", "PLB", "SSI", "GEN", "ASC", "BIO", "DOC"]
JALONS = ["Esquisse", "APS", "APD", "DCE", "EXE", "DOE", "Réception", "Exploitation", "Toutes"]
FORMATS = ["IFC", "IFC + tableur", "BCF", "PDF", "Tableur", "IFC + PDF"]
CONTROLES = ["IDS", "IDS + revue", "Revue", "Contrôle géométrique"]
OUI_NON = ["Oui", "Non"]
ORIGINES = ["Standard IFC 4.3", "Propre au MOA"]
TYPES_IFC = ["IfcLabel", "IfcText", "IfcIdentifier", "IfcBoolean", "IfcInteger", "IfcReal", "IfcDate",
             "IfcLengthMeasure", "IfcPositiveLengthMeasure", "IfcAreaMeasure", "IfcVolumeMeasure",
             "IfcMassMeasure", "IfcPowerMeasure", "IfcElectricVoltageMeasure", "IfcElectricCurrentMeasure",
             "IfcThermodynamicTemperatureMeasure", "IfcVolumetricFlowRateMeasure", "IfcPressureMeasure",
             "IfcCountMeasure", "IfcTimeMeasure"]
USAGES = ["1. Conception architecturale", "2. Études structurelles", "3. Études MEP", "4. Coordination",
          "5. Détection des conflits", "6. Quantification", "7. Planification 4D", "8. Coûts 5D",
          "9. Suivi de chantier", "10. DOE numérique", "11. Exploitation-maintenance", "12. GMAO et patrimoine",
          "13. Jumeau numérique"]


# ---------------------------------------------------------------------------------------------
# Outils communs aux classeurs
# ---------------------------------------------------------------------------------------------

def _classeur(titre: str, consignes: list[str], listes: dict[str, list[str]]):
    wb = Workbook()
    lisez = wb.active
    lisez.title = "Lisez-moi"
    lisez.append([titre])
    lisez["A1"].font = Font(bold=True, size=14, color="1F3A5F")
    lisez.append(["Formation EIR — modèle du cours (étape 7). Charte sobre et neutre."])
    lisez.append([])
    for c in consignes:
        lisez.append([c])
    lisez.append([])
    lisez.append(["Les cellules grises sont calculées : ne pas les modifier. La colonne Statut indique « OK » "
                  "ou la première anomalie détectée sur la ligne. La feuille Controles fait la synthèse."])
    lisez.column_dimensions["A"].width = 120
    for row in lisez.iter_rows(min_row=4):
        for c in row:
            c.alignment = Alignment(wrap_text=True)
    ls = wb.create_sheet("Listes")
    plages = {}
    for col, (nom, valeurs) in enumerate(listes.items(), start=1):
        lettre = get_column_letter(col)
        ls.cell(row=1, column=col, value=nom).font = Font(bold=True)
        for i, v in enumerate(valeurs, start=2):
            ls.cell(row=i, column=col, value=v)
        ls.column_dimensions[lettre].width = 30
        plages[nom] = f"Listes!${lettre}$2:${lettre}${len(valeurs) + 1}"
    return wb, plages


def _feuille_saisie(wb, nom, colonnes, largeurs, exemple, statut_formule, validations, plages, calculees=()):
    """colonnes : en-têtes ; statut_formule : fonction(r) -> formule de la dernière colonne (Statut)."""
    ws = wb.create_sheet(nom, 1)
    ws.append(colonnes + ["Statut"])
    for i, c in enumerate(ws[1], start=1):
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = BLEU
        c.alignment = Alignment(wrap_text=True, vertical="center")
        ws.column_dimensions[get_column_letter(i)].width = (largeurs + [34])[i - 1]
    ws.row_dimensions[1].height = 32
    col_statut = len(colonnes) + 1
    lettre_statut = get_column_letter(col_statut)
    for r in range(2, DERNIERE + 1):
        for col, formule in calculees:
            ws.cell(row=r, column=col, value=formule(r)).fill = GRIS
        ws.cell(row=r, column=col_statut, value=statut_formule(r)).fill = GRIS
    for col, valeur in enumerate(exemple, start=1):
        if valeur is not None:
            ws.cell(row=2, column=col, value=valeur)
    for col, liste in validations.items():
        dv = DataValidation(type="list", formula1=plages[liste], allow_blank=True,
                            error="Choisir une valeur de la liste (feuille Listes).", showErrorMessage=True)
        ws.add_data_validation(dv)
        lettre = get_column_letter(col)
        dv.add(f"{lettre}2:{lettre}{DERNIERE}")
    plage = f"{lettre_statut}2:{lettre_statut}{DERNIERE}"
    ws.conditional_formatting.add(plage, FormulaRule(formula=[f'AND({lettre_statut}2<>"",{lettre_statut}2<>"OK")'], fill=ROUGE))
    ws.conditional_formatting.add(plage, FormulaRule(formula=[f'{lettre_statut}2="OK"'], fill=VERT))
    for row in ws.iter_rows(min_row=2, max_row=DERNIERE):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "B2"
    return ws, lettre_statut


def _controles(wb, verifs: list[tuple[str, str]]):
    ws = wb.create_sheet("Controles")
    ws.append(["Vérification", "Résultat", "Attendu", "Verdict"])
    for c in ws[1]:
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = BLEU
    for i, (libelle, formule) in enumerate(verifs, start=2):
        ws.append([libelle, formule, 0, f'=IF(B{i}=C{i},"OK","À corriger")'])
    n = len(verifs) + 1
    ws.append([])
    ws.append(["Synthèse du classeur", f'=COUNTIF(D2:D{n},"À corriger")', 0,
               f'=IF(B{n + 2}=0,"Classeur cohérent","Classeur à corriger")'])
    ws[f"A{n + 2}"].font = Font(bold=True)
    ws.column_dimensions["A"].width = 80
    ws.column_dimensions["D"].width = 22
    return ws


def _vide(c: str, r: int) -> str:
    return f'{c}{r}=""'


def _nb_anomalies(feuille: str, lettre: str) -> str:
    """Lignes renseignées dont le statut n'est pas OK."""
    return f'=COUNTIFS({feuille}!{lettre}2:{lettre}{DERNIERE},"<>OK",{feuille}!A2:A{DERNIERE},"<>")'


def _sauver(wb, nom: str) -> Path:
    DOSSIER.mkdir(parents=True, exist_ok=True)
    chemin = DOSSIER / nom
    wb.save(chemin)
    return chemin


# ---------------------------------------------------------------------------------------------
# Classeurs
# ---------------------------------------------------------------------------------------------

def matrice_exigences() -> Path:
    wb, pl = _classeur("Matrice des exigences d'information (module 4)", [
        "Une ligne = une exigence, décrite par les dix attributs du module 4.",
        "Identifiant au format EX-DOM-NNN (DOM : domaine de la feuille Listes ; NNN : trois chiffres). Un identifiant ne se réutilise jamais.",
        "Le critère d'acceptation doit être mesurable (pourcentage, « zéro », « 100 % des … »).",
        "La ligne 2 est un EXEMPLE pédagogique : la remplacer.",
    ], {"Domaines": DOMAINES, "Jalons": JALONS, "Formats": FORMATS, "Controles": CONTROLES})
    colonnes = ["1. Identifiant", "2. Objectif (décision D-xx)", "3. Responsable", "4. Objet ou système (classe IFC)",
                "5. Information attendue", "6. Format", "7. Ligne LOIN", "8. Jalon", "9. Moyen de contrôle",
                "10. Critère d'acceptation", "Domaine (calculé)"]
    exemple = ["EX-CVC-001", "D-03 Démarrer la maintenance", "Entreprise CVC", "IfcUnitaryEquipment AIRHANDLER",
               "Fabricant, référence, n° de série, date de mise en service", "IFC + tableur", "LOIN-CVC-01", "DOE",
               "IDS", "100 % des CTA"]

    def statut(r):
        a = f"A{r}"
        return (f'=IF({a}="","",IF(OR(LEFT({a},3)<>"EX-",LEN({a})<>10,MID({a},7,1)<>"-",'
                f'NOT(ISNUMBER(VALUE(RIGHT({a},3))))),"Identifiant hors format EX-DOM-NNN",'
                f'IF(COUNTIF(Listes!$A$2:$A${len(DOMAINES) + 1},MID({a},4,3))=0,"Domaine inconnu",'
                f'IF(COUNTIF($A$2:$A${DERNIERE},{a})>1,"Identifiant en double",'
                f'IF(OR(B{r}="",C{r}="",D{r}="",E{r}="",F{r}="",H{r}="",I{r}="",J{r}=""),"Attribut manquant",'
                f'IF(AND(LEFT(I{r},3)="IDS",G{r}=""),"Ligne LOIN manquante",'
                f'IF(SUMPRODUCT(--ISNUMBER(SEARCH({{"%","zéro","100","aucun","tous","toutes","chaque"}},J{r})))=0,'
                f'"Critère non mesurable","OK")))))))')

    _feuille_saisie(wb, "Exigences", colonnes, [14, 26, 20, 28, 40, 14, 13, 12, 16, 26, 11], exemple, statut,
                    {6: "Formats", 8: "Jalons", 9: "Controles"}, pl,
                    calculees=[(11, lambda r: f'=IF(A{r}="","",MID(A{r},4,3))')])
    _controles(wb, [
        ("Exigences en anomalie (colonne Statut)", _nb_anomalies("Exigences", "L")),
        ("Identifiants en double", f'=SUMPRODUCT((Exigences!A2:A{DERNIERE}<>"")*(COUNTIF(Exigences!A2:A{DERNIERE},Exigences!A2:A{DERNIERE})>1))'),
        ("Exigences sans moyen de contrôle", f'=COUNTIFS(Exigences!A2:A{DERNIERE},"<>",Exigences!I2:I{DERNIERE},"")'),
    ])
    return _sauver(wb, "Matrice_Exigences.xlsx")


def matrice_usages() -> Path:
    wb, pl = _classeur("Matrice des usages BIM (module 5)", [
        "Les treize usages du cours sont prérenseignés. Pour chacun : Retenu (Oui/Non), décisions servies, sept questions.",
        "Un usage retenu doit servir au moins une décision (D-xx) et répondre aux sept questions.",
        "Un usage non retenu doit être justifié : l'EIR liste aussi ce qui n'est pas demandé.",
        "La liste d'usages est une liste de travail du cours, sans valeur normative.",
    ], {"OuiNon": OUI_NON, "Jalons": JALONS, "Formats": FORMATS})
    colonnes = ["Usage", "Retenu", "Décisions servies (D-xx)", "Justification si non retenu", "Objectif",
                "Acteurs", "Informations", "Livrables", "Formats", "Jalons", "Contrôles", "Exigences liées (EX-xxx)"]

    def statut(r):
        return (f'=IF(A{r}="","",IF(B{r}="","Choisir Oui ou Non",'
                f'IF(B{r}="Non",IF(D{r}="","Justifier le non-retenu","OK"),'
                f'IF(ISNUMBER(SEARCH("D-",C{r}))=FALSE,"Aucune décision servie",'
                f'IF(OR(E{r}="",F{r}="",G{r}="",H{r}="",I{r}="",J{r}="",K{r}=""),"Une des sept questions sans réponse",'
                f'IF(L{r}="","Aucune exigence liée","OK"))))))')

    ws, _ = _feuille_saisie(wb, "Usages", colonnes, [30, 9, 18, 28, 26, 20, 28, 22, 14, 14, 22, 20],
                            [], statut, {2: "OuiNon"}, pl)
    for i, u in enumerate(USAGES, start=2):
        ws.cell(row=i, column=1, value=u)
    for col, v in enumerate(["Oui", "D-03", None, "Démarrer la maintenance (EXEMPLE)", "Entreprises ; exploitant",
                             "Équipements maintenables", "Fichier de données, modèle", "IFC + tableur", "DOE",
                             "IDS", "EX-CVC-001"], start=2):
        if v:
            ws.cell(row=12, column=col, value=v)
    _controles(wb, [
        ("Usages en anomalie (colonne Statut)", _nb_anomalies("Usages", "M")),
        ("Usages sans décision Oui/Non", f'=COUNTIFS(Usages!A2:A{DERNIERE},"<>",Usages!B2:B{DERNIERE},"")'),
    ])
    return _sauver(wb, "Matrice_Usages_BIM.xlsx")


def matrice_loin() -> Path:
    wb, pl = _classeur("Matrice du niveau d'information nécessaire — LOIN (module 6, ISO 7817-1:2024)", [
        "Une ligne = un objet, un usage, un jalon, un producteur.",
        "Trois composantes : géométrie (détail, dimensionnalité, localisation, apparence, comportement), "
        "information alphanumérique, documentation.",
        "Coller dans la feuille Ref_Exigences la colonne Identifiant de la matrice des exigences : chaque ligne LOIN "
        "doit renvoyer à une exigence existante.",
        "Ne pas écrire de « LOD » global : décrire les besoins.",
    ], {"Jalons": JALONS, "Usages": USAGES, "Dimension": ["0D", "1D", "2D", "3D"]})
    ref = wb.create_sheet("Ref_Exigences")
    ref.append(["Identifiants d'exigences (coller ici)"])
    ref.append(["EX-CVC-001"])
    ref.column_dimensions["A"].width = 36
    colonnes = ["ID LOIN", "Exigence (EX-xxx)", "Objet (classe IFC)", "Usage", "Jalon", "Producteur",
                "Géométrie : détail", "Dimensionnalité", "Localisation", "Apparence", "Comportement paramétrique",
                "Alphanumérique : identification", "Alphanumérique : propriétés", "Documentation"]
    exemple = ["LOIN-CVC-01", "EX-CVC-001", "IfcUnitaryEquipment AIRHANDLER", "11. Exploitation-maintenance", "DOE",
               "Entreprise CVC", "Encombrement + zones d'accès", "3D", "Relative au local", "Symbolique", "Non exigé",
               "Nom, type", "Manufacturer, ModelReference, SerialNumber, InstallationDate", "Notice, PV de mise en service"]

    def statut(r):
        return (f'=IF(A{r}="","",IF(LEFT(A{r},5)<>"LOIN-","Identifiant hors format LOIN-DOM-NN",'
                f'IF(COUNTIF($A$2:$A${DERNIERE},A{r})>1,"Identifiant en double",'
                f'IF(B{r}="","Exigence non renseignée",'
                f'IF(COUNTIF(Ref_Exigences!$A$2:$A$1000,B{r})=0,"Exigence inexistante",'
                f'IF(OR(C{r}="",D{r}="",E{r}="",F{r}=""),"Cadre incomplet (objet, usage, jalon, producteur)",'
                f'IF(OR(G{r}="",H{r}="",M{r}="",N{r}=""),"Composante manquante",'
                f'IF(ISNUMBER(SEARCH("LOD",G{r}&M{r})),"LOD global interdit : décrire le besoin","OK"))))))))')

    _feuille_saisie(wb, "LOIN", colonnes, [13, 13, 26, 26, 11, 18, 22, 10, 16, 12, 14, 18, 36, 26], exemple, statut,
                    {4: "Usages", 5: "Jalons", 8: "Dimension"}, pl)
    _controles(wb, [
        ("Lignes LOIN en anomalie (colonne Statut)", _nb_anomalies("LOIN", "O")),
        ("Lignes renvoyant à une exigence inexistante",
         f'=SUMPRODUCT((LOIN!B2:B{DERNIERE}<>"")*(COUNTIF(Ref_Exigences!A2:A1000,LOIN!B2:B{DERNIERE})=0))'),
    ])
    return _sauver(wb, "Matrice_LOIN.xlsx")


def table_classification() -> Path:
    codes = yaml.safe_load((RACINE / "_sources" / "uniclass_verifies.yaml").read_text(encoding="utf-8"))
    wb, pl = _classeur("Table de classification — quatre champs distincts (module 7)", [
        "Quatre informations, quatre champs : classe IFC, code de classification, code article BPU, identifiant d'actif.",
        "Le code Uniclass doit figurer dans la feuille Codes_verifies (vérifié sur uniclass.thenbs.com, daté). "
        "Ajouter un code à cette feuille seulement après vérification.",
        f"Code BPU : laisser « {BPU} » tant que le BPU n'existe pas. Ne jamais inventer de code.",
        "Identifiant d'actif : format fixé par l'exploitant (GMAO), pas de valeur inventée.",
    ], {"Systemes": ["Uniclass 2015", "Classification propre au MOA", "Aucune"]})
    cv = wb.create_sheet("Codes_verifies")
    cv.append(["Code", "Titre officiel", "Table", "Statut", "URL", "Date de vérification"])
    for c in codes["codes"]:
        cv.append([c["code"], c["titre"], c["table"], c["statut"], c["url"], str(codes["date_consultation"])])
    for col, w in zip("ABCDEF", [18, 50, 18, 30, 50, 16]):
        cv.column_dimensions[col].width = w
    colonnes = ["Objet", "Classe IFC", "Type prédéfini", "Système de classification", "Code de classification",
                "Titre officiel (calculé)", "Code article BPU", "Identifiant d'actif (format)"]
    exemple = ["Porte battante", "IfcDoor", "DOOR", "Uniclass 2015", "Ss_25_30_20_39", None, BPU, "non exigé"]
    n = len(codes["codes"]) + 1

    def statut(r):
        return (f'=IF(A{r}="","",IF(B{r}="","Classe IFC manquante",'
                f'IF(LEFT(B{r},3)<>"Ifc","Classe IFC invalide",'
                f'IF(B{r}="IfcBuildingElementProxy","Objet générique : choisir une classe",'
                f'IF(AND(D{r}="Uniclass 2015",COUNTIF(Codes_verifies!$A$2:$A${n},E{r})=0),"Code Uniclass non vérifié",'
                f'IF(AND(D{r}="Uniclass 2015",ISNUMBER(SEARCH("NON EN USAGE",F{r}))),"Code Uniclass non en usage",'
                f'IF(OR(ISNUMBER(SEARCH("/",E{r})),ISNUMBER(SEARCH("art",E{r})),ISNUMBER(SEARCH("BPU",E{r}))),"Champs fusionnés : séparer BPU et classification",'
                f'IF(G{r}="","Code BPU vide : écrire « {BPU} »",'
                f'IF(H{r}="","Identifiant d\'actif : préciser le format ou « non exigé »","OK")))))))))')

    _feuille_saisie(wb, "Classification", colonnes, [24, 26, 16, 24, 20, 40, 32, 24], exemple, statut,
                    {4: "Systemes"}, pl,
                    calculees=[(6, lambda r: f'=IF(E{r}="","",IFERROR(INDEX(Codes_verifies!$B$2:$B${n},'
                                             f'MATCH(E{r},Codes_verifies!$A$2:$A${n},0))&" ("&INDEX(Codes_verifies!$D$2:$D${n},'
                                             f'MATCH(E{r},Codes_verifies!$A$2:$A${n},0))&")","—"))')])
    _controles(wb, [
        ("Lignes en anomalie (colonne Statut)", _nb_anomalies("Classification", "I")),
        ("Codes Uniclass non vérifiés",
         f'=SUMPRODUCT((Classification!D2:D{DERNIERE}="Uniclass 2015")*(COUNTIF(Codes_verifies!A2:A{n},Classification!E2:E{DERNIERE})=0))'),
    ])
    return _sauver(wb, "Table_Classification.xlsx")


def dictionnaire() -> Path:
    wb, pl = _classeur("Dictionnaire des propriétés (module 8, ISO 23386 et ISO 23387)", [
        "Standard IFC d'abord : vérifier dans les gabarits IFC 4.3 avant de créer une propriété.",
        "Une propriété propre au maître d'ouvrage est rangée dans un jeu préfixé MOA_ (jamais Pset_, réservé à buildingSMART).",
        "Renseigner l'équivalent IFC2x3 si des livraisons IFC2x3 sont admises (module 10).",
        "Coller dans Ref_Exigences les identifiants de la matrice des exigences.",
    ], {"Origines": ORIGINES, "Types": TYPES_IFC, "Jalons": JALONS})
    ref = wb.create_sheet("Ref_Exigences")
    ref.append(["Identifiants d'exigences (coller ici)"])
    ref.append(["EX-CVC-001"])
    ref.column_dimensions["A"].width = 36
    colonnes = ["ID propriété", "Nom métier (français)", "Origine", "Jeu de propriétés IFC 4.3", "Nom IFC 4.3",
                "Type IFC 4.3", "Unité", "Valeurs admises", "Objets (classe IFC)", "Jalon", "Responsable",
                "Exigence", "Jeu IFC2x3", "Nom IFC2x3", "Paramètre Revit (BEP du titulaire)"]
    exemple = ["PR-CVC-001-03", "Numéro de série", "Standard IFC 4.3", "Pset_ManufacturerOccurrence", "SerialNumber",
               "IfcIdentifier", "—", "non vide", "IfcUnitaryEquipment AIRHANDLER", "DOE", "Entreprise CVC", "EX-CVC-001",
               "Pset_ManufacturerOccurrence", "SerialNumber", "à déclarer dans le BEP"]

    def statut(r):
        return (f'=IF(A{r}="","",IF(LEFT(A{r},3)<>"PR-","Identifiant hors format PR-DOM-NNN-NN",'
                f'IF(COUNTIF($A$2:$A${DERNIERE},A{r})>1,"Identifiant en double",'
                f'IF(OR(B{r}="",C{r}="",D{r}="",E{r}="",F{r}="",H{r}="",I{r}=""),"Champ obligatoire manquant",'
                f'IF(AND(C{r}="Propre au MOA",LEFT(D{r},5)="Pset_"),"Préfixe Pset_ réservé : utiliser MOA_",'
                f'IF(AND(C{r}="Standard IFC 4.3",LEFT(D{r},5)<>"Pset_"),"Propriété standard : jeu Pset_ attendu",'
                f'IF(COUNTIF(Listes!$B$2:$B${len(TYPES_IFC) + 1},F{r})=0,"Type IFC hors liste",'
                f'IF(OR(L{r}="",COUNTIF(Ref_Exigences!$A$2:$A$1000,L{r})=0),"Exigence inexistante",'
                f'IF(AND(M{r}<>"",LEFT(M{r},5)="Pset_",C{r}="Propre au MOA"),"IFC2x3 : préfixe Pset_ réservé","OK")))))))))')

    _feuille_saisie(wb, "Dictionnaire", colonnes, [15, 24, 18, 30, 22, 24, 8, 22, 26, 10, 18, 12, 28, 20, 22],
                    exemple, statut, {3: "Origines", 6: "Types", 10: "Jalons"}, pl)
    _controles(wb, [
        ("Propriétés en anomalie (colonne Statut)", _nb_anomalies("Dictionnaire", "P")),
        ("Jeux propres préfixés Pset_",
         f'=COUNTIFS(Dictionnaire!C2:C{DERNIERE},"Propre au MOA",Dictionnaire!D2:D{DERNIERE},"Pset_*")'),
    ])
    return _sauver(wb, "Dictionnaire_Proprietes.xlsx")


# ---------------------------------------------------------------------------------------------
# Modèles Word
# ---------------------------------------------------------------------------------------------

def _questions_module_3() -> list[tuple[str, str, str]]:
    texte = (RACINE / "_sources" / "modules" / "module_03.md").read_text(encoding="utf-8")
    return re.findall(r"^\| ([A-H]\. [^|]+?) \| ([A-H]\d) \| (.+?) \|$", texte, re.M)


def questionnaire_moa() -> Path:
    questions = _questions_module_3()
    assert len(questions) == 64, len(questions)
    doc = DocumentCours("Questionnaire d'entretien du maître d'ouvrage",
                        "Modèle du module 3 : 64 questions en 8 rubriques, à remplir pendant les entretiens",
                        "1.0 — modèle (étape 7)")
    doc.page_de_garde()
    doc.table_des_matieres()
    doc.titre_non_numerote("Mode d'emploi")
    for t in ["Envoyer à chaque interlocuteur les rubriques qui le concernent, quelques jours avant l'entretien.",
              "Pendant l'entretien, remonter de la préoccupation à l'information : « Pourquoi en avez-vous besoin ? "
              "Qui l'utilisera ? Quand ? Comment saurez-vous qu'elle est bonne ? »",
              "Après l'entretien, reporter chaque décision dans le registre des besoins (identifiant D-xx)."]:
        doc.puce(t)
    doc.tableau(["Projet", "Interlocuteur", "Service", "Date", "Animateur"], [["", "", "", "", ""]])
    rubriques: dict[str, list] = {}
    for rubrique, num, q in questions:
        rubriques.setdefault(rubrique, []).append([num, q, "", ""])
    for rubrique, lignes in rubriques.items():
        doc.titre_numerote(rubrique, 1)
        doc.tableau(["N°", "Question", "Réponse", "Décision D-xx"], lignes, largeurs_cm=[1.2, 7.0, 6.0, 2.3])
    doc.titre_numerote("Synthèse de l'entretien", 1)
    doc.tableau(["D-xx", "Décision", "Information nécessaire", "Utilisateur", "Jalon", "Critère d'acceptation"],
                [["D-01", "", "", "", "", ""], ["D-02", "", "", "", "", ""], ["D-03", "", "", "", "", ""]])
    return doc.enregistrer(DOSSIER / "Questionnaire_MOA.docx")


CHAPITRES_EIR = [
    ("Objet, périmètre et statut du document", "Marché",
     ["Ce que couvre l'EIR (phases, lots) ; version et date.", "Place dans le marché : renvoi par le CPS (clause C1)."],
     "Le présent document fixe les exigences d'échange d'information du maître d'ouvrage pour [projet]. Version [n°] du [date]."),
    ("Présentation du projet et du maître d'ouvrage", "Programme",
     ["Description courte, localisation, contraintes principales.", "Ne pas recopier le programme entier."], ""),
    ("Objectifs du maître d'ouvrage", "Registre des besoins (module 3)",
     ["Les décisions D-xx du registre, reformulées.", "Chaque objectif sera cité par au moins une exigence."], ""),
    ("Usages BIM retenus", "Matrice des usages (module 5)",
     ["Usages retenus et décisions servies.", "Usages non retenus, avec leur justification.",
      "Dire si les quantités extraites sont contractuelles ou informatives."], ""),
    ("Acteurs, rôles et responsabilités", "Organigramme du projet (module 2)",
     ["Maître d'ouvrage, AMO, partie désignée principale, équipes de production.", "Qui accepte les livraisons."], ""),
    ("Références normatives et documents applicables", "Référentiel des sources",
     ["Chaque norme avec son édition et son statut à la date de rédaction.", "Ne citer que ce qui est appliqué."], ""),
    ("Exigences d'information", "Matrice des exigences (module 4)",
     ["Renvoi à la matrice en annexe ; dix attributs par exigence.", "Chaque « doit » = une exigence = un contrôle."],
     "Le titulaire du lot [lot] doit livrer, au jalon [jalon], [objets] portant les propriétés [PR-xxx]. "
     "Exigence [EX-xxx], contrôlée par [IDS-xxx] ; critère : [100 % …]."),
    ("Niveau d'information nécessaire", "Matrice LOIN (module 6)",
     ["Principe de l'ISO 7817-1:2024 ; matrice LOIN en annexe.", "Interdire le remplacement par un « LOD » global."], ""),
    ("Classification et identification", "Table de classification (module 7)",
     ["Système, table et version ; mécanisme IFC (référence de classification).",
      "Quatre champs séparés ; format des identifiants d'actifs de l'exploitant."], ""),
    ("Dictionnaire des propriétés", "Dictionnaire (module 8)",
     ["Règle « standard d'abord » ; jeux propres préfixés MOA_.", "Dictionnaire en annexe ; équivalents IFC2x3 si admis."], ""),
    ("Formats et standards d'échange", "Usages et politique du MOA",
     ["IFC 4.3 de référence ; IFC2x3 admis ou non, et à quelles conditions.", "BCF, PDF, tableur."], ""),
    ("Environnement commun de données, nommage et états", "Processus ISO 19650 (module 2)",
     ["Plateforme, états des conteneurs, nommage, métadonnées obligatoires."], ""),
    ("Jalons et plan de livraison", "Calendrier du marché",
     ["Liste des livraisons, événements déclencheurs, contenu attendu."], ""),
    ("Méthode de vérification", "IDS et revues (modules 10 et 11)",
     ["Ce qui est contrôlé par IDS, ce qui est revu, par qui, avec quel outil, en combien de temps."],
     "Le maître d'ouvrage vérifie chaque livraison IFC avec les fichiers IDS de l'annexe [n°], de la même version IFC "
     "que la livraison, dans un délai de [durée]."),
    ("Critères d'acceptation et non-conformités", "Contrat (module 13)",
     ["Seuils ; anomalies en BCF ; délai de correction.", "Conséquences contractuelles : renvoi au CPS."], ""),
    ("Réception et DOE numérique", "Usage 10",
     ["Contenu du DOE numérique ; documents liés aux objets."], ""),
    ("Exploitation, GMAO et modèle d'information de l'actif", "Usages 11 à 13",
     ["Données transmises à la GMAO, format d'import, contrôle avant import.", "Mise à jour après réception."], ""),
    ("Annexes", "Matrices, dictionnaire, IDS, gabarits",
     ["Annexe A : clauses types à valider juridiquement.", "Annexe B : fichiers IDS (par version IFC).",
      "Annexes C et suivantes : matrices, dictionnaire, table de classification, versionnées."], ""),
]


def modele_eir() -> Path:
    doc = DocumentCours("Modèle d'EIR — Exigences d'échange d'information",
                        "Modèle du module 9 : 18 chapitres à compléter à partir des matrices des modules 3 à 8",
                        "1.0 — modèle (étape 7)")
    doc.page_de_garde()
    doc.table_des_matieres()
    doc.titre_non_numerote("Mode d'emploi du modèle")
    doc.encadre("Pratique", "Remplacer chaque texte entre crochets. Les encadrés « Pratique » sont des consignes de "
                "rédaction : les supprimer avant publication. L'EIR assemble les matrices ; il n'invente aucune information.")
    doc.tableau(["Projet", "Maître d'ouvrage", "Version", "Date", "Rédacteur"], [["[ ]", "[ ]", "[ ]", "[ ]", "[ ]"]])
    for titre, source, consignes, exemple in CHAPITRES_EIR:
        doc.titre_numerote(titre, 1)
        doc.encadre("Pratique", f"Source : {source}. " + " ".join(consignes))
        if exemple:
            p = doc.doc.add_paragraph()
            ajouter_texte_enrichi(p, f"**Formulation type :** « {exemple} »")
        p = doc.doc.add_paragraph()
        run = p.add_run("[À compléter]")
        run.italic = True
        run.font.size = Pt(10)
    return doc.enregistrer(DOSSIER / "Modele_EIR.docx")


def generer() -> list[Path]:
    return [matrice_exigences(), matrice_usages(), matrice_loin(), table_classification(), dictionnaire(),
            questionnaire_moa(), modele_eir()]


if __name__ == "__main__":
    for c in generer():
        print(c)
