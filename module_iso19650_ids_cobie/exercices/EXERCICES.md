# Exercices : ISO 19650, IDS et COBie

Travaillez dans le dossier `module_iso19650_ids_cobie`. Avant de commencer,
lancez une fois `python scripts/valider_ids.py` et ouvrez
`sorties/rapport_ids.html`. Les corrigés sont dans `CORRECTIONS.md` :
essayez d'abord sans !

---

## Exercice 1 : du texte à l'IDS (papier, 20 min)

Voici un extrait d'EIR pour le jalon DOE :

> « Chaque fenêtre doit indiquer son coefficient de transmission thermique Uw.
> Chaque espace doit être rattaché à un niveau. Les équipements de
> plomberie doivent porter le nom de leur fabricant. »

1. Pour chaque phrase, identifiez l'**applicabilité** (à quels objets IFC elle
   s'applique) et l'**exigence** (attribut, propriété, valeur attendue).
2. Quelle facette IDS utiliseriez-vous pour « rattaché à un niveau » ?
3. Pourquoi l'EIR seul ne suffit-il pas, et qu'apporte le LOIN ?

---

## Exercice 2 : lire un rapport (15 min)

À partir de `sorties/rapport_ids.csv` :

1. Combien d'éléments sont en échec, et pour quelles exigences ?
2. Pour chaque échec, dites **qui** doit corriger (architecte, BET fluides...)
   et **où** dans Revit (voir le tableau du README).
3. La maquette peut-elle passer à l'état « partagé » du CDE ? Justifiez avec
   la notion de *contrôle avant partage* de l'ISO 19650-2.

---

## Exercice 3 : corriger la maquette (30 min)

Modifiez `scripts/generer_ifc_exemple.py` pour supprimer les cinq erreurs
volontaires, regénérez la maquette, puis relancez la validation :

```bash
python scripts/generer_ifc_exemple.py --sortie sorties/batiment_corrige.ifc
python scripts/valider_ids.py --ifc sorties/batiment_corrige.ifc
```

Objectif : `Exigences respectées : 6/6 (100 %)` et un code de retour `0`.

*Indice : les erreurs sont repérées par le commentaire `erreur volontaire`.*

---

## Exercice 4 : écrire votre propre exigence IDS (30 min)

Ajoutez à une copie de `exemples/exigences_exemple.ids` une spécification
**EXI-07** :

> « Chaque espace doit avoir une surface nette prévue (`Pset_SpaceCommon.NetPlannedArea`)
> strictement supérieure à 5 m². »

1. Utilisez une restriction `xs:minExclusive` sur une propriété de type
   `IFCAREAMEASURE`.
2. Validez la maquette d'exemple avec votre IDS : tous les espaces passent-ils ?
3. Changez le seuil à 10 m² : quel espace échoue ? Est-ce une erreur de la
   maquette ou une exigence mal calibrée ? (C'est tout l'enjeu du LOIN.)

---

## Exercice 5 : enrichir l'export COBie (45 min)

Dans `scripts/export_cobie.py` :

1. Ajoutez la colonne `ModelLabel` à l'onglet **Component** (propriété
   `Pset_ManufacturerTypeInformation.ModelLabel`).
2. Ajoutez un onglet **Attribute** simplifié : une ligne par propriété de
   chaque composant, avec les colonnes `Name`, `SheetName`, `RowName`,
   `Value`.
3. Bonus : n'exportez en COBie que si la validation IDS est conforme
   (importez la fonction `valider` de `valider_ids.py`).

Question de synthèse : pourquoi, dans un processus ISO 19650, vaut-il mieux
valider la maquette avec un IDS **avant** de produire le COBie, plutôt que de
contrôler le tableur COBie après coup ?
