"""Génère les fichiers de jeux de propriétés utilisateur de l'exportateur IFC de Revit.

Source : 03_EXEMPLES/Export_Revit/Correspondance_Psets_Revit_IFC.csv (table de correspondance).
Sorties : MOA_Psets_IFC4X3.txt et MOA_Psets_IFC2X3.txt, dans le même dossier.

Seules les propriétés propres à l'organisation (jeux MOA_) vont dans ces fichiers : les
jeux standard Pset_ sont produits par l'option « jeux de propriétés IFC communs » de
l'exportateur, et le préfixe Pset_ est réservé à buildingSMART.

Format (manuel openBIM Autodesk pour Revit, 2022) : texte UTF-8, champs séparés par des
tabulations ; une ligne « PropertySet: » par jeu (nom, I ou T, classes IFC), puis une ligne
par propriété (nom IFC, type de donnée, paramètre Revit s'il porte un autre nom).
"""

from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
DOSSIER = RACINE / "03_EXEMPLES" / "Export_Revit"
TABLE = DOSSIER / "Correspondance_Psets_Revit_IFC.csv"
VARIANTES = {
    "IFC4X3": ("Jeu IFC 4.3", "Propriété IFC 4.3"),
    "IFC2X3": ("Jeu IFC2x3", "Propriété IFC2x3"),
}


def lire_table(chemin: Path = TABLE) -> list[dict]:
    with chemin.open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f, delimiter=";"))


def jeux_organisation(lignes: list[dict], variante: str) -> dict:
    col_jeu, col_prop = VARIANTES[variante]
    jeux: dict[str, dict] = defaultdict(lambda: {"classes": [], "proprietes": []})
    for l in lignes:
        jeu = l[col_jeu].strip()
        if jeu.startswith("Pset_"):
            continue
        if not jeu.startswith("MOA_"):
            raise ValueError(f"{jeu} : un jeu propre à l'organisation doit commencer par MOA_")
        for classe in (c.strip() for c in l["Classes IFC 4.3"].split(",")):
            if classe not in jeux[jeu]["classes"]:
                jeux[jeu]["classes"].append(classe)
        prop = (l[col_prop].strip(), l["Type de donnée (fichier Revit)"].strip(), l["Paramètre Revit (exemple)"].strip())
        if prop not in jeux[jeu]["proprietes"]:
            jeux[jeu]["proprietes"].append(prop)
    return dict(jeux)


def ecrire(variante: str, sortie: Path | None = None) -> Path:
    jeux = jeux_organisation(lire_table(), variante)
    lignes = [
        f"# Jeux de propriétés de l'organisation, variante {variante}.",
        "# Généré par _scripts/generer_psets_revit.py depuis Correspondance_Psets_Revit_IFC.csv : ne pas modifier à la main.",
        "# Exemple pédagogique : noms de paramètres Revit à adapter au gabarit du projet.",
    ]
    for nom, jeu in jeux.items():
        classes = ",".join(jeu["classes"])
        if variante == "IFC2X3":  # en IFC2x3, CTA et groupes sortent en IfcEnergyConversionDevice
            classes = classes.replace("IfcUnitaryEquipment", "IfcEnergyConversionDevice")
            classes = classes.replace("IfcElectricGenerator", "IfcEnergyConversionDevice")
            classes = ",".join(dict.fromkeys(classes.split(",")))
        lignes.append(f"PropertySet:\t{nom}\tI\t{classes}")
        for prop, type_donnee, parametre in jeu["proprietes"]:
            lignes.append(f"\t{prop}\t{type_donnee}\t{parametre}" if parametre != prop else f"\t{prop}\t{type_donnee}")
        lignes.append("")
    chemin = sortie or DOSSIER / f"MOA_Psets_{variante}.txt"
    chemin.write_text("\n".join(lignes), encoding="utf-8")
    return chemin


if __name__ == "__main__":
    for v in VARIANTES:
        print(ecrire(v))
