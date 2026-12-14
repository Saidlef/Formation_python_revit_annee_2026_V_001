# COBie_CHU : classeurs COBie d'exemple (module 16)

Exemple pédagogique : CHU fictif, chaufferie du bâtiment B01, trois pompes de chauffage.
Toutes les valeurs sont fictives ; les adresses utilisent le domaine réservé example.org.

| Fichier | Contenu |
| --- | --- |
| Cas_CHU_COBie_conforme.xlsx | Classeur COBie 2.4 (12 feuilles) tiré de `04_IDS/Exemple_Six_Facettes/Cas_CHU_Pompes_conforme.ifc` |
| Cas_CHU_COBie_fautif.xlsx | Le même classeur avec dix erreurs typiques de livraison |
| Rapport_COBie_conforme.csv | Rapport du contrôle : aucune anomalie |
| Rapport_COBie_fautif.csv | Rapport du contrôle : 12 anomalies bloquantes, 1 avertissement |

Régénérer et contrôler :

```
cd _scripts
python generer_cobie_exemple.py
python controler_cobie.py ../03_EXEMPLES/COBie_CHU/Cas_CHU_COBie_fautif.xlsx --motif-actif "CHU-B[0-9]{2}-N[0-9]{2}-[A-Z]{3}-[0-9]{4}" --rapport rapport.csv
```

Ce qui vient de la maquette IFC : installation, niveau, local, composants, système, GlobalId (ExtIdentifier),
identifiant d'actif (Pset_ConstructionOccurence.AssetIdentifier), numéro de série
(Pset_ManufacturerOccurrence.SerialNumber). Le reste (contacts, type, zone, documents, attributs, PickList)
est saisi dans le script.

Limites : les colonnes de Component suivent l'annexe A de COBie 2.4 ; celles des autres feuilles reprennent
le gabarit COBie 2.4 usuel, à comparer au gabarit de votre outil. La feuille PickList est une liste de
valeurs propre au maître d'ouvrage du cours (une colonne « Feuille.Category » par liste). Aucun import dans
une GMAO réelle n'a été testé.
