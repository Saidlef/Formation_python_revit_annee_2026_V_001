# Chaine_Donnees_CHU : chaîne de données BIM (module 17)

Exemple pédagogique : maquette fautive du CHU fictif (`03_EXEMPLES/Cas_CHU/IFC_Test/Cas_CHU_IFC4X3_fautif.ifc`).

| Fichier | Contenu |
| --- | --- |
| Chaine_donnees_IFC_Colab.ipynb | Carnet Google Colab : installer, déposer, extraire, contrôler, enrichir, charger |
| Elements.csv, Locaux.csv, Controles.csv | Tables de l'inventaire et des contrôles (4 écarts sur 15 contrôles) |
| Tableau_de_bord.xlsx | Les mêmes tables, une feuille chacune, plus la feuille Info (source, version, règles) : à charger dans Power BI |
| Registre_actifs_exemple.csv | Extrait fictif du registre des actifs (GlobalId ; AssetIdentifier ; Criticite) |
| Cas_CHU_IFC4X3_enrichi.ifc | Maquette complétée depuis le registre (nouvelle révision ; la source n'est pas modifiée) |
| Journal_enrichissement.csv | Les 7 modifications : champ, avant, après, script, horodatage |
| Controles_apres_enrichissement.csv | Contrôles rejoués : 3 écarts restent, à renvoyer au titulaire |

Régénérer : `cd _scripts && python generer_chaine_exemple.py`. Bibliothèque : `_scripts/chaine_donnees_bim.py`.

Non testé : exécution du carnet dans Colab (il est exécuté hors Colab par les tests), construction du rapport
Power BI, outil IfcFlow.
