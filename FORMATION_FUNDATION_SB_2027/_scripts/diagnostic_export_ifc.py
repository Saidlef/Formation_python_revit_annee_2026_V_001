"""Diagnostic rapide d'un export IFC, avant tout contrôle IDS (fascicule 6).

Le script ne remplace ni une visionneuse ni le contrôle IDS : il répond en quelques
secondes aux questions « ce fichier vaut-il la peine d'être contrôlé ? » et
« pourquoi est-il si lourd ? ».

Usage : python diagnostic_export_ifc.py fichier.ifc [--json rapport.json]

Code de sortie : 0 si aucun point bloquant, 1 sinon.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

import ifcopenshell
import ifcopenshell.util.element as util_element

# Seuils pédagogiques : à ajuster dans le protocole de contrôle du projet.
SEUIL_PROXY = 0.05            # plus de 5 % d'objets en IfcBuildingElementProxy : bloquant
CLASSES_TRES_LOURDES = ("IfcTriangulatedFaceSet", "IfcPolygonalFaceSet", "IfcFacetedBrep", "IfcAdvancedBrep")


def lire_entete(chemin: Path) -> dict:
    """Lit l'en-tête STEP en texte : il dit quel logiciel et quel exportateur ont produit le fichier."""
    entete = {}
    with chemin.open(encoding="utf-8", errors="replace") as f:
        texte = ""
        for ligne in f:
            texte += ligne
            if ligne.strip().startswith("ENDSEC"):
                break
    vue = re.search(r"FILE_DESCRIPTION\(\((.*?)\)", texte, re.S)
    nom = re.search(r"FILE_NAME\((.*?)\);", texte, re.S)
    entete["description"] = vue.group(1).replace("'", "") if vue else ""
    if nom:
        champs = re.findall(r"'([^']*)'", nom.group(1))
        # FILE_NAME : nom, date, auteur(s), organisation(s), préprocesseur, système d'origine, autorisation
        entete["date"] = champs[1] if len(champs) > 1 else ""
        entete["preprocesseur"] = champs[-3] if len(champs) >= 3 else ""
        entete["systeme_origine"] = champs[-2] if len(champs) >= 2 else ""
    return entete


def stockage(element, modele) -> str | None:
    """Renvoie le nom de l'étage (ou de l'espace) qui contient l'élément, s'il existe."""
    conteneur = util_element.get_container(element)
    return conteneur.Name if conteneur else None


def arbre_spatial(modele) -> list[str]:
    """Décrit l'arbre Projet > Site > Bâtiment > Étages > Espaces, avec un retrait par niveau."""
    lignes = []

    def parcourir(objet, niveau):
        if objet.is_a("IfcSpace") and niveau > 4:
            return
        lignes.append("  " * niveau + f"{objet.is_a()} « {objet.Name or ''} »"
                      + (f" ({objet.LongName})" if getattr(objet, "LongName", None) else ""))
        for rel in getattr(objet, "IsDecomposedBy", []) or []:
            for enfant in rel.RelatedObjects:
                parcourir(enfant, niveau + 1)

    for projet in modele.by_type("IfcProject"):
        parcourir(projet, 0)
    return lignes


def jeux_de_proprietes(modele) -> dict:
    """Sépare les jeux standard (Pset_, Qto_) des jeux propres à l'organisation."""
    noms = Counter()
    for rel in modele.by_type("IfcRelDefinesByProperties"):
        definition = rel.RelatingPropertyDefinition
        if definition.is_a("IfcPropertySet") or definition.is_a("IfcElementQuantity"):
            noms[definition.Name] += len(rel.RelatedObjects)
    for t in modele.by_type("IfcTypeObject"):
        for definition in t.HasPropertySets or []:
            noms[definition.Name] += 1
    standard = {n: v for n, v in noms.items() if n and n.startswith(("Pset_", "Qto_"))}
    organisation = {n: v for n, v in noms.items() if n not in standard}
    return {"standard": dict(sorted(standard.items())), "organisation": dict(sorted(organisation.items()))}


def diagnostiquer(chemin: Path) -> dict:
    modele = ifcopenshell.open(str(chemin))
    schema = modele.schema_identifier if hasattr(modele, "schema_identifier") else modele.schema
    elements = [e for e in modele.by_type("IfcElement") if not e.is_a("IfcFeatureElement")]
    par_classe = Counter(e.is_a() for e in elements)
    proxies = par_classe.get("IfcBuildingElementProxy", 0)

    guids = Counter(e.GlobalId for e in modele.by_type("IfcRoot"))
    doublons = sorted(g for g, n in guids.items() if n > 1)

    hors_etage = [e for e in elements if stockage(e, modele) is None]
    sans_pset = [e for e in elements if not util_element.get_psets(e)]

    georef = bool(modele.schema != "IFC2X3" and modele.by_type("IfcMapConversion"))
    unites = []
    for u in modele.by_type("IfcSIUnit"):
        unites.append(f"{u.UnitType}:{(u.Prefix or '')}{u.Name}")

    geometrie = Counter()
    for classe in CLASSES_TRES_LOURDES:
        try:
            geometrie[classe] = len(modele.by_type(classe))
        except RuntimeError:  # classe absente du schéma (ex. IFC2X3)
            pass

    espaces = modele.by_type("IfcSpace")
    zones = modele.by_type("IfcZone")
    espaces_en_zone = {o.id() for z in zones for rel in z.IsGroupedBy or [] for o in rel.RelatedObjects}
    espaces_sans_zone = [s for s in espaces if s.id() not in espaces_en_zone]
    psets = jeux_de_proprietes(modele)
    psets_en_double = []
    for e in elements:
        noms = Counter(r.RelatingPropertyDefinition.Name for r in e.IsDefinedBy or []
                       if r.is_a("IfcRelDefinesByProperties"))
        psets_en_double += [f"{e.Name} : {n} x{k}" for n, k in noms.items() if k > 1]

    taille = chemin.stat().st_size
    bloquants, alertes = [], []
    if doublons:
        bloquants.append(f"{len(doublons)} GlobalId en double")
    if elements and proxies / len(elements) > SEUIL_PROXY:
        bloquants.append(f"{proxies} IfcBuildingElementProxy sur {len(elements)} éléments "
                         f"({proxies / len(elements):.0%}) : revoir le mappage des catégories")
    if hors_etage:
        bloquants.append(f"{len(hors_etage)} éléments rattachés à aucun étage")
    if not modele.by_type("IfcSpace"):
        alertes.append("aucun IfcSpace : les locaux sont-ils exportés ?")
    if espaces and not zones:
        alertes.append("aucun IfcZone : les zones (fonctionnelles, sécurité incendie, CVC) ne sont pas exportées")
    elif espaces_sans_zone:
        alertes.append(f"{len(espaces_sans_zone)} espaces rattachés à aucune zone")
    if psets_en_double:
        bloquants.append(f"{len(psets_en_double)} jeux de propriétés exportés deux fois sur le même objet "
                         "(jeu standard redéfini dans le fichier utilisateur ?)")
    if not psets["organisation"]:
        alertes.append("aucun jeu de propriétés propre à l'organisation")
    if modele.schema != "IFC2X3" and not georef:
        alertes.append("aucun IfcMapConversion : géoréférencement absent")
    if sans_pset:
        alertes.append(f"{len(sans_pset)} éléments sans aucun jeu de propriétés")

    return {
        "fichier": chemin.name,
        "taille_octets": taille,
        "schema": schema,
        "entete": lire_entete(chemin),
        "nb_entites_total": len(list(modele)),
        "nb_elements": len(elements),
        "elements_par_classe": dict(par_classe.most_common()),
        "nb_etages": len(modele.by_type("IfcBuildingStorey")),
        "nb_espaces": len(espaces),
        "nb_zones": len(zones),
        "espaces_sans_zone": [f"{s.Name} {s.LongName or ''}".strip() for s in espaces_sans_zone],
        "arbre_spatial": arbre_spatial(modele),
        "jeux_de_proprietes": psets,
        "psets_en_double": psets_en_double,
        "proxies": proxies,
        "guid_doublons": doublons,
        "hors_etage": [f"{e.is_a()} {e.GlobalId} {e.Name}" for e in hors_etage],
        "sans_pset": [f"{e.is_a()} {e.GlobalId} {e.Name}" for e in sans_pset],
        "georeference": georef,
        "unites": unites,
        "geometrie_lourde": dict(geometrie),
        "bloquants": bloquants,
        "alertes": alertes,
    }


def afficher(r: dict) -> None:
    e = r["entete"]
    print(f"Fichier      : {r['fichier']} ({r['taille_octets'] / 1024:.1f} Ko)")
    print(f"Schéma       : {r['schema']}  |  vue : {e.get('description', '')}")
    print(f"Produit par  : {e.get('systeme_origine', '')}  |  exportateur : {e.get('preprocesseur', '')}")
    print(f"Contenu      : {r['nb_elements']} éléments, {r['nb_etages']} étages, {r['nb_espaces']} espaces, "
          f"{r['nb_zones']} zones, {r['nb_entites_total']} entités au total")
    print("Arbre spatial :")
    for ligne in r["arbre_spatial"]:
        print("   " + ligne)
    print("Psets standard     : " + (", ".join(r["jeux_de_proprietes"]["standard"]) or "aucun"))
    print("Psets organisation : " + (", ".join(r["jeux_de_proprietes"]["organisation"]) or "aucun"))
    print("Classes      : " + ", ".join(f"{k} {v}" for k, v in r["elements_par_classe"].items()))
    print(f"Géoréférence : {'oui' if r['georeference'] else 'non'}  |  unités : {', '.join(r['unites'])}")
    print("Bloquants    : " + ("; ".join(r["bloquants"]) or "aucun"))
    print("Alertes      : " + ("; ".join(r["alertes"]) or "aucune"))


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("ifc", type=Path)
    p.add_argument("--json", type=Path, help="écrire aussi le diagnostic en JSON")
    args = p.parse_args(argv)
    rapport = diagnostiquer(args.ifc)
    afficher(rapport)
    if args.json:
        args.json.write_text(json.dumps(rapport, ensure_ascii=False, indent=2), encoding="utf-8")
    return 1 if rapport["bloquants"] else 0


if __name__ == "__main__":
    sys.exit(main())
