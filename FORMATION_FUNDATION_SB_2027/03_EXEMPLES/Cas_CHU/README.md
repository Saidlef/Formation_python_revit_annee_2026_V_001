# Cas complet CHU hospitalier (exemple pédagogique)

CHU fictif et générique, sans maître d'ouvrage réel. Les dix livrables du projet final (module 15) :

| Livrable | Fichier |
| --- | --- |
| L1 à L6 : questionnaire, registre, usages, exigences, LOIN, classification, dictionnaire | `Cas_CHU_Matrices.xlsx` (avec la feuille Controles de cohérence) |
| L7 : EIR en dix-huit chapitres, avec les clauses types en annexe A (L10) | `Cas_CHU_EIR.docx` |
| L8 : IDS IFC 4.3 (référence) et IFC2X3 (variante) | `IDS/IFC4X3/`, `IDS/IFC2X3/` |
| L8 : IFC de test, conforme et fautif, par version | `IFC_Test/` |
| L9 : protocole et rapport de conformité (résultats réels) | `Cas_CHU_Rapport_Controle.docx`, `Rapports/` (HTML, JSON, BCF) |

Tout est régénéré par `python _scripts/generer_cas_chu.py`. Source de l'EIR : `_sources/cas_chu/eir_chu.md`.
