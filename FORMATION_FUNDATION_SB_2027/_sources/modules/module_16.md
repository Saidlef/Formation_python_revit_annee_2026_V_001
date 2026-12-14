---
titre: "COBie et GMAO : livrer les données d'exploitation"
sous_titre: Des besoins du gestionnaire de patrimoine au classeur COBie contrôlé, produit depuis Revit
version: "1.0 — module ajouté le 14/12/2026"
fichier: Module_16_COBie_GMAO.docx
---

#! Fiche du module

| Rubrique | Contenu |
| --- | --- |
| Bloc | G. Exploiter les données |
| Durée | 7 heures |
| Niveau | Intermédiaire à avancé |
| Pièce du dossier de l'apprenant | Spécification COBie de l'EIR (feuilles, colonnes, phases, responsables) et classeur d'exemple contrôlé |
| Fichiers associés | 03_EXEMPLES/COBie_CHU (classeurs conforme et fautif, rapports de contrôle), générés par _scripts/generer_cobie_exemple.py ; contrôle par _scripts/controler_cobie.py ; maquette source 04_IDS/Exemple_Six_Facettes/Cas_CHU_Pompes_conforme.ifc |

# Objectifs pédagogiques

1. Situer les besoins d'information de la gestion de patrimoine (FM) et les relier aux décisions d'exploitation.
2. Expliquer l'origine, le but et le cadre de COBie : qui le maintient, quelles versions, quel lien avec l'IFC et l'ISO 19650.
3. Préciser quelles feuilles COBie sont remplies à quelle phase et par qui.
4. Lire et contrôler chaque feuille d'un classeur COBie : colonnes, clés, renvois, dates, valeurs « n/a ».
5. Produire un classeur COBie depuis Revit avec l'extension COBie des Interoperability Tools d'Autodesk.
6. Distinguer l'identifiant unique d'actif, l'étiquette d'actif et le GlobalId IFC, et dire lequel la GMAO doit utiliser comme clé.

# Prérequis

- Module 2 (AIR, AIM, PIM et passage en exploitation), module 5 (usage « exploitation, maintenance et GMAO »), module 8 (dictionnaire des propriétés).
- Module 10 (IDS et expressions régulières) : le contrôle du code d'actif s'y appuie.
- Module 11, partie A (export IFC depuis Revit) : l'export COBie part de la même maquette et des mêmes paramètres.
- Savoir ouvrir un classeur Excel, filtrer une colonne et lancer un script Python (venv du cours).

# Explication théorique approfondie

## Ce dont la gestion de patrimoine a besoin

Un gestionnaire de patrimoine ne lit pas une maquette : il pilote un **parc d'équipements** dans un **parc de locaux**, avec un budget et des obligations. Ses décisions sont répétitives et chiffrées : planifier une visite de maintenance, commander une pièce, décider de réparer ou de remplacer, prouver un contrôle réglementaire, réaffecter un local. Chaque décision a besoin de quelques informations précises, toujours les mêmes, rattachées au bon objet.

| Décision d'exploitation | Informations nécessaires | Où elles vivent dans COBie |
| --- | --- | --- |
| Planifier la maintenance préventive | Liste des équipements maintenables, type, fréquence, local | Component, Type, Space, Job |
| Commander une pièce ou un équipement de remplacement | Fabricant, modèle, référence, contact du fournisseur | Type, Contact, Spare |
| Faire jouer une garantie | Date de mise en service, durée et garant des pièces et de la main-d'œuvre | Component (WarrantyStartDate), Type (Warranty...) |
| Intervenir sur une panne | Où est l'équipement, quel réseau il alimente, quelle notice | Component (Space), System, Document |
| Gérer les surfaces et les affectations | Locaux, niveaux, surfaces, zones fonctionnelles ou de sécurité | Floor, Space, Zone |
| Suivre l'actif dans la durée | Code d'actif unique, numéro de série, étiquette | Component (AssetIdentifier, SerialNumber, TagNumber) |

> [Norme] Dans l'ISO 19650, ces besoins s'expriment dans les **exigences d'information relatives aux actifs (AIR)** et alimentent le **modèle d'information de l'actif (AIM)**. L'ISO 19650-3:2020 traite de la phase d'exploitation des actifs. L'ISO 19650 ne prescrit aucun format : COBie est **un** moyen de livrer une partie de l'AIM, pas une exigence de la norme.

Trois constats guident la suite du module :

- **La GMAO veut des listes, pas de la géométrie.** Elle importe des tables : locaux, équipements, types, contacts. Le format tableur de COBie répond à ce besoin.
- **La GMAO veut des clés stables.** Une ligne d'équipement doit être retrouvée d'une livraison à l'autre et après un remplacement : d'où la question des identifiants (objectif 6).
- **La GMAO veut des données complètes et cohérentes.** Un équipement dont le local n'existe pas dans la liste des locaux est rejeté à l'import : d'où le contrôle feuille par feuille (objectif 4).

## Ce qu'est COBie

COBie (Construction Operations Building information exchange) est une **spécification d'échange** des informations dont l'exploitant a besoin : installations, niveaux, locaux, zones, types, composants, systèmes, pièces de rechange, tâches de maintenance, documents et attributs. Elle ne décrit ni la géométrie ni le chantier ; elle décrit **l'inventaire maintenable** du bâtiment et ce qui permet de l'exploiter.

**Origine.** COBie a été lancé en 2006 au laboratoire CERL du corps des ingénieurs de l'armée américaine (US Army Corps of Engineers), sous la conduite de Bill East, avec le soutien de la NASA et de l'Office of Science and Technology Policy de la Maison-Blanche. Une première version a été publiée en 2007. Le but était simple : supprimer la ressaisie, à la réception, des informations d'équipements déjà produites pendant la conception et les travaux (fiches techniques, numéros de série, garanties), et livrer ces informations dans un format que les logiciels d'exploitation savent lire.

**Qui le maintient.** Le National Institute of Building Sciences (NIBS) maintient COBie dans le cadre de la norme nationale américaine BIM (NBIMS-US).

| Version | Publication | Ce qu'il faut savoir |
| --- | --- | --- |
| COBie 2.4 | NBIMS-US V3 (2015) | Version la plus répandue dans les outils, dont l'extension COBie de Revit. Feuilles Contact, Facility, Floor, Space, Zone, Type, Component, System, Assembly, Connection, Spare, Resource, Job, Impact, Document, Attribute, Coordinate, Issue, PickList |
| COBie V3.0 | NBIMS-US V4 (2023) | Tables renommées ou ajoutées : Company (ex-Contact), Level (ex-Floor), SpaceType, Event, Package, Risk ; statut de chaque champ « Required », « If Specified » ou « External » |
| BS 1192-4:2014 | BSI | Code de pratique britannique pour COBie, **retiré le 16/09/2022** ; à ne plus citer comme exigence |

> [Norme] NIBS présente COBie comme une **MVD de l'IFC** : un sous-ensemble du schéma IFC consacré à l'exploitation. Le tableur n'est qu'une des représentations possibles de ces données ; la même information peut être livrée en IFC (module 10, module 11). Le cours utilise COBie 2.4, parce que c'est la version que produisent aujourd'hui les outils de Revit ; il signale la version V3 pour les nouveaux contrats.

## Le cadre : COBie dans l'EIR

COBie n'est pas un livrable « par défaut ». Le maître d'ouvrage doit dire, dans l'EIR :

1. **Quelles feuilles** il exige (toutes ne servent pas : peu de GMAO importent Connection ou Impact) ;
2. **Quelles colonnes** sont obligatoires au-delà du minimum, et avec **quelles listes de valeurs** (feuille PickList du maître d'ouvrage) ;
3. **À quelles phases** et **par qui** chaque feuille est remplie ;
4. **Quel identifiant d'actif** est attendu, avec son motif (module 10) ;
5. **Comment** le classeur sera contrôlé et quel seuil vaut acceptation.

> [Pratique] Écrire la spécification COBie comme une annexe de l'EIR, au même titre que les IDS : une page par feuille exigée, avec ses colonnes, leurs règles et leur responsable. Un « livrer un COBie conforme » sans annexe ne se contrôle pas.

## Les feuilles d'un classeur COBie 2.4

Chaque feuille est une table. La première ligne porte les noms de colonnes ; chaque ligne suivante décrit un objet. Les feuilles se renvoient les unes aux autres **par le nom** : c'est ce qui fait la force du format et la cause de la plupart des rejets.

| Feuille | Une ligne décrit | Clé | Renvois vers d'autres feuilles |
| --- | --- | --- | --- |
| Contact | une personne ou un organisme | Email | — (toutes les feuilles renvoient vers Contact par CreatedBy) |
| Facility | l'installation (un seul enregistrement) | Name | Contact |
| Floor | un niveau | Name | Contact |
| Space | un local | Name | Floor (FloorName) |
| Zone | l'appartenance d'un local à une zone | Name + Category + SpaceNames | Space (SpaceNames) |
| Type | une famille d'équipements ou de produits | Name | Contact (Manufacturer, garants) |
| Component | un équipement installé | Name | Type (TypeName), Space (Space) |
| System | un réseau qui regroupe des composants | Name + Category + ComponentNames | Component (ComponentNames) |
| Spare, Resource, Job | pièces, ressources, tâches de maintenance | Name (et TypeName) | Type |
| Document | un document rattaché à une ligne | Name + SheetName + RowName | toute feuille (SheetName, RowName) |
| Attribute | une caractéristique rattachée à une ligne | Name + SheetName + RowName | toute feuille (SheetName, RowName) |
| Coordinate, Connection, Assembly, Impact, Issue | positions, liaisons, assemblages, impacts, problèmes | selon la feuille | selon la feuille |
| PickList | les listes de valeurs autorisées | — | utilisées par les colonnes Category, AssetType, unités |

**Les colonnes communes.** Presque toutes les feuilles commencent par Name, CreatedBy (l'Email d'un contact) et CreatedOn (date et heure au format AAAA-MM-JJThh:mm:ss), et portent trois colonnes « externes » remplies par le logiciel : ExtSystem (le logiciel source), ExtObject (la classe IFC de l'objet) et ExtIdentifier (l'identifiant de l'objet dans ce logiciel, c'est-à-dire le GlobalId pour un export IFC).

**La feuille Component en détail.** Elle concentre l'essentiel des contrôles. Les colonnes et leurs règles ci-dessous suivent l'annexe A de COBie 2.4.

| Colonne | Contenu | Règle |
| --- | --- | --- |
| Name | nom de l'équipement | unique dans la feuille |
| CreatedBy, CreatedOn | auteur et date de la ligne | CreatedBy = un Email de Contact ; date ISO |
| TypeName | type de l'équipement | = un Name de la feuille Type |
| Space | local où il se trouve | = un ou plusieurs Name de la feuille Space, séparés par des virgules |
| Description | description | texte, ou « n/a » |
| ExtSystem, ExtObject, ExtIdentifier | logiciel, classe IFC, GlobalId | remplis par l'export seulement |
| SerialNumber | numéro de série du fabricant | ou « n/a » |
| InstallationDate, WarrantyStartDate | date de pose, début de garantie | date ISO |
| TagNumber, BarCode, AssetIdentifier | étiquette, code-barres, identifiant d'actif | « n/a » par défaut ; le maître d'ouvrage rend obligatoire ce qu'il utilise |

> [Attention] Les noms de colonnes des autres feuilles utilisés par le script du cours reprennent le gabarit COBie 2.4 tel que l'emploient les outils du marché (dont la table des champs de l'extension COBie de Revit). Avant un usage contractuel, comparez-les au gabarit livré avec votre outil et au texte NBIMS-US : les gabarits nationaux ajoutent ou renomment parfois des colonnes.

**La règle du « n/a ».** Dans un classeur COBie, une cellule n'est jamais laissée vide : une information sans objet ou inconnue s'écrit « n/a ». Une cellule vide signale un oubli ; « n/a » signale une absence assumée. Le maître d'ouvrage interdit « n/a » dans les colonnes qu'il juge indispensables.

**La convention de couleurs.** Les gabarits COBie colorent les en-têtes : jaune pour une colonne obligatoire, saumon pour une colonne qui renvoie vers une autre feuille ou une liste, violet pour une colonne remplie par le logiciel, vert pour une colonne à remplir si le contrat le demande. Le classeur d'exemple du cours applique cette convention.

## Qui remplit quoi, à quelle phase

COBie est rempli **progressivement** : chaque acteur complète ce qu'il connaît au moment où il le connaît. Le concepteur ne connaît pas le numéro de série d'une pompe ; l'entreprise ne décide pas du nom des locaux.

NIBS publie, pour COBie V3, un tableau indicatif des tables mises à jour à chaque phase (section 3.5 du standard). Il précise lui-même qu'il s'agit d'un guide et non d'une exigence, et que les activités d'une phase peuvent déborder sur la suivante. Le tableau ci-dessous le transpose aux phases d'un marché public marocain et aux feuilles de COBie 2.4 ; c'est une **proposition du cours**, à adapter dans l'EIR.

| Feuille | Esquisse, APS | APD | PRO, DCE | EXE, VISA | Travaux | Réception, DOE | Responsable principal |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Contact | ● | ● | ● | ● | ● | ● | chaque acteur pour ses propres lignes |
| Facility | ● | ● | ● |  |  | ● (vérifié) | concepteur (maîtrise d'œuvre) |
| Floor | ● | ● | ● |  |  | ● (vérifié) | architecte |
| Space |  | ● | ● |  |  | ● (surfaces réelles) | architecte |
| Zone |  | ● | ● |  |  | ● (vérifié) | architecte, avec le MOA |
| Type |  | ● | ● | ● (produits retenus) | ● | ● | concepteur, puis entreprise |
| Component |  |  | ● | ● | ● (n° de série, dates) | ● | concepteur, puis entreprise |
| System |  |  | ● | ● |  | ● (vérifié) | concepteur des lots techniques |
| Spare, Resource, Job |  |  |  |  | ● | ● | entreprise (d'après les notices) |
| Document | ● | ● | ● | ● | ● | ● | chaque acteur |
| Attribute |  |  | ● | ● | ● | ● | concepteur, puis entreprise |

> [Pratique] Les rôles décrits par NIBS pour les phases sont les suivants : en conception, le concepteur structure l'information (noms, locaux, types attendus) ; en coordination, le concepteur ou le maître d'ouvrage évalue et approuve les soumissions ; en réalisation, l'entreprise fournit les détails de terrain, comme les numéros de série, les dates d'installation et les emplacements ; à la remise, les données passent au maître d'ouvrage ou à l'équipe d'exploitation. Le tableau ci-dessus en est une lecture, pas une citation.

**Trois livraisons à prévoir dans l'EIR.** Une livraison de conception (fin PRO ou DCE : locaux, types attendus, composants prévus), une livraison d'exécution (produits retenus après visa) et une livraison de réception (DOE : numéros de série, dates, garanties, documents). Chacune est contrôlée avec le même script ; seules les colonnes exigées changent.

## Lire et contrôler un classeur, feuille par feuille

Un contrôle COBie se fait dans un ordre précis, parce que les feuilles dépendent les unes des autres : Contact d'abord (tout le monde y renvoie), Component en dernier (il renvoie à tout le reste).

| Ordre | Feuille | Ce qu'on vérifie |
| --- | --- | --- |
| 1 | Toutes | Présence des feuilles exigées ; présence des colonnes ; aucune cellule vide |
| 2 | Contact | Email unique et bien formé ; catégories de la PickList ; tous les CreatedBy du classeur sont ici |
| 3 | Facility | Une seule ligne ; unités renseignées (longueur, surface, volume, monnaie) |
| 4 | Floor | Noms uniques ; correspondance avec les niveaux de la maquette |
| 5 | Space | Noms uniques ; FloorName existe dans Floor ; surfaces renseignées si exigées |
| 6 | Zone | Chaque nom de SpaceNames existe dans Space ; catégories de la PickList |
| 7 | Type | Noms uniques ; AssetType renseigné ; fabricant = un contact ; type utilisé par au moins un composant |
| 8 | Component | Noms uniques ; TypeName et Space existent ; dates ISO ; GlobalId unique ; identifiant d'actif unique, conforme au motif, différent du GlobalId |
| 9 | System | Chaque nom de ComponentNames existe dans Component |
| 10 | Document, Attribute | SheetName est une feuille connue ; RowName existe dans cette feuille |

Le script _scripts/controler_cobie.py applique ces règles et classe chaque anomalie en **bloquante** (le classeur ne peut pas être importé tel quel) ou **avertissement** (à corriger, sans bloquer l'import). Il écrit un rapport CSV lisible dans Excel.

```
python _scripts/controler_cobie.py classeur.xlsx --motif-actif "CHU-B[0-9]{2}-N[0-9]{2}-[A-Z]{3}-[0-9]{4}" --rapport rapport.csv
```

> [Pratique] Le motif du code d'actif est une expression régulière appliquée à toute la valeur, comme dans un IDS (module 10). Le même motif doit figurer dans l'IDS et dans la spécification COBie : une seule règle, deux contrôles.

## Produire un classeur COBie depuis Revit

**L'outil.** Autodesk propose gratuitement aux utilisateurs de Revit sous licence les **Interoperability Tools** : Equipment Data Tool, Room & Area Sync, Standardized Data Tool (anciennement Classification Manager), **COBie Extension** et Model Checker. Ils se téléchargent depuis le compte Autodesk (manage.autodesk.com) ou Autodesk Access. L'extension COBie ajoute à Revit un gestionnaire de zones, une correspondance personnalisable entre paramètres Revit et colonnes COBie, une ressource « COBie Fields and Default Parameters », un modèle d'exemple et l'export vers Excel.

> [Attention] **Version et compatibilité au 14/12/2026 : à vérifier avant l'atelier.** Un site de veille (cadpilot) annonce la version 10.5.1.19442, publiée le 01/10/2026, pour Revit 2027 à 2024. Un article d'assistance d'Autodesk (copie du 16/10/2026) indique au contraire que l'extension n'est « pas encore disponible pour Revit 2027 » et qu'elle est en cours d'examen. Les deux sources se contredisent ; consultez la page de téléchargement de votre compte Autodesk. **La procédure ci-dessous n'a pas été rejouée dans Revit** : elle suit un guide d'utilisation publié par un maître d'ouvrage public (EMSD, Hong Kong, annexe C « COBie Extension for Revit ») ; les libellés peuvent différer selon la version.

**Le principe.** L'extension ne devine rien : elle lit des **paramètres Revit** (standards ou partagés « COBie.* », par exemple COBie.Space.Name, COBie.Type.Manufacturer) et des **nomenclatures** qu'elle crée, puis écrit une ligne par objet dans la feuille correspondante. La qualité du classeur dépend donc de la qualité des paramètres, exactement comme pour l'export IFC (module 11, partie A).

**La procédure en quatre temps.**

1. **Paramétrer (Setup).**
- Contacts : saisir les contacts du projet, enregistrer (« Save Current »), puis terminer (« Finish »).
- Réglages généraux : choisir l'identifiant (« Global Unique Identifier (GUID) »), les unités (millimètres, mètres carrés, mètres cubes) et la règle de mesure des surfaces.
- Locaux : choisir entre les pièces (architecture) et les espaces (MEP) ; les deux peuvent définir des locaux COBie et doivent rester uniques.
- Types : construire le nom à partir de la famille et du type ; choisir la source de la catégorie (classification du maître d'ouvrage d'abord).
- Composants : construire le nom (par exemple famille, type et identifiant d'élément) ; préférer le paramètre qui porte le repère d'exploitation s'il existe.
- Systèmes et attributs : cocher les paramètres de type et d'occurrence à exporter comme attributs.
- Nomenclatures : créer les nomenclatures COBie ; enregistrer.
2. **Marquer les éléments (Modify).** Choisir les catégories à exporter, appliquer les paramètres COBie aux éléments, et restreindre l'export aux éléments marqués pour COBie. Les familles de présentation (cache, annotation, modèle générique) ne doivent pas être marquées.
3. **Renseigner les paramètres.** Le concepteur remplit ce qu'il connaît (noms, locaux, types attendus) ; l'entreprise complète au fil des travaux (fabricant, modèle, numéro de série, dates, identifiant d'actif fourni par le maître d'ouvrage). La table de correspondance du module 11 sert de référence commune.
4. **Exporter (Export).** Sélectionner les feuilles exigées par l'EIR, choisir de créer un nouveau classeur, indiquer le chemin et le nom, lancer l'export. Puis **contrôler** le classeur avec le script du cours avant de le déposer dans le CDE.

> [Pratique] Ne corrigez jamais le classeur exporté à la main pour le rendre conforme : la correction serait perdue au prochain export. Corrigez le paramètre dans Revit, réexportez, recontrôlez. Les seules saisies directes acceptables sont celles des feuilles que Revit ne produit pas (Job, Spare, par exemple), et elles doivent être tracées.

**Autre voie : depuis l'IFC.** Le classeur peut aussi être produit à partir de l'IFC livré, par un script ou par un logiciel tiers. C'est ce que fait l'exemple du cours (_scripts/generer_cobie_exemple.py) : il lit l'installation, les niveaux, les locaux, les pompes, leur système, leur GlobalId, leur identifiant d'actif et leur numéro de série dans la maquette, puis complète les feuilles que la maquette ne porte pas. L'avantage : le COBie et l'IFC disent forcément la même chose.

## Trois identifiants à ne pas confondre

Un même équipement porte plusieurs identifiants. La confusion entre eux est la première cause de doublons dans une GMAO.

| Identifiant | Colonne COBie / emplacement IFC | Qui le crée | Quand il change | Usage |
| --- | --- | --- | --- | --- |
| GlobalId IFC | ExtIdentifier / attribut GlobalId de l'objet | le logiciel, automatiquement | quand l'objet est supprimé et recréé, copié, ou exporté par un autre logiciel | relier une ligne au bon objet de la maquette |
| Étiquette d'actif | TagNumber / attribut Tag de l'occurrence ou Pset_ConstructionOccurence.TagNumber | le concepteur (repère sur les plans et schémas) | quand le repérage change | retrouver l'équipement sur place : plaque, schéma, synoptique |
| Identifiant unique d'actif | AssetIdentifier / Pset_ConstructionOccurence.AssetIdentifier | le maître d'ouvrage (registre des actifs, GMAO) | jamais pour un même actif ; un actif remplacé reçoit un nouveau code selon la règle du MOA | clé de la GMAO, du suivi des coûts et de l'historique |

> [Norme] La définition de la propriété AssetIdentifier dans IFC 4.3 (Pset_ConstructionOccurence) le dit explicitement : l'identifiant d'actif est unique dans le registre des actifs et il diffère de l'identifiant globalement unique attribué à l'instance d'une entité dans une base de données. Le bSDD définit AssetIdentifier comme « une identification unique attribuée à un actif qui permet de le distinguer des autres actifs ».

**Deux autres numéros à ne pas mélanger :** le **numéro de série** (SerialNumber, Pset_ManufacturerOccurrence) identifie le produit chez le fabricant ; le **code-barres** (BarCode) est un support de lecture, qui peut encoder l'identifiant d'actif ou l'étiquette.

> [Pratique] La GMAO prend l'**identifiant d'actif** comme clé ; elle conserve le **GlobalId** comme lien vers la maquette, sans jamais en faire une clé. Si l'identifiant d'actif n'est pas encore attribué à la livraison de conception, la règle de l'EIR dit qui l'attribue et quand (par exemple : le maître d'ouvrage fournit une plage de codes à l'entreprise au visa EXE).

## Variante IFC2x3

En IFC2x3, Pset_ConstructionOccurence n'existe pas. L'identifiant d'actif est porté par un jeu propre au maître d'ouvrage (MOA_Exploitation.IdentifiantActif dans le cours, voir les modules 10 et 11), et la table de correspondance Revit vers IFC le précise. Le classeur COBie, lui, ne change pas : la colonne AssetIdentifier reste la même quel que soit le schéma IFC de la maquette.

# Schémas explicatifs

![De la décision d'exploitation au classeur COBie contrôlé](schema:m16_chaine_fm)

![Les feuilles d'un classeur COBie 2.4 et leurs renvois](schema:m16_feuilles)

![Trois identifiants pour un même équipement](schema:m16_identifiants)

# Exemple simple

> [Exemple pédagogique] La pompe P-01-A de la chaufferie du CHU fictif, telle qu'elle apparaît dans la feuille Component du classeur Cas_CHU_COBie_conforme.xlsx.

| Colonne | Valeur | D'où vient la valeur |
| --- | --- | --- |
| Name | P-01-A | attribut Name de l'IfcPump |
| CreatedBy | cvc.entreprise@example.org | Email d'une ligne de Contact |
| CreatedOn | 2026-12-14T10:00:00 | date de la ligne |
| TypeName | Circulateur chauffage DN40 | Name d'une ligne de Type |
| Space | N00-012 | Name du local (IfcSpace) qui contient la pompe |
| ExtObject | IfcPump | classe IFC |
| ExtIdentifier | GlobalId de l'IfcPump (22 caractères) | produit par le logiciel |
| SerialNumber | SN-48213 | Pset_ManufacturerOccurrence.SerialNumber |
| TagNumber | P-01-A | repère de la plaque |
| AssetIdentifier | CHU-B01-N00-PMP-0001 | Pset_ConstructionOccurence.AssetIdentifier |
| BarCode | n/a | non utilisé par ce maître d'ouvrage |

Lecture : la GMAO crée l'actif CHU-B01-N00-PMP-0001, le place dans le local N00-012, le rattache au type « Circulateur chauffage DN40 » (fabricant, garanties, notice) et garde le GlobalId pour pouvoir rouvrir la maquette sur cet objet.

# Exemple professionnel

> [Exemple pédagogique] Livraison DOE de la chaufferie du CHU fictif : un classeur conforme et un classeur fautif, contrôlés par le script du cours. Fichiers dans 03_EXEMPLES/COBie_CHU.

**Le classeur conforme** contient 12 feuilles : Instruction, Contact (4 lignes : maître d'ouvrage, BET fluides, entreprise CVC, fabricant), Facility, Floor, Space, Zone, Type, Component (3 pompes), System (CHA-01 Chauffage), Document (la notice du type), Attribute (débit nominal, périodicité de visite) et PickList (listes de catégories du maître d'ouvrage). Le contrôle donne **0 anomalie bloquante et 0 avertissement**.

**Le classeur fautif** reprend les mêmes données avec dix erreurs fréquentes. Le contrôle donne **12 anomalies bloquantes et 1 avertissement** (une erreur peut produire plusieurs anomalies) :

| N° | Erreur introduite | Feuille, colonne | Ce que le script signale |
| --- | --- | --- | --- |
| 1 | Deux composants portent le même nom | Component, Name | clé P-01-A présente 2 fois (deux lignes) ; le système CHA-01 cite P-01-B, qui n'existe plus |
| 2 | Type mal recopié | Component, TypeName | type « Circulateur DN40 » absent de Type |
| 3 | Local désigné par son nom long | Component, Space | local « N00-012 Chaufferie » inconnu |
| 4 | Auteur absent des contacts | Component, CreatedBy | « j.dupont@example.org » n'est pas un Email de Contact |
| 5 | Date au format local | Component, InstallationDate | « 05/10/2026 » n'est pas au format AAAA-MM-JJThh:mm:ss |
| 6 | Cellule vide | Component, SerialNumber | avertissement : écrire la valeur ou « n/a » |
| 7 | GlobalId recopié comme code d'actif | Component, AssetIdentifier | l'identifiant d'actif recopie le GlobalId ; et il ne suit pas le motif |
| 8 | Code d'actif hors motif | Component, AssetIdentifier | « PMP-3 » ne suit pas le motif |
| 9 | Niveau inconnu | Space, FloorName | niveau « Rez-de-chaussée » absent de Floor |
| 10 | Colonne obligatoire supprimée | Type, AssetType | colonne absente |

**Ce que montre l'exemple.** Aucune de ces erreurs n'est visible dans la maquette 3D ; toutes bloquent l'import dans une GMAO. Les erreurs 1, 2, 3 et 9 sont des erreurs de **renvoi** : chaque feuille est correcte prise seule, mais les feuilles ne se correspondent plus. L'erreur 7 est l'erreur d'**identifiant** de l'objectif 6 : elle passe inaperçue tant que la maquette ne change pas, puis crée des doublons dès la livraison suivante.

**Reproduire l'exemple.**

```
cd FORMATION_FUNDATION_SB_2027/_scripts
python generer_cobie_exemple.py
python controler_cobie.py ../03_EXEMPLES/COBie_CHU/Cas_CHU_COBie_fautif.xlsx --motif-actif "CHU-B[0-9]{2}-N[0-9]{2}-[A-Z]{3}-[0-9]{4}"
```

# Application sur un projet marocain

> [Exemple pédagogique]

Les maîtres d'ouvrage publics marocains reçoivent encore le plus souvent un **DOE papier ou PDF** : notices, plans de récolement, procès-verbaux d'essais. La saisie dans la GMAO est faite ensuite, à la main, par l'exploitant ou un prestataire, avec des erreurs et plusieurs mois de retard. COBie permet de demander ces informations **en cours de marché**, sous une forme directement importable.

**Quatre décisions à prendre avant la consultation :**

1. **Le périmètre.** Commencer par les équipements qui coûtent en maintenance (CVC, production d'énergie, ascenseurs, sécurité incendie, équipements médicaux techniques pour un hôpital) plutôt que par tout le bâtiment. Le cas B du cours (poste source HT/MT) suit la même logique : transformateurs, cellules, protections.
2. **La GMAO cible.** Vérifier ce que la GMAO du maître d'ouvrage sait importer (format Excel, colonnes, listes de valeurs). Si elle n'importe pas COBie tel quel, prévoir la table de transformation dès l'EIR.
3. **La langue.** Les noms de feuilles et de colonnes restent en anglais (ce sont les clés du format) ; les valeurs (catégories, descriptions) peuvent être en français, à condition d'être fixées par la PickList du maître d'ouvrage.
4. **Le code d'actif.** Reprendre la règle de codification de la GMAO existante (bâtiment, niveau, famille, numéro), l'écrire en expression régulière, et dire qui attribue les codes et quand.

**Insertion dans le marché.** La spécification COBie est annexée à l'EIR ; le CPS (module 13) prévoit que la réception des équipements concernés est subordonnée à un classeur sans anomalie bloquante, et le BPU peut porter une ligne dédiée « à renseigner depuis le BPU du marché ». Le contrôle se fait avec le script du cours ou l'outil du maître d'ouvrage, et le rapport est joint au PV de réception.

# Procédure étape par étape

1. **Partir des décisions d'exploitation.** Lister avec l'exploitant les décisions (maintenance, garanties, surfaces) et les informations qu'elles demandent (module 3).
2. **Choisir les feuilles et les colonnes.** Pour chaque information, désigner la feuille et la colonne COBie ; supprimer les feuilles qui ne servent aucune décision.
3. **Écrire la PickList du maître d'ouvrage.** Catégories de locaux, de types, de systèmes, de documents, unités.
4. **Fixer la règle des identifiants.** Motif du code d'actif, qui l'attribue, quand ; rôle du TagNumber ; GlobalId en ExtIdentifier.
5. **Affecter les phases et les responsables.** Remplir le tableau « qui remplit quoi, à quelle phase » et le reporter dans l'EIR et le BEP.
6. **Annexer la spécification à l'EIR.** Avec le motif, la PickList, l'outil de contrôle et le seuil d'acceptation.
7. **En conception, produire un premier classeur.** Avec l'extension COBie de Revit (paramétrer, marquer, renseigner, exporter) ou à partir de l'IFC.
8. **Contrôler feuille par feuille.** Script du cours ; rapport CSV ; renvoi des anomalies au producteur.
9. **En travaux, compléter.** Fabricants, modèles, numéros de série, dates, documents ; nouvel export, nouveau contrôle.
10. **À la réception, contrôler et importer.** Zéro anomalie bloquante ; import d'essai dans la GMAO ; vérification par sondage sur site (plaques, étiquettes).

# Tableau récapitulatif

| Objectif | À retenir | Outil ou fichier du cours |
| --- | --- | --- |
| Besoins FM | Décisions répétitives et chiffrées ; listes, clés stables, données cohérentes | Tableau des décisions d'exploitation |
| Origine et cadre | CERL 2006, NIBS, COBie 2.4 (2015) et V3 (2023) ; MVD de l'IFC ; BS 1192-4 retirée en 2022 | Références du module |
| Phases et responsables | Remplissage progressif ; concepteur puis entreprise ; trois livraisons | Tableau des phases |
| Contrôle | Ordre Contact → Component ; clés, renvois, dates ISO, « n/a », identifiants | _scripts/controler_cobie.py |
| Revit | Paramétrer, marquer, renseigner, exporter ; corriger dans Revit, jamais dans Excel | Extension COBie (non testée) |
| Identifiants | GlobalId = lien maquette ; TagNumber = plaque ; AssetIdentifier = clé GMAO | Pset_ConstructionOccurence, motif du MOA |

# Erreurs fréquentes

| Erreur | Conséquence | Correction |
| --- | --- | --- |
| Demander « un COBie » sans spécification | Classeur complet mais inutilisable par la GMAO | Annexer feuilles, colonnes, PickList et motif à l'EIR |
| Utiliser le GlobalId comme code d'actif | Doublons dans la GMAO dès qu'un objet est recréé ou réexporté | AssetIdentifier issu du registre du MOA |
| Laisser des cellules vides | Impossible de distinguer oubli et absence | « n/a » partout où l'information est sans objet |
| Corriger le classeur à la main | Corrections perdues au prochain export | Corriger les paramètres Revit et réexporter |
| Nommer un local par son nom long dans Component | Renvoi rompu vers Space | Utiliser exactement le Name de Space |
| Exporter les familles de présentation | Lignes parasites dans Component | Ne marquer que les catégories maintenables |
| Dates au format local (05/10/2026) | Import refusé ou dates inversées | Format AAAA-MM-JJThh:mm:ss |
| Exiger toutes les feuilles | Coût élevé, données jamais utilisées | N'exiger que les feuilles qui servent une décision |
| Citer BS 1192-4 comme exigence | Référence retirée en 2022 | Citer COBie (NIBS) et la spécification du MOA |

# Bonnes pratiques

- Écrire la spécification COBie **avec l'exploitant**, pas seulement avec le BIM manager.
- Faire un **import d'essai** dans la GMAO dès la livraison de conception, sur quelques locaux et équipements.
- Utiliser **le même motif** de code d'actif dans l'IDS et dans le contrôle COBie.
- Garder le **GlobalId** dans ExtIdentifier pour revenir à la maquette, sans en faire une clé.
- Préférer un classeur **produit depuis la maquette** (Revit ou IFC) à un classeur saisi : l'IFC et le COBie restent cohérents.
- Joindre le **rapport de contrôle** à chaque livraison, et le PV de réception à la dernière.
- Vérifier sur site, par sondage, que l'étiquette posée (TagNumber) correspond au classeur.

# Exercice d'application

**Exercice 1 — Besoins FM (objectif 1).** Pour le service technique d'un CHU, listez cinq décisions d'exploitation et, pour chacune, les informations nécessaires et la feuille COBie qui les porte.

**Exercice 2 — Phases et responsables (objectif 3).** Pour une centrale de traitement d'air, dites qui renseigne et à quelle phase : Name, TypeName, Space, Manufacturer, ModelNumber, SerialNumber, InstallationDate, WarrantyStartDate, AssetIdentifier.

**Exercice 3 — Contrôle (objectif 4).** Lancez le script sur Cas_CHU_COBie_fautif.xlsx avec le motif du CHU. Pour chacune des anomalies, indiquez qui doit corriger et où (Revit, registre du MOA, contacts).

**Exercice 4 — Identifiants (objectif 6).** Une pompe est remplacée à l'identique en 2030. Le nouveau modèle Revit recrée l'objet. Que deviennent le GlobalId, le TagNumber, le SerialNumber et l'AssetIdentifier ? Que doit faire la GMAO ?

**Exercice 5 — Revit (objectif 5).** Rédigez la fiche de paramétrage de l'extension COBie pour le projet CHU : contacts, identifiant, unités, source des locaux, règle de nom des types et des composants, catégories marquées.

# Corrigé détaillé

**Exercice 1.** Exemples : planifier la maintenance préventive des CTA (Component, Type, Space, Job) ; commander une pièce de pompe (Type : Manufacturer, ModelNumber ; Contact du fabricant ; Spare) ; faire jouer la garantie d'un groupe froid (Component.WarrantyStartDate ; Type.WarrantyDurationParts et WarrantyGuarantorParts) ; intervenir sur une alarme de ventilation d'un bloc opératoire (Component.Space ; System ; Document : notice) ; réaffecter les locaux d'un service (Space, Zone, surfaces). Toute réponse qui relie une décision, une information et une feuille est acceptable.

**Exercice 2.** Name, TypeName et Space : concepteur, en PRO ou DCE (vérifiés à la réception). Manufacturer et ModelNumber : entreprise, après le visa EXE du produit. SerialNumber et InstallationDate : entreprise, pendant les travaux. WarrantyStartDate : entreprise, à la réception (date du PV ou de mise en service selon le contrat). AssetIdentifier : attribué par le maître d'ouvrage (plage de codes), saisi par l'entreprise ou le concepteur selon la règle de l'EIR.

**Exercice 3.** Doublon P-01-A, type mal recopié, local en nom long, date au format local, cellule vide : l'entreprise corrige les paramètres dans Revit puis réexporte. Auteur absent des contacts : l'entreprise ajoute le contact (ou corrige l'adresse). Niveau « Rez-de-chaussée » : l'architecte aligne le nom du niveau sur la feuille Floor (dans Revit). Code d'actif égal au GlobalId et code « PMP-3 » : l'entreprise saisit le code fourni par le registre du maître d'ouvrage. Colonne AssetType absente : l'entreprise réexporte avec le gabarit complet (ne jamais supprimer de colonne).

**Exercice 4.** Le GlobalId change (nouvel objet). Le TagNumber reste P-01-A (même repère, même plaque). Le SerialNumber change (nouveau produit). L'AssetIdentifier suit la règle du maître d'ouvrage : soit l'actif conserve son code (logique de « fonction »), soit il reçoit un nouveau code et l'ancien est clôturé (logique d'« équipement »). Dans les deux cas, la GMAO met à jour le lien ExtIdentifier vers le nouveau GlobalId ; elle ne crée jamais un actif à partir d'un GlobalId nouveau.

**Exercice 5.** Contacts : maître d'ouvrage, maîtrise d'œuvre, entreprises, fabricants principaux. Identifiant : GUID. Unités : millimètres, mètres carrés, mètres cubes, MAD. Locaux : pièces (architecture), sauf locaux techniques modélisés en espaces MEP, sans doublon. Types : nom « famille : type » ; catégorie depuis la classification du maître d'ouvrage. Composants : nom = repère d'exploitation (paramètre TagNumber) plutôt que l'identifiant d'élément. Catégories marquées : équipements mécaniques, électriques, de plomberie, de sécurité incendie, ascenseurs ; jamais les modèles génériques de présentation.

# Questions d'auto-évaluation

1. Citez trois décisions d'exploitation et l'information COBie dont chacune a besoin.
2. Qui a créé COBie, qui le maintient aujourd'hui, et quelles sont les deux versions à connaître ?
3. BS 1192-4 peut-elle encore être citée comme exigence ? Pourquoi ?
4. Quelle feuille doit être contrôlée en premier, et pourquoi ?
5. Que signifie « n/a » dans une cellule, et pourquoi une cellule vide est-elle un défaut ?
6. Qui renseigne le numéro de série d'un équipement, et à quelle phase ?
7. Pourquoi le GlobalId ne doit-il pas servir de clé dans une GMAO ?
8. Quelle est la différence entre TagNumber et AssetIdentifier ?
9. Après un export COBie depuis Revit, un TypeName est faux. Où le corrige-t-on ?
10. Quelle propriété IFC 4.3 porte l'identifiant d'actif, et dans quel jeu ?

**Réponses.** 1 voir le tableau des besoins FM ; 2 le CERL de l'US Army Corps of Engineers (2006, Bill East) ; NIBS ; COBie 2.4 et COBie V3 ; 3 non, elle est retirée depuis le 16/09/2022 ; 4 Contact, car toutes les feuilles y renvoient par CreatedBy ; 5 une absence assumée, alors qu'une cellule vide ne distingue pas l'oubli ; 6 l'entreprise, pendant les travaux ; 7 il change quand l'objet est recréé ou réexporté par un autre logiciel ; 8 l'étiquette repère l'équipement sur place, l'identifiant d'actif est la clé du registre du maître d'ouvrage ; 9 dans Revit (paramètre du type), puis on réexporte ; 10 AssetIdentifier, dans Pset_ConstructionOccurence.

# Résumé du module

- La gestion de patrimoine a besoin de **listes cohérentes** (locaux, équipements, types, contacts) avec des **clés stables** : c'est ce que COBie transporte.
- COBie est né au **CERL de l'US Army Corps of Engineers** (2006) ; il est maintenu par **NIBS** (NBIMS-US) ; **COBie 2.4** reste la version des outils, **COBie V3** (2023) est à suivre ; NIBS le présente comme une **MVD de l'IFC** ; BS 1192-4 est retirée.
- Les feuilles sont remplies **progressivement** : le concepteur structure, l'entreprise complète, le maître d'ouvrage contrôle et importe.
- Un classeur se contrôle **dans l'ordre des renvois** : Contact, Facility, Floor, Space, Zone, Type, Component, System, Document, Attribute.
- Depuis Revit, l'extension COBie suit quatre temps : **paramétrer, marquer, renseigner, exporter** ; on corrige dans Revit, jamais dans Excel.
- **GlobalId** = lien vers la maquette ; **TagNumber** = étiquette sur place ; **AssetIdentifier** = clé de la GMAO.

**Pièce à produire :** la spécification COBie annexée à l'EIR de l'apprenant (feuilles, colonnes, PickList, motif du code d'actif, phases et responsables) et un classeur d'exemple contrôlé sans anomalie bloquante.

#! Points vérifiés et points non vérifiés

| Point | État au 14/12/2026 |
| --- | --- |
| Origine de COBie (CERL, 2006, Bill East ; NASA et OSTP ; V1.0 en 2007), maintenance par NIBS | Vérifié sur les pages COBie de NIBS |
| COBie 2.4 dans NBIMS-US V3 (2015), COBie V3 dans NBIMS-US V4 (2023), « COBie est considéré comme une MVD de l'IFC » | Vérifié sur les pages NIBS |
| Tables et champs de COBie V3 (section 4.2) ; tableau indicatif des phases (section 3.5) | Vérifié ; le tableau du module est une transposition du cours, pas une citation |
| Colonnes et règles de la feuille Component (annexe A de COBie 2.4) | Vérifié |
| Colonnes des autres feuilles COBie 2.4 utilisées par le script | Reprises du gabarit usuel et de la table des champs de l'extension Autodesk (Facility, Floor, Space, Zone, Type vérifiés sur cette table) ; à comparer au gabarit de votre outil |
| Pset_ConstructionOccurence.AssetIdentifier et TagNumber, Pset_ManufacturerOccurrence.SerialNumber et BarCode (IFC 4.3) | Vérifié dans les gabarits de propriétés d'IfcOpenShell 0.9.0 |
| Extension COBie de Revit : contenu des Interoperability Tools, procédure | Documentation et guide EMSD lus ; **non testé dans Revit** |
| Disponibilité de l'extension pour Revit 2027 | **Sources contradictoires** (cadpilot : v10.5.1 pour 2024 à 2027 ; Autodesk, 16/10/2026 : pas encore disponible) |
| Script de contrôle et classeurs d'exemple | Testés (pytest) : conforme sans anomalie, fautif avec 12 anomalies bloquantes et 1 avertissement |
| Import dans une GMAO réelle | Non testé |

#! Références citées dans ce module

| Référence | Usage | Statut au 14/12/2026 |
| --- | --- | --- |
| NIBS, COBie (nibs.org/cobie) et NBIMS-US V3, chapitre COBie 2.4 | Origine, versions, feuilles, colonnes de Component | Consultés le 14/12/2026 |
| NIBS, COBie V3 (NBIMS-US V4), sections 3.5 et 4.2 | Phases, tables et statuts des champs | Consultés le 14/12/2026 |
| BS 1192-4:2014 | Mention historique | Retirée le 16/09/2022 |
| ISO 19650-3:2020 | Phase d'exploitation, AIR et AIM | En vigueur ; aucune clause citée |
| ISO 16739-1:2024 (IFC 4.3) | Pset_ConstructionOccurence, Pset_ManufacturerOccurrence | En vigueur |
| bSDD, propriété AssetIdentifier (IFC 4.3) | Définition de l'identifiant d'actif | Consulté le 14/12/2026 |
| Autodesk Interoperability Tools, extension COBie (aide en ligne, table des champs) | Production depuis Revit | Consultés le 14/12/2026 ; non testé |
| EMSD (Hong Kong), annexe C « COBie Extension for Revit » | Procédure de paramétrage et d'export | Consulté le 14/12/2026 |
