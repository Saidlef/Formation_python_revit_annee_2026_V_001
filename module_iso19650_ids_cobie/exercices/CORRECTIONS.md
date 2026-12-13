# Corrigés des exercices

## Exercice 1 : du texte à l'IDS

| Phrase de l'EIR | Applicabilité | Exigence |
|-----------------|---------------|----------|
| Uw des fenêtres | facette `entity` : `IFCWINDOW` | facette `property` : `Pset_WindowCommon.ThermalTransmittance`, type `IFCTHERMALTRANSMITTANCEMEASURE` |
| Espace rattaché à un niveau | facette `entity` : `IFCSPACE` | facette `partOf` avec `relation="IFCRELAGGREGATES"` et entité `IFCBUILDINGSTOREY` |
| Fabricant des équipements de plomberie | facette `entity` : `IFCSANITARYTERMINAL` (et/ou `IFCVALVE`, `IFCPUMP`...) | facette `property` : `Pset_ManufacturerTypeInformation.Manufacturer` |

3. L'EIR dit **quoi** livrer en langage naturel ; il est ambigu (« coefficient
   thermique » : quelle propriété ? quelle unité ? à quel jalon ?). Le **LOIN**
   (EN 17412-1) fixe pour chaque objet et chaque jalon le besoin précis en
   géométrie, données et documentation. L'IDS en est la traduction vérifiable.

## Exercice 2 : lire un rapport

1. Cinq éléments en échec, un par exigence EXI-01 à EXI-05 ; EXI-06 est respectée.
2. | Élément | Qui corrige | Où dans Revit |
   |---------|-------------|---------------|
   | Niveau `Etage 1` | Architecte (gabarit) | Renommer le niveau en `N01` |
   | Espace `R+1-03` | Architecte | Paramètre *Nom* de la pièce |
   | Mur `MUR-EXT-04` | Architecte | Paramètre de type *Résistance au feu* |
   | Porte `P-R+1-02` | Architecte | Paramètre de type *Résistance au feu* (mappé sur `Pset_DoorCommon`) |
   | Bouche `CTA-BS-03` | BET fluides | Paramètre *Modèle* / paramètre partagé `ModelLabel` |
3. Non. L'ISO 19650-2 (§ 5.6.3, revue et contrôle de l'information) demande
   de contrôler l'information **avant** de la passer de l'état « en cours » à
   l'état « partagé » du CDE. Une maquette non conforme à l'IDS reste « en
   cours » et retourne au modeleur avec le rapport CSV.

## Exercice 3 : corriger la maquette

Dans `scripts/generer_ifc_exemple.py` :

```python
# Niveaux : "Etage 1" devient "N01" (et toutes les références à "Etage 1")
for nom, altitude in (("N00", 0.0), ("N01", 3.20)):
# Espace sans nom long
("N01", "R+1-03", "Sanitaires", 6.5),
# Mur sans résistance au feu
("N01", "MUR-EXT-04", True, "REI 60"),
# Porte sans Pset_DoorCommon
("N01", "P-R+1-02", "EI 30"),
# Bouche sans référence de modèle
("N01", "IfcAirTerminal", type_bouche, "CTA-BS-03", "AD-0003", "AD-600-B"),
```

Résultat : `Exigences respectées : 6/6 (100 %)`, `Statut global : CONFORME`,
code de retour `0`.

## Exercice 4 : écrire votre propre exigence IDS

```xml
<ids:specification name="EXI-07 Surface des espaces" ifcVersion="IFC4" identifier="EXI-07">
  <ids:applicability minOccurs="1" maxOccurs="unbounded">
    <ids:entity><ids:name><ids:simpleValue>IFCSPACE</ids:simpleValue></ids:name></ids:entity>
  </ids:applicability>
  <ids:requirements>
    <ids:property dataType="IFCAREAMEASURE">
      <ids:propertySet><ids:simpleValue>Pset_SpaceCommon</ids:simpleValue></ids:propertySet>
      <ids:baseName><ids:simpleValue>NetPlannedArea</ids:simpleValue></ids:baseName>
      <ids:value>
        <xs:restriction base="xs:double"><xs:minExclusive value="5"/></xs:restriction>
      </ids:value>
    </ids:property>
  </ids:requirements>
</ids:specification>
```

2. Avec 5 m² : les cinq espaces passent (le plus petit, `R+1-03`, fait 6,5 m²).
3. Avec 10 m² : `R+1-03` échoue. Ce n'est pas une erreur de modélisation : un
   local sanitaire de 6,5 m² est normal. C'est l'**exigence** qui est mal
   calibrée. Une exigence d'information doit répondre à un besoin réel
   (principe du LOIN : ni plus, ni moins que nécessaire), sinon elle génère
   de faux échecs et décrédibilise le contrôle.

## Exercice 5 : enrichir l'export COBie

```python
# 1. Dans onglet_component(), ajouter au dictionnaire :
"ModelLabel": propriete(element, "Pset_ManufacturerTypeInformation", "ModelLabel"),

# 2. Nouvel onglet Attribute
def onglet_attribute(modele) -> list[dict]:
    lignes = []
    for element in composants(modele):
        for nom_pset, proprietes in util_element.get_psets(element).items():
            for nom_prop, valeur in proprietes.items():
                if nom_prop == "id":  # identifiant interne ajouté par get_psets
                    continue
                lignes.append({
                    "Name": nom_prop,
                    "CreatedBy": AUTEUR,
                    "CreatedOn": maintenant(),
                    "Category": nom_pset,
                    "SheetName": "Component",
                    "RowName": element.Name,
                    "Value": valeur,
                })
    return lignes

# ... puis dans exporter() :  "Attribute": onglet_attribute(modele),

# 3. Bonus : dans main() d'export_cobie.py
from valider_ids import valider, IDS_PAR_DEFAUT
if not valider(args.ifc, IDS_PAR_DEFAUT, args.sortie):
    raise SystemExit("Maquette non conforme à l'IDS : export COBie annulé.")
```

**Synthèse :** le COBie est *extrait* de la maquette. Corriger le tableur
après coup crée deux vérités (maquette et COBie) qui divergent à la première
mise à jour. Valider la maquette avec l'IDS, à la source et à chaque dépôt
dans le CDE, garantit un PIM cohérent, donc un AIM et une GMAO fiables.
