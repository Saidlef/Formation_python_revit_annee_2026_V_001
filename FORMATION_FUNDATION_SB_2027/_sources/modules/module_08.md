---
titre: Dictionnaire des propriétés
sous_titre: Nommer, typer et documenter chaque propriété exigée, du paramètre Revit à la propriété IFC contrôlée
version: "1.1 — propriété d'objet et métadonnée de conteneur"
fichier: Module_08_Dictionnaire_Proprietes.docx
---

#! Fiche du module

| Rubrique | Contenu |
| --- | --- |
| Bloc | C. Structurer l'information |
| Durée | 5 heures |
| Niveau | Intermédiaire à avancé |
| Pièce du dossier de l'apprenant | Dictionnaire des propriétés du projet |
| Modèle associé | 02_TEMPLATES/Dictionnaire_Proprietes.xlsx (étape 7) |

# Objectifs pédagogiques

1. Expliquer ce qu'est un dictionnaire de propriétés et pourquoi l'EIR en a besoin.
2. Situer l'ISO 23386:2020 et l'ISO 23387:2025 et ce qu'elles apportent.
3. Décrire une propriété par ses champs : nom, jeu de propriétés, type de données, unité, valeurs admises, objets, jalon, exigence.
4. Choisir entre une propriété standard IFC et une propriété propre au maître d'ouvrage.
5. Préparer la correspondance entre paramètres Revit et propriétés IFC.

# Prérequis

Modules 6 et 7 : matrice LOIN et table de classification.

# Explication théorique approfondie

## Pourquoi un dictionnaire

La matrice LOIN dit « le transformateur doit porter sa tension primaire ». Il reste à dire **comment** : sous quel nom, dans quel jeu de propriétés, avec quel type de valeur et quelle unité. Sans cette précision, trois entreprises livreront « Tension HT », « U1 » et « Primary_Voltage », et aucun contrôle automatique ne fonctionnera. Le dictionnaire des propriétés est la pièce qui fixe ces choix une fois pour toutes.

> [Exemple pédagogique] **Trois entreprises, une seule tension (cas B).** Sans dictionnaire, la première livre « Tension HT = 60 kV », la deuxième « U1 = 60 », la troisième « Primary_Voltage = 60000 ». Un humain comprend, un programme non. Avec la ligne PR-ELE-001-01 (Pset_TransformerTypeCommon.PrimaryVoltage, type tension électrique), les trois livrent la même propriété, avec la même unité, et l'import se fait sans traduction.

## Les normes de référence

- **ISO 23386:2020** (confirmée en 2025) : méthodologie pour décrire, créer et maintenir des propriétés dans des dictionnaires de données interconnectés. Elle fixe les attributs qui décrivent une propriété et sa gouvernance.
- **ISO 23387:2025** (remplace l'édition 2020) : modèles de données (data templates) pour décrire des objets de construction à partir de propriétés.

> [Norme] Ces deux normes donnent une méthode, pas un contenu. Elles ne disent pas quelles propriétés exiger. Le cours en reprend l'esprit (une propriété = une définition unique, gouvernée) sans citer leurs articles.

> [Pratique] buildingSMART publie aussi un service de dictionnaires en ligne (bSDD) qui héberge des dictionnaires de propriétés et de classifications. Le cours ne l'utilise pas dans ses exemples ; son contenu n'a pas été vérifié pour cette formation.

> [Exemple pédagogique] **Ce que « gouverner une propriété » veut dire au quotidien.** En 2027, le maître d'ouvrage du CHU accepte quatre degrés coupe-feu. En 2029, il ajoute EI 90. Il ne modifie pas la liste en silence : il crée une nouvelle version de PR-ARC-102-01, note la date, l'auteur et la raison, puis met à jour l'IDS. Les marchés signés avant gardent l'ancienne version. Sans cette trace, une porte conforme en 2028 paraîtrait fautive, ou l'inverse.

## Propriétés standard IFC

Le schéma IFC 4.3 fournit des **jeux de propriétés standard**, dont le nom commence par **Pset_** : Pset_DoorCommon, Pset_TransformerTypeCommon, Pset_ConstructionOccurence... Chaque propriété a un nom, un type de mesure (IfcLabel, IfcBoolean, IfcElectricVoltageMeasure...) et des classes d'application.

> [Norme] Le préfixe Pset_ est réservé aux jeux de propriétés définis par buildingSMART. Une propriété propre au maître d'ouvrage doit être placée dans un jeu nommé autrement (par exemple MOA_Exploitation).

Règle du cours : **utiliser d'abord une propriété standard** quand elle existe. Elle est reconnue par tous les logiciels, documentée et contrôlable sans explication.

Les propriétés suivantes ont été vérifiées dans les gabarits IFC 4.3 fournis avec IfcOpenShell 0.9.0 (13/12/2026) :

| Jeu de propriétés | Propriété | Type de mesure | S'applique à |
| --- | --- | --- | --- |
| Pset_DoorCommon | FireRating | IfcLabel | IfcDoor |
| Pset_DoorCommon | FireExit | IfcBoolean | IfcDoor |
| Pset_BeamCommon | LoadBearing | IfcBoolean | IfcBeam |
| Pset_ConcreteElementGeneral | StrengthClass | IfcLabel | IfcBeam, IfcColumn, IfcWall, IfcFooting, IfcSlab... |
| Pset_ConcreteElementGeneral | ExposureClass | IfcLabel | idem |
| Pset_SpaceCommon | NetPlannedArea | IfcAreaMeasure | éléments spatiaux |
| Pset_MemberCommon | Span | IfcPositiveLengthMeasure | IfcMember |
| Pset_TransformerTypeCommon | PrimaryVoltage | IfcElectricVoltageMeasure | IfcTransformer |
| Pset_TransformerTypeCommon | SecondaryVoltage | IfcElectricVoltageMeasure | IfcTransformer |
| Pset_TransformerTypeCommon | MaximumApparentPower | IfcPowerMeasure | IfcTransformer |
| Pset_TransformerTypeCommon | TransformerVectorGroup | IfcLabel, liste fermée | IfcTransformer |
| Pset_ElectricalDeviceCommon | RatedCurrent | IfcElectricCurrentMeasure (valeur bornée) | éléments de distribution |
| Pset_ElectricalDeviceCommon | IP_Code | IfcLabel | éléments de distribution |
| Pset_ManufacturerTypeInformation | Manufacturer, ModelReference | IfcLabel | tout élément |
| Pset_ManufacturerOccurrence | SerialNumber | IfcIdentifier | tout élément |
| Pset_ConstructionOccurence | InstallationDate | IfcDate | tout élément |
| Pset_ConstructionOccurence | AssetIdentifier | IfcLabel | tout élément |

## Les listes fermées : un piège instructif

Certaines propriétés standard n'acceptent qu'une liste de valeurs. TransformerVectorGroup en est un exemple : la liste IFC 4.3 contient notamment DY11, YD11, YY0, DD0, plus OTHER et NOTKNOWN. La notation courante des plaques signalétiques, « YNd11 », **n'y figure pas** : la liste ne distingue pas le neutre sorti. L'EIR doit donc dire comment renseigner ce cas (valeur de la liste la plus proche et précision dans une propriété du maître d'ouvrage, ou OTHER).

> [Exemple pédagogique] Le fichier de test Cas_B_Poste_Source_fautif.ifc porte volontairement « YNd11 » sur un transformateur : l'IDS-ELE-001 le signale comme non conforme.

## Propriétés propres au maître d'ouvrage

Quand aucune propriété standard ne convient (code article BPU, criticité d'exploitation, numéro de lot de marché), le maître d'ouvrage crée sa propre propriété, dans un jeu qui lui est propre. Il doit alors la documenter complètement dans le dictionnaire, car aucun logiciel ne la connaît à l'avance.

> [Exemple pédagogique] **Une propriété du CHU, documentée jusqu'au bout.**

| Champ | Valeur |
| --- | --- |
| Besoin | Savoir à quelle unité fonctionnelle appartient chaque local |
| Recherche dans le standard | Aucune propriété standard retenue pour ce code interne |
| Jeu et nom | MOA_Hopital.CodeUF (jeu fictif du maître d'ouvrage) |
| Type | IfcLabel |
| Valeurs admises | Motif UF-NNNN, par exemple UF-0412 |
| Objets | IfcSpace |
| Exigence | EX-ARC-101, à l'APD |

Sans la ligne « valeurs admises », on recevrait « 412 », « UF412 » et « Réanimation » pour le même service.

## Les champs d'une ligne du dictionnaire

| Champ | Contenu | Exemple |
| --- | --- | --- |
| Identifiant | PR-DOM-NNN-NN | PR-ELE-001-01 |
| Nom métier (français) | Nom lisible | Tension primaire assignée |
| Jeu de propriétés | Pset standard ou jeu du MOA | Pset_TransformerTypeCommon |
| Nom IFC | Nom exact, sensible à la casse | PrimaryVoltage |
| Origine | Standard IFC ou propre au MOA | Standard IFC 4.3 |
| Type de données | Type de mesure IFC | IfcElectricVoltageMeasure |
| Unité | Unité du fichier | V (unité SI du projet) |
| Valeurs admises | Liste, motif, plage | > 0 |
| Objets | Classe IFC et type | IfcTransformer, VOLTAGE |
| Jalon | Première livraison exigée | Réception |
| Responsable | Qui renseigne | Entreprise du lot électricité |
| Exigence | Rattachement | EX-ELE-001 |
| Paramètre Revit | Nom du paramètre dans le gabarit | à définir par le titulaire, déclaré dans le BEP |

## Propriété d'un objet ou métadonnée d'un fichier

Le dictionnaire décrit des **propriétés d'objets** : elles voyagent dans l'IFC et se contrôlent par IDS. Les **métadonnées** décrivent le fichier lui-même : auteur, révision, état, classification. Elles vivent dans le CDE et se contrôlent au dépôt.

| Information | Propriété d'objet | Métadonnée de conteneur |
| --- | --- | --- |
| Numéro de série d'une pompe | Oui | Non |
| Révision de la maquette CVC | Non | Oui |
| Date de mise en service d'une CTA | Oui | Non |
| Date d'acceptation de la livraison | Non | Oui |
| État « partagé pour examen » | Non | Oui |

La confusion coûte cher : si l'état de validation est écrit sur chaque objet, il devient faux dès la révision suivante. Le dictionnaire peut contenir une courte annexe qui liste les métadonnées obligatoires du CDE, mais dans un tableau séparé et sans identifiant PR-xxx.

> [Exemple pédagogique] **La livraison de la maquette CVC du cas A.** Le fichier est déposé avec sa révision, son état « partagé » et son auteur : ce sont des métadonnées, visibles sans ouvrir le fichier. Dans le fichier, la CTA-03 porte son numéro de série : c'est une propriété. Si l'entreprise écrit « révision 2 » sur chaque CTA, il faudra modifier toutes les CTA à la révision 3, alors qu'aucune n'a changé.

## De Revit à l'IFC

Dans Revit, l'information est portée par des **paramètres** (partagés ou de famille). À l'export IFC, l'exportateur fait correspondre les paramètres aux propriétés IFC, soit automatiquement pour certaines propriétés standard, soit par un fichier de jeux de propriétés définis par l'utilisateur. Le maître d'ouvrage n'impose pas l'outil : il impose le **résultat dans l'IFC**, et peut fournir un fichier de correspondance comme aide.

> [Pratique] Le contrôle porte toujours sur le fichier IFC livré, jamais sur la maquette native. C'est ce qui rend l'EIR indépendant des logiciels des titulaires.

> [Exemple pédagogique] **Le trajet d'un numéro de série.** Dans la maquette Revit du lot CVC, le technicien saisit le numéro dans un paramètre d'occurrence. Le fichier de correspondance remis avec l'EIR indique la propriété visée : Pset_ManufacturerOccurrence.SerialNumber. Après l'export, on ouvre l'IFC et l'on vérifie que le numéro est là, au bon endroit. S'il manque, la cause est dans la maquette, dans le fichier de correspondance ou dans la configuration d'export (module 11), mais le verdict reste le même : la livraison n'est pas conforme.

# Schémas explicatifs

![D'un paramètre Revit à une propriété IFC contrôlée](schema:m08_revit_ifc)

# Exemple simple

> [Exemple pédagogique]

Une seule propriété, le degré coupe-feu des portes :

| Champ | Valeur |
| --- | --- |
| Identifiant | PR-ARC-001-01 |
| Nom métier | Degré coupe-feu |
| Jeu et nom IFC | Pset_DoorCommon.FireRating |
| Type | IfcLabel |
| Valeurs admises | SANS, EI 30, EI 60, EI 120 (liste fixée par le MOA pour le projet) |
| Objets | IfcDoor, DOOR |
| Jalon | APD (valeur prévue), DOE (valeur réelle) |
| Exigence | EX-ARC-001, contrôlée par IDS-ARC-001 |

La liste des valeurs est un choix du maître d'ouvrage : l'IFC n'en impose aucune pour FireRating. Fixer la liste évite « 1 h », « 60 min » et « EI60 » dans la même livraison.

# Exemple professionnel

> [Exemple pédagogique] Extrait du dictionnaire du cas B. Les propriétés standard sont vérifiées ; le jeu MOA_Exploitation et ses propriétés sont inventés pour l'exercice.

| ID | Nom métier | Jeu | Nom IFC | Origine | Type | Valeurs admises | Objets | Exigence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PR-ELE-001-01 | Tension primaire | Pset_TransformerTypeCommon | PrimaryVoltage | IFC 4.3 | IfcElectricVoltageMeasure | > 0 | IfcTransformer | EX-ELE-001 |
| PR-ELE-001-02 | Tension secondaire | Pset_TransformerTypeCommon | SecondaryVoltage | IFC 4.3 | IfcElectricVoltageMeasure | > 0 | IfcTransformer | EX-ELE-001 |
| PR-ELE-001-03 | Puissance apparente max. | Pset_TransformerTypeCommon | MaximumApparentPower | IFC 4.3 | IfcPowerMeasure | > 0 | IfcTransformer | EX-ELE-001 |
| PR-ELE-001-04 | Couplage | Pset_TransformerTypeCommon | TransformerVectorGroup | IFC 4.3 | IfcLabel | liste IFC 4.3 | IfcTransformer | EX-ELE-001 |
| PR-ELE-001-05 | Fabricant | Pset_ManufacturerTypeInformation | Manufacturer | IFC 4.3 | IfcLabel | non vide | IfcTransformer | EX-ELE-001 |
| PR-ELE-001-06 | Numéro de série | Pset_ManufacturerOccurrence | SerialNumber | IFC 4.3 | IfcIdentifier | non vide | IfcTransformer | EX-ELE-001 |
| PR-ELE-001-07 | Identifiant d'actif | Pset_ConstructionOccurence | AssetIdentifier | IFC 4.3 | IfcLabel | motif PS-XXX-TR-NNN | IfcTransformer | EX-ELE-001 |
| PR-ELE-001-08 | Criticité d'exploitation | MOA_Exploitation | Criticite | Propre au MOA | IfcLabel | A, B, C | IfcTransformer | EX-ELE-002 |
| PR-GEN-001-01 | Code article BPU | MOA_Marche | CodeArticleBPU | Propre au MOA | IfcLabel | à renseigner depuis le BPU du marché | tous objets métrés | EX-GEN-003 |

# Application sur un projet marocain

> [Exemple pédagogique]

Au Maroc, les entreprises travaillent souvent avec des gabarits Revit d'origines variées. Le maître d'ouvrage gagne à publier, avec l'EIR :

1. le dictionnaire (tableur) en français, avec les noms IFC exacts ;
2. un fichier de paramètres partagés Revit d'exemple, présenté comme aide et non comme obligation ;
3. les fichiers IDS qui contrôlent le dictionnaire (module 10).

Pour le cas B, l'exploitant dispose souvent de fiches d'équipements dans sa GMAO. Le dictionnaire doit partir de ces fiches : chaque champ de la fiche GMAO devient une propriété (standard si possible, propre sinon), et le nom du champ GMAO est noté dans une colonne dédiée pour l'import.

# Procédure étape par étape

1. Partir des propriétés listées dans la matrice LOIN.
2. Pour chacune, chercher une propriété standard IFC 4.3 (gabarits officiels ou documentation IFC 4.3).
3. Vérifier le type de mesure et les classes d'application.
4. À défaut, créer une propriété dans un jeu propre au maître d'ouvrage (jamais préfixé Pset_).
5. Fixer valeurs admises, unité et jalon.
6. Attribuer l'identifiant PR-DOM-NNN-NN et le rattachement à l'exigence.
7. Prévoir la colonne de correspondance Revit (renseignée par le titulaire dans son BEP).
8. Traduire chaque ligne en facette « property » d'un IDS (module 10).

# Tableau récapitulatif

| Question | Réponse attendue |
| --- | --- |
| La propriété existe-t-elle en standard ? | Vérifier dans IFC 4.3 avant de créer |
| Où la ranger ? | Pset_ standard ou jeu propre au MOA |
| Quel type ? | Type de mesure IFC exact |
| Quelles valeurs ? | Liste, motif ou plage |
| Qui la renseigne, quand ? | Responsable et jalon |
| Comment la contrôler ? | Facette property d'un IDS |

# Erreurs fréquentes

1. Inventer une propriété qui existe déjà en standard.
2. Créer un jeu de propriétés propre préfixé Pset_.
3. Oublier le type de données : un IDS strict refuse une valeur mal typée.
4. Laisser des valeurs libres quand une liste est nécessaire.
5. Imposer un logiciel ou un gabarit au lieu du résultat IFC.
6. Recopier une notation de plaque signalétique sans vérifier la liste fermée IFC.
7. Créer une propriété d'objet pour la révision ou l'état de validation du fichier.

# Bonnes pratiques

1. Standard d'abord, propre ensuite.
2. Noms IFC exacts, sensibles à la casse.
3. Type, unité et valeurs admises pour chaque propriété.
4. Un identifiant et une exigence par ligne.
5. Publier le dictionnaire avec l'EIR, en tableur.
6. Contrôler le dictionnaire par IDS.
7. Tenir les métadonnées du CDE dans un tableau séparé du dictionnaire.

# Exercice d'application

Pour une CTA (IfcUnitaryEquipment, AIRHANDLER) du cas A, rédigez quatre lignes de dictionnaire couvrant : fabricant, référence du modèle, numéro de série, date de mise en service. Indiquez pour chacune le jeu, le nom IFC, le type et les valeurs admises.

# Corrigé détaillé

| ID | Nom métier | Jeu | Nom IFC | Type | Valeurs admises |
| --- | --- | --- | --- | --- | --- |
| PR-CVC-001-01 | Fabricant | Pset_ManufacturerTypeInformation | Manufacturer | IfcLabel | non vide |
| PR-CVC-001-02 | Référence du modèle | Pset_ManufacturerTypeInformation | ModelReference | IfcLabel | non vide |
| PR-CVC-001-03 | Numéro de série | Pset_ManufacturerOccurrence | SerialNumber | IfcIdentifier | non vide |
| PR-CVC-001-04 | Date de mise en service | Pset_ConstructionOccurence | InstallationDate | IfcDate | date au format AAAA-MM-JJ |

Commentaires : les quatre propriétés sont standard, aucune création n'est nécessaire. La date d'installation est utilisée ici comme date de mise en service ; si le maître d'ouvrage distingue les deux, il doit le dire dans l'EIR et créer une propriété propre. Ces quatre lignes sont contrôlées par le fichier IDS-CVC-001.

Barème : propriétés standard (8), types exacts (6), valeurs admises (4), remarque sur la date (2).

# Questions d'auto-évaluation

1. Un jeu de propriétés propre au MOA peut-il s'appeler Pset_MOA ? a) Oui ; b) Non.
2. Quel est le type de mesure de PrimaryVoltage ?
3. « YNd11 » fait-il partie de la liste IFC 4.3 de TransformerVectorGroup ?
4. Le contrôle porte-t-il sur la maquette Revit ou sur l'IFC livré ?
5. Quelle norme décrit la méthodologie des dictionnaires de données ?
6. La révision d'une maquette se range-t-elle dans le dictionnaire des propriétés d'objets ?

**Réponses.** 1 b ; 2 IfcElectricVoltageMeasure ; 3 non ; 4 sur l'IFC livré ; 5 ISO 23386 ; 6 non, c'est une métadonnée du fichier dans le CDE.

# Résumé du module

- Le dictionnaire fixe **nom, jeu, type, unité et valeurs** de chaque propriété exigée.
- **Standard IFC d'abord** ; sinon jeu propre au maître d'ouvrage, jamais préfixé Pset_.
- Les listes fermées IFC doivent être connues : la notation métier n'y figure pas toujours.
- Le maître d'ouvrage impose le **résultat IFC**, pas l'outil.
- Chaque ligne se traduit en règle IDS.
- Révision, état et auteur sont des **métadonnées du fichier**, pas des propriétés d'objets.

**Pièce à produire :** le dictionnaire des propriétés du projet de l'apprenant.

#! Références citées dans ce module

| Référence | Usage | Statut au 13/12/2026 |
| --- | --- | --- |
| ISO 23386:2020 | Méthodologie des dictionnaires | Confirmée en 2025 |
| ISO 23387:2025 | Modèles de données | Remplace l'édition 2020 |
| ISO 16739-1:2024 (IFC 4.3) | Jeux de propriétés et types cités | En vigueur ; vérifiés via IfcOpenShell 0.9.0 |
| bSDD (buildingSMART) | Cité pour information | Non vérifié pour ce cours |
