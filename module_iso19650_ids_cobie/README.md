# Module ISO 19650 : EIR, LOIN, IDS, IFC et COBie

Ce module montre comment passer d'une **exigence écrite** du maître d'ouvrage
à un **contrôle automatique** de la maquette, puis à un **livrable
d'exploitation** (COBie) pour la GMAO, avec Python, IfcOpenShell et IfcTester.

Durée indicative : une demi-journée (2 h de cours, 2 h d'exercices).

## Objectifs pédagogiques

À la fin du module, vous saurez :

1. situer l'EIR, le BEP, le LOIN, le CDE, le PIM et l'AIM dans le processus ISO 19650 ;
2. lire et écrire un fichier **IDS** (Information Delivery Specification, buildingSMART) ;
3. valider un fichier **IFC** contre un IDS en Python et produire un rapport ;
4. extraire un tableau **COBie** simplifié pour alimenter une GMAO.

## 1. Le cadre ISO 19650 en une page

L'ISO 19650 organise la **gestion de l'information** tout au long de la vie
d'un ouvrage. Elle ne dit pas quel logiciel utiliser : elle dit **qui demande
quoi, quand, sous quelle forme, et comment on vérifie**.

```
 Maître d'ouvrage (mandant)                       Équipe de conception / réalisation
 ───────────────────────────                      ───────────────────────────────────
 OIR  besoins de l'organisation
  └─ AIR  besoins pour exploiter l'actif  ──┐
  └─ PIR  besoins pour le projet           │
        │                                  │
        ▼                                  │
 EIR  exigences d'échange d'information ───┼──►  BEP  convention BIM : comment on répond
      (par jalon : APS, APD, DCE, DOE...)  │         MIDP / TIDP : qui livre quoi, quand
        │                                  │
        │  précisées par le LOIN           │
        ▼                                  ▼
 IDS  version vérifiable par machine  ──►  maquette IFC  ──►  CDE (en cours ▸ partagé ▸ publié ▸ archivé)
                                                     │
                                          PIM (projet) ──► AIM (exploitation) ──► GMAO via COBie
```

| Sigle | Nom | En clair |
|-------|-----|----------|
| **OIR / AIR / PIR** | Organizational / Asset / Project Information Requirements | Pourquoi le maître d'ouvrage a besoin d'informations. |
| **EIR** | *Exchange Information Requirements* (autrefois *Employer's IR*, PAS 1192) | Exigences d'échange d'information | Le cahier des charges BIM : quelles informations livrer à chaque jalon. |
| **LOIN** | *Level of Information Need* (EN 17412-1) | Le niveau de détail **nécessaire**, ni plus ni moins : géométrie, données alphanumériques, documentation. Remplace la logique « LOD 300 / 400 ». |
| **BEP** | BIM Execution Plan (convention BIM) | La réponse de l'équipe projet à l'EIR. |
| **CDE** | Common Data Environment | L'espace commun de données, avec ses états : *en cours*, *partagé*, *publié*, *archivé*. |
| **PIM / AIM** | Project / Asset Information Model | Modèle d'information du projet, puis de l'actif en exploitation. |
| **IFC** | Industry Foundation Classes (ISO 16739) | Format ouvert de la maquette. |
| **IDS** | Information Delivery Specification (buildingSMART, v1.0) | Fichier XML qui traduit l'EIR / le LOIN en règles vérifiables sur un IFC. |
| **COBie** | Construction Operations Building information exchange | Tableur normalisé des espaces, types et équipements, pour la GMAO. |
| **GMAO** | Gestion de maintenance assistée par ordinateur | Le logiciel de l'exploitant, qui reçoit l'AIM. |

### Du LOIN à l'IDS : un exemple

> **EIR, jalon DCE, extrait :** « Toutes les portes doivent porter leur
> classement de résistance au feu, exprimé selon l'EN 13501-2. »

Le **LOIN** précise pour l'objet *Porte* au jalon *DCE* : donnée alphanumérique
`FireRating`, valeurs admises `EI 30`, `EI 60`, `EI 120`.

L'**IDS** le traduit en règle :

```xml
<ids:specification name="EXI-04 Résistance au feu des portes" ifcVersion="IFC4">
  <ids:applicability>              <!-- À QUI : toutes les IfcDoor -->
    <ids:entity><ids:name><ids:simpleValue>IFCDOOR</ids:simpleValue></ids:name></ids:entity>
  </ids:applicability>
  <ids:requirements>               <!-- QUOI : la propriété et ses valeurs admises -->
    <ids:property dataType="IFCLABEL">
      <ids:propertySet><ids:simpleValue>Pset_DoorCommon</ids:simpleValue></ids:propertySet>
      <ids:baseName><ids:simpleValue>FireRating</ids:simpleValue></ids:baseName>
      <ids:value>
        <xs:restriction base="xs:string">
          <xs:enumeration value="EI 30"/><xs:enumeration value="EI 60"/><xs:enumeration value="EI 120"/>
        </xs:restriction>
      </ids:value>
    </ids:property>
  </ids:requirements>
</ids:specification>
```

Un IDS combine six types de **facettes** : `entity` (classe IFC),
`attribute` (Name, LongName...), `property` (Pset), `classification`,
`material` et `partOf` (appartenance à un niveau, un système...). Les valeurs
peuvent être fixes (`simpleValue`) ou contraintes (`xs:restriction` :
énumération, motif `pattern`, bornes numériques).

## 2. Contenu du module

```
module_iso19650_ids_cobie/
├── README.md                     ce cours
├── requirements.txt              dépendances Python
├── exemples/
│   ├── batiment_exemple.ifc      maquette IFC4 d'exemple (avec erreurs volontaires)
│   └── exigences_exemple.ids     6 exigences du maître d'ouvrage au format IDS 1.0
├── scripts/
│   ├── generer_ifc_exemple.py    (re)crée la maquette d'exemple avec IfcOpenShell
│   ├── valider_ids.py            valide l'IFC contre l'IDS, rapports HTML / JSON / CSV
│   └── export_cobie.py           export COBie simplifié (xlsx ou csv)
├── exercices/
│   ├── EXERCICES.md              5 exercices progressifs
│   └── CORRECTIONS.md            corrigés
├── tests/
│   └── test_module.py            vérifie que les scripts tournent sur les exemples
└── sorties/                      rapports générés (ignorés par git)
```

## 3. Installation

Python 3.10 ou plus récent.

```bash
cd module_iso19650_ids_cobie
python -m venv .venv
# Windows : .venv\Scripts\activate      Linux / macOS : source .venv/bin/activate
pip install -r requirements.txt
```

## 4. Mise en pratique

### Étape 1 : la maquette

`exemples/batiment_exemple.ifc` est un petit bâtiment de bureaux : deux
niveaux, cinq espaces, cinq murs, quatre portes, une centrale de traitement
d'air et trois bouches de soufflage. Il contient **cinq erreurs volontaires**
(listées en tête de `scripts/generer_ifc_exemple.py`). Pour le recréer :

```bash
python scripts/generer_ifc_exemple.py
```

Vous pouvez l'ouvrir dans une visionneuse IFC gratuite (BIMcollab Zoom,
Bonsai pour Blender, usBIM.viewer+...) pour explorer ses propriétés.

### Étape 2 : la validation IDS

```bash
python scripts/valider_ids.py
```

Résultat attendu (extrait) :

```
[ECHEC] EXI-01 Nommage des niveaux                    1/2 contrôles réussis
         - IfcBuildingStorey Etage 1 : The attribute value "Etage 1" does not match the requirement
...
[OK   ] EXI-06 Numéro de série des équipements        1/1 contrôles réussis
------------------------------------------------------------------------
Exigences respectées : 1/6  (16 %)
Statut global : NON CONFORME
```

Le script écrit dans `sorties/` :

- `rapport_ids.html` : à ouvrir dans un navigateur, à joindre au dépôt dans le CDE ;
- `rapport_ids.json` : le détail complet, pour un traitement automatique ;
- `rapport_ids.csv` : un échec par ligne, à ouvrir dans Excel et à transmettre au modeleur.

Le code de retour vaut `1` en cas de non-conformité : on peut s'en servir pour
**bloquer le passage à l'état « partagé » du CDE** tant que la maquette n'est
pas conforme. Options utiles :

```bash
python scripts/valider_ids.py --ifc ma_maquette.ifc --ids mes_exigences.ids --sortie rapports/
```

### Étape 3 : l'export COBie

```bash
python scripts/export_cobie.py              # sorties/cobie.xlsx
python scripts/export_cobie.py --format csv # un CSV par onglet
```

Onglets produits : **Facility** (le bâtiment), **Floor** (niveaux), **Space**
(locaux), **Type** (types d'équipements, avec fabricant et modèle) et
**Component** (chaque équipement installé, avec numéro de série). Ce sont les
onglets qu'une GMAO importe en priorité pour créer son arborescence
patrimoniale et ses fiches équipements.

> Cet export est volontairement simplifié. La spécification COBie complète
> compte 19 onglets (Contact, System, Zone, Attribute, Job, Spare...). En
> production, utilisez un outil dédié et **validez d'abord la maquette avec un
> IDS** : un COBie n'est jamais meilleur que la maquette dont il est extrait.

### Lien avec Revit

Dans Revit, les propriétés contrôlées ici viennent de l'export IFC :

| Exigence IDS | Où la renseigner dans Revit |
|--------------|-----------------------------|
| Nom du niveau (`IfcBuildingStorey.Name`) | Nom de la vue de niveau |
| `IfcSpace.LongName` | Paramètre *Nom* de la pièce (le *Numéro* devient `Name`) |
| `Pset_WallCommon.FireRating` | Paramètre de type *Résistance au feu* |
| `Pset_DoorCommon.FireRating` | Paramètre de type *Résistance au feu* |
| `Pset_ManufacturerTypeInformation.*` | Paramètres *Fabricant* et *Modèle*, ou paramètres partagés mappés dans le fichier de configuration d'export IFC |

On peut donc enchaîner : export IFC depuis Revit (ou via pyRevit / Dynamo),
puis `valider_ids.py` dans un script de contrôle qualité.

## 5. Exercices

Voir [`exercices/EXERCICES.md`](exercices/EXERCICES.md) et les corrigés dans
[`exercices/CORRECTIONS.md`](exercices/CORRECTIONS.md).

## 6. Pour aller plus loin

- buildingSMART, *Information Delivery Specification* : <https://github.com/buildingSMART/IDS>
- Documentation IfcOpenShell et IfcTester : <https://docs.ifcopenshell.org/>
- Éditeurs d'IDS en ligne : ifctester (`python -m ifctester`), IDS Editor de buildingSMART, usBIM.IDS
- ISO 19650-1 et 19650-2 (concepts et phase de réalisation), ISO 19650-3 (exploitation)
- EN 17412-1 (Level of Information Need)
- Spécification COBie (NBIMS-US, buildingSMART)
