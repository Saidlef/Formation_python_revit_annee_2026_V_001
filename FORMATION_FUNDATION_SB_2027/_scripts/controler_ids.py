"""Valide les fichiers IDS contre le schéma officiel et les exécute sur les IFC de test.

Produit dans 04_IDS/Rapports_Controle/ :
  - un rapport HTML et un rapport JSON par couple (IDS, IFC) ;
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


def controler(chemin_ids: Path, chemin_ifc: Path) -> dict:
    spec = valider_schema(chemin_ids)
    modele = ifcopenshell.open(str(chemin_ifc))
    spec.validate(modele)
    json_rep = reporter.Json(spec)
    json_rep.report()
    base = DOSSIER_RAPPORTS / f"{chemin_ids.stem.split('_')[0]}__{chemin_ifc.stem}"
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
    DOSSIER_RAPPORTS.mkdir(parents=True, exist_ok=True)
    lignes = []
    for chemin_ids in sorted(DOSSIER_IDS.glob("*.ids")):
        code = "-".join(chemin_ids.stem.split("_")[0].split("-")[:3])
        cas = CORRESPONDANCE[code]
        for etat in ("conforme", "fautif"):
            chemin_ifc = DOSSIER_IFC / f"{cas}_{etat}.ifc"
            resultat = controler(chemin_ids, chemin_ifc)
            for s in resultat["specifications"]:
                lignes.append({
                    "ids": chemin_ids.name, "ifc": chemin_ifc.name, "specification": s["name"],
                    "statut": "Conforme" if s["status"] else "Non conforme",
                    "objets_controles": s.get("total_applicable", 0),
                    "objets_conformes": s.get("total_applicable_pass", 0),
                    "objets_non_conformes": s.get("total_applicable_fail", 0),
                })
    _ecrire_synthese(lignes)
    return lignes


def _ecrire_synthese(lignes: list[dict]) -> None:
    entete = "| IDS | IFC | Spécification | Objets contrôlés | Conformes | Non conformes | Statut |\n| --- | --- | --- | --- | --- | --- | --- |\n"
    corps = "".join(
        f"| {l['ids']} | {l['ifc']} | {l['specification']} | {l['objets_controles']} | "
        f"{l['objets_conformes']} | {l['objets_non_conformes']} | {l['statut']} |\n" for l in lignes)
    texte = ("# Synthèse des contrôles IDS sur les IFC de test\n\n"
             "Généré par _scripts/controler_ids.py (IfcTester). Les fichiers IDS ont d'abord été validés "
             "contre le schéma XSD IDS 1.0.\n\n" + entete + corps)
    (DOSSIER_RAPPORTS / "Synthese_controles.md").write_text(texte, encoding="utf-8")


if __name__ == "__main__":
    for ligne in tout_controler():
        print(ligne)
