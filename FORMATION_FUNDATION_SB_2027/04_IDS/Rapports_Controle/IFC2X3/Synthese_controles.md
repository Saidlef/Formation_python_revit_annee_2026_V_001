# Synthèse des contrôles IDS sur les IFC de test — IFC2X3

Généré par _scripts/controler_ids.py (IfcTester). Les fichiers IDS ont d'abord été validés contre le schéma XSD IDS 1.0.

| IDS | IFC | Spécification | Objets contrôlés | Conformes | Non conformes | Statut |
| --- | --- | --- | --- | --- | --- | --- |
| IDS-ARC-001_IFC2X3_Portes_coupe_feu.ids | Cas_A_Batiment_IFC2X3_conforme.ifc | EX-ARC-001 Degré coupe-feu des portes | 3 | 3 | 0 | Conforme |
| IDS-ARC-001_IFC2X3_Portes_coupe_feu.ids | Cas_A_Batiment_IFC2X3_fautif.ifc | EX-ARC-001 Degré coupe-feu des portes | 3 | 2 | 1 | Non conforme |
| IDS-CVC-001_IFC2X3_Equipements_maintenables.ids | Cas_A_Batiment_IFC2X3_conforme.ifc | EX-CVC-001 Données GMAO des CTA | 1 | 1 | 0 | Conforme |
| IDS-CVC-001_IFC2X3_Equipements_maintenables.ids | Cas_A_Batiment_IFC2X3_fautif.ifc | EX-CVC-001 Données GMAO des CTA | 1 | 0 | 1 | Non conforme |
| IDS-ELE-001_IFC2X3_Transformateurs_HT_MT.ids | Cas_B_Poste_Source_IFC2X3_conforme.ifc | EX-ELE-001 Données des transformateurs | 2 | 2 | 0 | Conforme |
| IDS-ELE-001_IFC2X3_Transformateurs_HT_MT.ids | Cas_B_Poste_Source_IFC2X3_fautif.ifc | EX-ELE-001 Données des transformateurs | 2 | 1 | 1 | Non conforme |
| IDS-GEN-001_IFC2X3_Classification_et_objets_generiques.ids | Cas_A_Batiment_IFC2X3_conforme.ifc | EX-GEN-001 Classification des murs | 2 | 2 | 0 | Conforme |
| IDS-GEN-001_IFC2X3_Classification_et_objets_generiques.ids | Cas_A_Batiment_IFC2X3_conforme.ifc | EX-GEN-002 Aucun objet générique | 0 | 0 | 0 | Conforme |
| IDS-GEN-001_IFC2X3_Classification_et_objets_generiques.ids | Cas_A_Batiment_IFC2X3_fautif.ifc | EX-GEN-001 Classification des murs | 2 | 1 | 1 | Non conforme |
| IDS-GEN-001_IFC2X3_Classification_et_objets_generiques.ids | Cas_A_Batiment_IFC2X3_fautif.ifc | EX-GEN-002 Aucun objet générique | 1 | 1 | 0 | Non conforme |
| IDS-STR-001_IFC2X3_Elements_beton.ids | Cas_A_Batiment_IFC2X3_conforme.ifc | EX-STR-001a Poutres béton | 1 | 1 | 0 | Conforme |
| IDS-STR-001_IFC2X3_Elements_beton.ids | Cas_A_Batiment_IFC2X3_conforme.ifc | EX-STR-001b Poteaux béton | 1 | 1 | 0 | Conforme |
| IDS-STR-001_IFC2X3_Elements_beton.ids | Cas_A_Batiment_IFC2X3_fautif.ifc | EX-STR-001a Poutres béton | 1 | 0 | 1 | Non conforme |
| IDS-STR-001_IFC2X3_Elements_beton.ids | Cas_A_Batiment_IFC2X3_fautif.ifc | EX-STR-001b Poteaux béton | 1 | 0 | 1 | Non conforme |
| IDS-STR-002_IFC2X3_Fondations_et_charpente.ids | Cas_B_Poste_Source_IFC2X3_conforme.ifc | EX-STR-010 Semelles isolées | 1 | 1 | 0 | Conforme |
| IDS-STR-002_IFC2X3_Fondations_et_charpente.ids | Cas_B_Poste_Source_IFC2X3_conforme.ifc | EX-STR-011 Charpente métallique | 2 | 2 | 0 | Conforme |
| IDS-STR-002_IFC2X3_Fondations_et_charpente.ids | Cas_B_Poste_Source_IFC2X3_fautif.ifc | EX-STR-010 Semelles isolées | 1 | 0 | 1 | Non conforme |
| IDS-STR-002_IFC2X3_Fondations_et_charpente.ids | Cas_B_Poste_Source_IFC2X3_fautif.ifc | EX-STR-011 Charpente métallique | 2 | 1 | 1 | Non conforme |
