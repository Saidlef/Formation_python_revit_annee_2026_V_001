"""Valide les fichiers IDS contre le schéma officiel et les exécute sur les IFC de test.

Deux variantes : IFC 4.3 (référence, IDS_Exemples) et IFC2X3 (IDS_Exemples_IFC2X3).
Produit dans 04_IDS/Rapports_Controle/ (et Rapports_Controle/IFC2X3/ pour la variante) :
  - un rapport HTML et un rapport JSON par couple (IDS, IFC), et un BCF s'il y a des anomalies ;
  - Synthese_controles.md : tableau de toutes les spécifications et de leur résultat.
"""

import json
from pathlib import Path

import ifcopenshell
from ifctester import ids as ids_module
from ifctester import reporter

RACINE = Path(__file__).resolve().parent.parent
DOSSIER_IDS = RACINE / "04_IDS" / "IDS_Exemples"
DOSSIER_IFC = RACINE / "04_IDS" / "Fichiers_IFC_Test"
DOSSIER_RAPPORTS = RACINE / "04_IDS" / "Rapports_Controle"

# variante : (dossier des IDS, suffixe des fichiers IFC de test, dossier des rapports)
VARIANTES = {
    "IFC4X3_ADD2": (DOSSIER_IDS, "", DOSSIER_RAPPORTS),
    "IFC2X3": (RACINE / "04_IDS" / "IDS_Exemples_IFC2X3", "_IFC2X3", DOSSIER_RAPPORTS / "IFC2X3"),
}

# Quel IDS s'applique à quel cas
CORRESPONDANCE = {
    "IDS-ARC-001": "Cas_A_Batiment",
    "IDS-STR-001": "Cas_A_Batiment",
    "IDS-CVC-001": "Cas_A_Batiment",
    "IDS-GEN-001": "Cas_A_Batiment",
    "IDS-ELE-001": "Cas_B_Poste_Source",
    "IDS-STR-002": "Cas_B_Poste_Source",
}


def valider_schema(chemin_ids: Path):
    """Validation XSD (schéma IDS 1.0 fourni par IfcTester) puis chargement."""
    return ids_module.open(str(chemin_ids), validate=True)


def code_ids(chemin_ids: Path) -> str:
    """« IDS-ARC-001_IFC2X3_Portes... » -> « IDS-ARC-001 »."""
    return "-".join(chemin_ids.stem.split("_")[0].split("-")[:3])


def controler(chemin_ids: Path, chemin_ifc: Path, dossier_rapports: Path = DOSSIER_RAPPORTS) -> dict:
    spec = valider_schema(chemin_ids)
    modele = ifcopenshell.open(str(chemin_ifc))
    spec.validate(modele)
    json_rep = reporter.Json(spec)
    json_rep.report()
    dossier_rapports.mkdir(parents=True, exist_ok=True)
    base = dossier_rapports / f"{code_ids(chemin_ids)}__{chemin_ifc.stem}"
    json_rep.to_file(str(base.with_suffix(".json")))
    html = reporter.Html(spec)
    html.report()
    html.to_file(str(base.with_suffix(".html")))
    # Anomalies au format BCF (version 2.1 produite par IfcTester), seulement s'il y en a
    if any(not s.status for s in spec.specifications):
        bcf = reporter.Bcf(spec)
        bcf.report()
        bcf.to_file(str(base.with_suffix(".bcf")))
    return json.loads(base.with_suffix(".json").read_text(encoding="utf-8"))


def tout_controler() -> list[dict]:
    lignes = []
    for version, (dossier_ids, suffixe, dossier_rapports) in VARIANTES.items():
        lignes_variante = []
        for chemin_ids in sorted(dossier_ids.glob("*.ids")):
            cas = CORRESPONDANCE[code_ids(chemin_ids)]
            for etat in ("conforme", "fautif"):
                chemin_ifc = DOSSIER_IFC / f"{cas}{suffixe}_{etat}.ifc"
                resultat = controler(chemin_ids, chemin_ifc, dossier_rapports)
                for s in resultat["specifications"]:
                    lignes_variante.append({
                        "version": version, "ids": chemin_ids.name, "ifc": chemin_ifc.name,
                        "specification": s["name"], "statut": "Conforme" if s["status"] else "Non conforme",
                        "objets_controles": s.get("total_applicable", 0),
                        "objets_conformes": s.get("total_applicable_pass", 0),
                        "objets_non_conformes": s.get("total_applicable_fail", 0),
                    })
        _ecrire_synthese(lignes_variante, dossier_rapports, version)
        lignes += lignes_variante
    return lignes


def _ecrire_synthese(lignes: list[dict], dossier: Path, version: str) -> None:
    entete = "| IDS | IFC | Spécification | Objets contrôlés | Conformes | Non conformes | Statut |\n| --- | --- | --- | --- | --- | --- | --- |\n"
    corps = "".join(
        f"| {l['ids']} | {l['ifc']} | {l['specification']} | {l['objets_controles']} | "
        f"{l['objets_conformes']} | {l['objets_non_conformes']} | {l['statut']} |\n" for l in lignes)
    texte = (f"# Synthèse des contrôles IDS sur les IFC de test — {version}\n\n"
             "Généré par _scripts/controler_ids.py (IfcTester). Les fichiers IDS ont d'abord été validés "
             "contre le schéma XSD IDS 1.0.\n\n" + entete + corps)
    (dossier / "Synthese_controles.md").write_text(texte, encoding="utf-8")


if __name__ == "__main__":
    for ligne in tout_controler():
        print(ligne)
