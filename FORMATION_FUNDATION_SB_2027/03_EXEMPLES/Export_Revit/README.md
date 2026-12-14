# Export IFC depuis Revit (module 11, partie A)

Fichiers d'exemple pour obtenir un IFC propre, destiné à l'exploitation, depuis Revit. Exemple pédagogique fondé sur le cas CHU fictif.

| Fichier | Rôle |
| --- | --- |
| `Correspondance_Classes_IFC.csv` | Tableau catégorie / famille vers classe IFC 4.3 et IFC2x3, pour réduire les IfcBuildingElementProxy |
| `Dynamo_Affecter_Classes_IFC.py` | Code d'un nœud Python Dynamo qui applique ce tableau aux types Revit (simulation d'abord). **Non testé dans Revit** |
| `Correspondance_Psets_Revit_IFC.csv` | Table de correspondance exigence / propriété IFC / paramètre Revit / mécanisme d'export |
| `MOA_Psets_IFC4X3.txt`, `MOA_Psets_IFC2X3.txt` | Fichiers de jeux de propriétés utilisateur de l'exportateur, générés depuis la table par `_scripts/generer_psets_revit.py` (ne pas modifier à la main) |

Avant de livrer, diagnostiquer l'IFC exporté :

```
python _scripts/diagnostic_export_ifc.py maquette.ifc --json diagnostic.json
```

Le diagnostic donne le schéma, l'exportateur, l'arbre spatial, les zones, les jeux de propriétés standard et de l'organisation, et bloque sur les GlobalId en double, les proxys (plus de 5 %), les éléments hors étage et les jeux exportés deux fois.
