---
titre: "IDS : rendre l'EIR vérifiable"
sous_titre: Traduire une exigence d'information en spécification IDS 1.0 valide et testée
version: "1.2 — contrôle IDS à chaque passage d'état, limites de l'IDS dans le CDE"
fichier: Module_10_IDS.docx
---

#! Fiche du module

| Rubrique | Contenu |
| --- | --- |
| Bloc | E. Contrôler |
| Durée | 8 heures |
| Niveau | Avancé |
| Pièce du dossier de l'apprenant | Fichiers IDS du projet, validés et testés |
| Fichiers associés | 04_IDS/Exemple_Six_Facettes (IDS-GMAO-001, IFC conforme et fautif, rapports et BCF, générés par _scripts/generer_exemple_six_facettes.py) ; 04_IDS/IDS_Exemples (6 IDS IFC 4.3), 04_IDS/IDS_Exemples_IFC2X3 (6 IDS IFC2X3) et 04_IDS/Fichiers_IFC_Test (8 IFC) |

# Objectifs pédagogiques

1. Expliquer le rôle de l'IDS dans la chaîne ISO 19650 et le distinguer d'une MVD.
2. Préparer les termes dans un dictionnaire bSDD avant d'écrire l'IDS.
3. Lire et écrire un fichier IDS 1.0 : applicabilité, exigences, cardinalités, restrictions.
4. Utiliser les six facettes (entity, attribute, property, classification, material, partOf).
5. Écrire une expression régulière pour contrôler un code d'actif.
6. Exécuter un contrôle dans Bonsai, lire le rapport et renvoyer les écarts en BCF.
7. Valider un IDS contre le schéma XSD officiel puis le tester sur un IFC conforme et un IFC fautif.

# Prérequis

Modules 2, 4, 6, 7 et 8 : chaîne des exigences ISO 19650, exigences, LOIN, classification, dictionnaire des propriétés. Notions de XML (balises, attributs). Pour l'atelier Bonsai : Blender avec l'extension Bonsai installée (gratuits).

# Explication théorique approfondie

## Ce qu'est l'IDS

L'IDS est un standard de buildingSMART, publié en version finale **1.0** en juin 2024. C'est un fichier XML qui décrit, de façon lisible par une machine, **quelles informations des objets IFC doivent porter**. Un logiciel de contrôle lit l'IDS et l'IFC, et dit pour chaque objet s'il est conforme.

> [Norme] IDS 1.0 (buildingSMART, juin 2024). Le schéma XSD officiel est publié dans le dépôt GitHub buildingSMART/IDS. Les fichiers de ce cours ont été validés contre ce schéma (version="1.0.0").

> [Exemple pédagogique] **De la phrase à la règle.** L'EIR du cas A dit : « chaque porte porte un degré coupe-feu pris dans la liste ». Dans l'IDS, la phrase devient deux parties. À quels objets ? IfcDoor de type DOOR. Que doivent-ils porter ? Pset_DoorCommon.FireRating, avec une valeur parmi SANS, EI 30, EI 60, EI 120. Le logiciel lit ensuite le fichier fautif et répond : porte P02, « 60 minutes », refusée.

## Ce que l'IDS ne fait pas

- Il ne contrôle **pas la géométrie** : collisions, dimensions réelles, cohérence d'un plan.
- Il ne contrôle **pas les documents** liés (PV, notices) au-delà de leur référencement éventuel.
- Il ne remplace **pas l'EIR** : il en traduit la partie alphanumérique.
- Il ne corrige rien : il signale.

Une exigence non traduisible en IDS se contrôle par revue (module 11).

> [Exemple pédagogique] **Un fichier « tout vert » et pourtant refusé (cas A).** Le rapport IDS est conforme à 100 %. La revue trouve pourtant trois écarts : une porte EI 60 placée dans un mur qui n'existe plus, un procès-verbal qui concerne un autre modèle de porte, et une gaine dans une poutre. Aucun n'est un défaut de l'IDS : il a répondu à la seule question qu'on lui posait, la présence et la forme des données.

## L'IDS dans la chaîne de l'ISO 19650

L'IDS n'est pas un document de plus : c'est la **forme lisible par une machine** d'une partie de l'EIR. Il se place ainsi dans la chaîne des exigences vue au module 2 :

1. **OIR, AIR, PIR** : ce dont l'organisation, l'exploitation et le projet ont besoin.
2. **EIR** : ce que chaque partie désignée doit livrer, à quel jalon, avec quels critères d'acceptation.
3. **LOIN** (module 6) : pour chaque objet, usage et jalon, la géométrie, les informations alphanumériques et la documentation attendues.
4. **Dictionnaire des propriétés** (module 8), publié si possible dans un **dictionnaire bSDD** : les termes, leurs définitions et leurs types.
5. **IDS** : la partie alphanumérique du LOIN, traduite en règles contrôlables, annexée à l'EIR.
6. **Contrôle** (module 11) : par la partie désignée avant de partager une livraison dans le CDE, puis par la partie désignante lors de la revue et de l'acceptation.

> [Pratique] L'IDS couvre seulement la partie alphanumérique du LOIN. La géométrie et la documentation se contrôlent autrement (revue, coordination, liste des documents). Un intervenant du forum buildingSMART le résume ainsi : l'IDS est « complémentaire » du niveau d'information nécessaire, il ne le remplace pas.

**Qui utilise l'IDS, et quand.**

| Moment | Acteur | Usage de l'IDS |
| --- | --- | --- |
| Consultation | Partie désignante (MOA, AMO) | Publier les IDS avec l'EIR pour que les candidats mesurent l'effort |
| Démarrage | Partie désignée principale | Reprendre les IDS dans le BEP, régler les exports (module 11, partie A) |
| Production | Équipes de production | Autocontrôle avant chaque partage dans le CDE |
| Livraison | Partie désignante | Contrôle d'acceptation ; rapport et BCF en cas d'écart |

**Un même fichier, trois contrôles.** Dans le CDE, une livraison passe par deux contrôles (module 2). Le même IDS sert à chaque passage, mais pas pour la même raison.

| Passage dans le CDE | Qui lance l'IDS | Ce que le résultat permet |
| --- | --- | --- |
| Avant de partager | L'équipe de tâche | Corriger tant que personne n'utilise le modèle |
| Avant d'autoriser | La partie désignée principale | Renvoyer à l'équipe une livraison incomplète |
| Avant d'accepter | Le maître d'ouvrage ou son assistant | Accepter ou refuser, avec un rapport opposable |

Les trois contrôles doivent employer **la même version** de l'IDS. Sinon, une équipe peut passer son autocontrôle et être refusée à l'arrivée sans avoir commis d'erreur.

> [Attention] L'IDS ne contrôle que le contenu de l'IFC. Il ne voit ni la révision, ni l'état, ni le nom du fichier dans le CDE, ni un procès-verbal en PDF, ni un budget. Une livraison peut être conforme à 100 % des IDS et refusée parce que les documents manquent.

> [Exemple pédagogique] **Une donnée, six étapes (ascenseurs du CHU).** Besoin de l'exploitation : maintenir les ascenseurs de brancardage (D-05). EIR : EX-ASC-101, à la réception. LOIN : volume simple, quatre données, notice. Dictionnaire : par exemple PR-ASC-101-04, profondeur utile de cabine, Pset_TransportElementElevator.ClearDepth. IDS : IDS-CHU-GEN-001 exige une valeur supérieure à zéro. Contrôle : l'ascensoriste le lance avant de partager, le maître d'ouvrage avant d'accepter. Que la cabine soit assez profonde pour un lit, en revanche, se vérifie par rapport au programme.

## IDS et MVD : deux outils différents

Les deux viennent de buildingSMART et parlent d'IFC, mais ils ne répondent pas à la même question.

| | MVD (Model View Definition) | IDS (Information Delivery Specification) |
| --- | --- | --- |
| Question | Quelle partie du schéma IFC un logiciel doit-il savoir écrire et lire ? | Quelles informations cette livraison de ce projet doit-elle contenir ? |
| Définition | Un sous-ensemble d'IFC, des modèles de concepts et un niveau de conformité pour les logiciels (politique MVD de buildingSMART, 2021) | Un fichier XML de spécifications : applicabilité et exigences, avec des facettes |
| Utilisateur principal | Éditeurs de logiciels, certification buildingSMART | Maîtres d'ouvrage, BIM managers, entreprises |
| Portée | Générique (par exemple Coordination View 2.0 pour IFC2x3, Reference View pour IFC4) | Propre à un projet, un jalon, un usage |
| Où on la voit | Dans l'en-tête du fichier IFC (FILE_DESCRIPTION) et dans la configuration d'export | En annexe de l'EIR, et dans les rapports de contrôle |
| Contrôle des valeurs | Possible mais lourd | Simple : listes, motifs, bornes |

La politique MVD de buildingSMART (2021) l'écrit clairement : les exigences d'échange propres à un projet relèvent de la combinaison **IDM et IDS**, et les projets sont « fortement découragés » de créer leurs propres MVD. En pratique : l'EIR exige une **version IFC et une vue de modèle** (ce que le logiciel exporte), et des **fichiers IDS** (ce que la livraison contient).

## Préparer les termes dans un dictionnaire bSDD

Une règle IDS ne vaut que si tout le monde comprend le même mot de la même façon. Avant d'écrire l'IDS, on stabilise donc les termes : classes, propriétés, unités, valeurs admises. Le **buildingSMART Data Dictionary (bSDD)** est le service de buildingSMART qui publie des dictionnaires en ligne, consultables sur search.bsdd.buildingsmart.org et par une API.

**Étape 1 : chercher d'abord le standard.** Le bSDD contient le dictionnaire officiel d'IFC 4.3. Chaque propriété y a une URI stable. Exemple vérifié le 14/12/2026 par l'API du bSDD :

| Champ | Valeur |
| --- | --- |
| URI | https://identifier.buildingsmart.org/uri/buildingsmart/ifc/4.3/prop/AssetIdentifier |
| Nom | Asset Identifier |
| Définition | « A unique identification assigned to an asset that enables its differentiation from other assets. » |
| Type | String |
| Statut | Active |

**Étape 2 : créer seulement ce qui manque, dans le dictionnaire de l'organisation.** Le guide de publication de buildingSMART donne la démarche et les règles :

- enregistrer l'organisation dans le bSDD et désigner le propriétaire et les administrateurs du contenu ;
- préparer les termes dans le modèle Excel du bSDD (ou un outil tiers), relier chaque classe aux entités IFC concernées (champ RelatedIfcEntityNamesList) ;
- noms et codes : PascalCase pour les codes, majuscule à chaque mot pour les noms, comme dans IFC ; pas de préfixe « Ifc » sur les classes ; le préfixe Pset_ est réservé au dictionnaire officiel d'IFC ;
- le dictionnaire se charge **en une seule fois** (toutes les classes et propriétés dans un même fichier ; les traductions à part) ;
- un contenu en **Preview** peut être modifié ou supprimé à tout moment ; une fois **activé**, il reste dans le bSDD et toute modification passe par une nouvelle version ;
- indiquer une licence et une adresse pour les demandes de modification.

**Étape 3 : relier l'IDS au dictionnaire.** Les facettes property, classification et material acceptent un attribut **uri** qui pointe vers la définition dans le bSDD. Le manuel IDS précise que cet attribut est **une information, non contrôlée** : l'IFC n'a pas besoin de porter la même URI. Il sert à lever les ambiguïtés et aux outils d'édition d'IDS.

```
<ids:property dataType="IFCLABEL" cardinality="required"
    uri="https://identifier.buildingsmart.org/uri/buildingsmart/ifc/4.3/prop/AssetIdentifier">
  <ids:propertySet><ids:simpleValue>Pset_ConstructionOccurence</ids:simpleValue></ids:propertySet>
  <ids:baseName><ids:simpleValue>AssetIdentifier</ids:simpleValue></ids:baseName>
</ids:property>
```

> [Attention] Le cours n'a pas publié de dictionnaire dans le bSDD (pas d'organisation enregistrée). La procédure ci-dessus suit le guide de buildingSMART consulté le 14/12/2026 ; vérifiez les conditions d'enregistrement et de licence avant de vous engager. Un maître d'ouvrage qui ne publie pas dans le bSDD garde la même discipline dans son propre dictionnaire (module 8) : un terme, une définition, un type, une unité, des valeurs admises.

## Structure d'un fichier

Un fichier IDS contient :

- un en-tête **info** : titre (obligatoire), copyright, version, description, auteur, date, objet (purpose), jalon (milestone) ;
- une liste de **specifications** ; chacune porte un nom, une version IFC (IFC2X3, IFC4 ou IFC4X3_ADD2), et peut porter un identifiant et des instructions ;
- dans chaque specification, une **applicability** (à quels objets s'applique la règle) et des **requirements** (ce que ces objets doivent porter).

```
<ids:ids>
  <ids:info> titre, version, date, jalon... </ids:info>
  <ids:specifications>
    <ids:specification name="..." ifcVersion="IFC4X3_ADD2" identifier="...">
      <ids:applicability minOccurs="1" maxOccurs="unbounded"> facettes </ids:applicability>
      <ids:requirements> facettes avec cardinalité </ids:requirements>
    </ids:specification>
  </ids:specifications>
</ids:ids>
```

> [Exemple pédagogique] **Lire un IDS en trois questions, avec IDS-ELE-001 (cas B).** À quels objets ? « applicability » : IfcTransformer de type VOLTAGE. Faut-il qu'il y en ait ? minOccurs="1" : un fichier sans transformateur est refusé. Que doivent-ils porter ? « requirements » : sept propriétés, dont le couplage dans une liste fermée et l'identifiant selon le motif PS-[A-Z]{3}-TR-[0-9]{3}.

## Les six facettes

| Facette | Ce qu'elle teste | Exemple |
| --- | --- | --- |
| entity | La classe IFC et, optionnellement, le type prédéfini | IFCTRANSFORMER, VOLTAGE |
| attribute | Un attribut IFC (Name, Description, Tag...) | Name non vide |
| property | Une propriété dans un jeu, avec type de données | Pset_DoorCommon.FireRating, IFCLABEL |
| classification | Une référence de classification (système, code) | système CLASSIF_MOA_EXEMPLE, motif ARC-MUR-NN |
| material | Le matériau associé | motif « Acier.* » |
| partOf | L'appartenance à un autre objet (agrégation, groupe, contenance spatiale, imbrication...) | contenu dans un IfcBuildingStorey |

Dans l'applicabilité, la facette entity est obligatoire ; les autres facettes affinent la sélection. Dans les exigences, toutes les facettes sont possibles.

## Les six facettes en détail

Le manuel IDS de buildingSMART décrit chaque facette par ses paramètres et par les combinaisons autorisées avec les cardinalités.

| Facette | Paramètres | Points à retenir |
| --- | --- | --- |
| entity | name (obligatoire), predefinedType | Classe en MAJUSCULES ; ne sélectionne pas les sous-classes. Obligatoire dans l'applicabilité. Pas de cardinalité |
| attribute | name (obligatoire), value | Seuls les attributs de la classe définis par le schéma (Name, Description, Tag, ObjectType...), pas les attributs dérivés ou inverses |
| property | propertySet et baseName (obligatoires), dataType, value, uri | Si une valeur est donnée, le dataType est exigé. Une propriété vide compte comme absente |
| classification | system, value, uri | Sans valeur : le système doit être présent. La valeur peut être un motif |
| material | value, uri | La valeur est comparée au nom ou à la catégorie du matériau |
| partOf | entity (obligatoire), relation | Relations : agrégation, groupe (IfcRelAssignsToGroup), contenance spatiale, imbrication (IfcRelNests), ouvertures et remplissages ; sans relation précisée, toutes sont parcourues |

**Combinaisons cardinalité et valeur** (manuel IDS) :

| Cardinalité | Sans valeur | Avec valeur |
| --- | --- | --- |
| required | L'information doit exister | L'information doit exister avec cette valeur |
| optional | Non autorisé pour attribute et classification (rien à exiger) | Si l'information existe, elle doit avoir cette valeur |
| prohibited | L'information ne doit pas exister | L'information ne doit pas avoir cette valeur (absente, c'est accepté) |

La facette partOf n'accepte pas optional.

> [Exemple pédagogique] **Une question concrète par facette.**

| Facette | Question posée au fichier |
| --- | --- |
| entity | Quels objets sont des CTA (IfcUnitaryEquipment, AIRHANDLER) ? |
| attribute | Chaque local du cas A a-t-il un nom (Name) ? |
| property | Chaque porte a-t-elle un degré coupe-feu (Pset_DoorCommon.FireRating) ? |
| classification | Chaque mur est-il classé dans le système du maître d'ouvrage ? |
| material | Les éléments de charpente du poste source sont-ils en acier ? |
| partOf | Chaque équipement est-il contenu dans un local ? |

**Une erreur fréquente avec optional.** Au CHU, seules certaines CTA ont une date de mise en service déjà connue à l'EXE. Avec optional et un motif de date, une CTA sans date passe, et une CTA datée « mars 2027 » est refusée. Avec required, toutes celles qui n'ont pas encore de date seraient refusées : ce choix convient au DOE, pas à l'EXE.

## Les cardinalités

Sur les **exigences** :

- **required** (valeur par défaut) : l'information doit être présente et conforme ;
- **optional** : si l'information est présente, elle doit être conforme ; son absence est admise ;
- **prohibited** : l'information ne doit pas être présente (ou ne doit pas avoir la valeur indiquée).

La facette partOf n'accepte que required et prohibited ; la facette entity n'a pas de cardinalité.

Sur l'**applicabilité**, minOccurs et maxOccurs disent combien d'objets applicables on attend dans le fichier :

- minOccurs="1" maxOccurs="unbounded" : au moins un objet attendu (la spécification échoue si aucun objet n'existe) ;
- minOccurs="0" maxOccurs="unbounded" : facultatif ;
- minOccurs="0" maxOccurs="0" : **interdit** — aucun objet de ce type ne doit exister.

> [Exemple pédagogique] La spécification EX-GEN-002 du fichier IDS-GEN-001 utilise minOccurs="0" maxOccurs="0" sur IFCBUILDINGELEMENTPROXY : elle échoue dès qu'un objet générique est présent.

## Valeurs simples et restrictions

Une valeur peut être **simple** (simpleValue : une seule valeur exacte) ou une **restriction** XML Schema :

- **enumeration** : liste fermée (SANS, EI 30, EI 60, EI 120) ;
- **pattern** : expression régulière (C[0-9]{2,3}/[0-9]{2,3} pour une classe de béton) ;
- **bornes** : minInclusive, maxInclusive, minExclusive, maxExclusive (puissance strictement positive) ;
- **longueur** : length, minLength, maxLength.

> [Exemple pédagogique] **Choisir la bonne restriction.**

| Besoin | Restriction | Accepté | Refusé |
| --- | --- | --- | --- |
| Degré coupe-feu (cas A) | enumeration | EI 60 | EI60, 60 minutes |
| Classe de béton (cas A) | pattern | C30/37 | B30 |
| Puissance d'un groupe (CHU) | borne minExclusive = 0 | 800000 | 0 |
| Identifiant d'actif (cas B) | pattern | PS-ABC-TR-001 | TR2 |

Un identifiant dont on ne contrôle que la longueur laisserait passer « XXXXXXXXXXXXX ». Le motif est plus sûr.

## Écrire une expression régulière pour un code d'actif

Un code d'actif mal formé bloque l'import en GMAO ou crée des doublons. La restriction **pattern** permet de le contrôler. L'IDS utilise le dialecte des **expressions régulières de XML Schema** : le manuel IDS renvoie à ce dialecte comme référence et prévient qu'il est plus simple que ceux des langages de programmation.

**Cinq règles du dialecte XML Schema.**

1. **Le motif porte sur toute la valeur** : CHU-[0-9]{2} accepte « CHU-01 » mais refuse « XCHU-01 » et « CHU-012 ». Inutile d'ancrer.
2. **^ et $ ne sont pas des ancres** : ce sont des caractères ordinaires. Constat fait avec IfcTester 0.9.0 : le motif ^CHU-[0-9]{2}$ refuse « CHU-01 » et accepte la chaîne « ^CHU-01$ ». C'est l'erreur la plus fréquente des auteurs habitués à d'autres outils.
3. **Le point est un joker** : CHU.[0-9]{2} accepte « CHUX01 ». Pour un point réel, écrire \. ; le tiret hors crochets est un caractère ordinaire.
4. **Pas de fonctions avancées** : pas de recherche en avant ou en arrière, pas de répétition non gourmande, pas de référence arrière.
5. **La casse compte** : « chu-b01... » ne passe pas un motif écrit en majuscules.

**Construire le motif pas à pas.** Format du code d'actif du CHU fictif : CHU-B<bâtiment>-N<niveau>-<famille>-<numéro>, par exemple CHU-B01-N00-PMP-0001.

| Partie | Règle | Motif |
| --- | --- | --- |
| Préfixe | Texte fixe | CHU- |
| Bâtiment | B puis deux chiffres | B[0-9]{2}- |
| Niveau | N puis deux chiffres | N[0-9]{2}- |
| Famille | Code fixe pour les pompes | PMP- |
| Numéro | Quatre chiffres | [0-9]{4} |

Motif complet : CHU-B[0-9]{2}-N[0-9]{2}-PMP-[0-9]{4}. **Tests faits avec IfcTester 0.9.0 (14/12/2026) :**

| Valeur | Résultat | Pourquoi |
| --- | --- | --- |
| CHU-B01-N00-PMP-0001 | Accepté | Conforme |
| XCHU-B01-N00-PMP-0001 | Refusé | Caractère en trop au début |
| CHU-B01-N00-PMP-00011 | Refusé | Cinq chiffres au lieu de quatre |
| CHU-B01-N-1-PMP-0001 | Refusé | Niveau mal écrit |
| chu-b01-n00-pmp-0001 | Refusé | Minuscules |
| CHU-B01-NRJ-PMP-0001 | Refusé | Lettres à la place des chiffres du niveau |

**Variante plusieurs familles et sous-sols** : CHU-B\d{2}-N(\d{2}|S[0-9])-(PMP|CTA|GEN)-\d{4} accepte « CHU-B01-NS1-CTA-0007 » et « CHU-B01-N03-GEN-0001 », refuse « CHU-B01-N03-ASC-0001 » (famille non listée). Testé avec IfcTester 0.9.0.

> [Pratique] Écrivez le motif en même temps que la règle de codification du maître d'ouvrage, et joignez à l'IDS une liste de valeurs correctes et incorrectes. Testez-la dans l'outil de contrôle retenu : les sites de test en ligne utilisent souvent un autre dialecte (où ^ et $ sont des ancres).

## Le type de données

La facette property porte un attribut **dataType** (IFCLABEL, IFCBOOLEAN, IFCELECTRICVOLTAGEMEASURE...). Un IFC qui porte la bonne valeur sous un mauvais type est non conforme. C'est pourquoi le dictionnaire du module 8 fixe le type de chaque propriété.

> [Pratique] Pour les grandeurs physiques, la valeur testée par IDS 1.0 est exprimée dans les unités SI de base. Une tension de 60 kV se teste donc comme 60000 (volts), quelles que soient les unités d'affichage du projet. Vérifier ce point avec l'outil de contrôle utilisé.

> [Exemple pédagogique] **Le numéro « 007 ».** Un fabricant numérote ses pompes 007, 008, 009. Si le numéro de série est livré comme un nombre, il devient 7 et ne correspond plus à la plaque. Le dictionnaire impose donc IfcIdentifier, un texte, et l'IDS le contrôle par dataType. À l'inverse, une puissance livrée comme texte « 800 kW » ne peut être ni comparée à une borne ni additionnée.

## Les six fichiers du cours

Les six fichiers du dossier 04_IDS/IDS_Exemples traduisent des exigences des modules 4 à 8. Tous ont été validés contre le schéma XSD officiel IDS 1.0, puis testés avec IfcTester 0.9.0 sur un IFC conforme et un IFC volontairement fautif.

| Fichier | Exigences | Facettes utilisées | IFC de test |
| --- | --- | --- | --- |
| IDS-ARC-001_Portes_coupe_feu | EX-ARC-001 | entity + predefinedType ; property avec enumeration | Cas A |
| IDS-STR-001_Elements_beton | EX-STR-001a et b | entity ; property booléenne ; property avec pattern | Cas A |
| IDS-CVC-001_Equipements_maintenables | EX-CVC-001 | entity + predefinedType ; attribute ; property (IFCIDENTIFIER, IFCDATE) | Cas A |
| IDS-GEN-001_Classification_et_objets_generiques | EX-GEN-001 et 002 | classification avec pattern ; applicabilité interdite (0..0) | Cas A |
| IDS-ELE-001_Transformateurs_HT_MT | EX-ELE-001 | property avec mesures électriques, bornes, enumeration, pattern | Cas B |
| IDS-STR-002_Fondations_et_charpente | EX-STR-010 et 011 | entity en exigence (predefinedType) ; material avec pattern ; property | Cas B |

## Exécuter un contrôle dans Bonsai et renvoyer les écarts en BCF

Bonsai (extension libre de Blender, anciennement BlenderBIM) intègre IfcTester dans une interface graphique. **Le cours ne l'a pas exécuté** : la description ci-dessous vient du code source du panneau (dépôt IfcOpenShell, branche v0.8.0, module bonsai/bim/module/tester, consulté le 14/12/2026). Les libellés sont ceux de l'interface anglaise.

1. Ouvrir Blender avec Bonsai ; dans l'éditeur Propriétés, onglet **Scène**, ouvrir l'onglet **Quality Control** puis le panneau **IFC Tester**.
2. Choisir le fichier à contrôler : soit l'IFC déjà ouvert dans Bonsai (case **Load from Memory**), soit un ou plusieurs fichiers IFC (*.ifc, *.ifczip, *.ifcxml).
3. Choisir un ou plusieurs fichiers **IDS**.
4. Options : **Generate HTML report**, **Generate ODS report** (tableur), **Flag Failed Entities**, **Hide skipped Specifications**.
5. Cliquer sur **Execute IfcTester**.
6. Lire le résultat : la liste des spécifications avec leur statut, et pour la spécification active, « Passed : n/N (%) », ses instructions et ses exigences. Pour chaque exigence, deux boutons : afficher les objets en échec et les **sélectionner** dans la vue 3D ; un bouton permet aussi de **colorer** les objets en échec.
7. La liste des objets en échec donne pour chacun l'élément et la **raison** (la même phrase que dans les rapports IfcTester).
8. Cliquer sur **Export BCF** et enregistrer le fichier .bcf : un sujet par écart, rattaché à l'objet.
9. Transmettre le BCF au titulaire, qui l'ouvre dans son outil BCF, corrige dans sa maquette d'origine et réexporte.

Le panneau propose aussi une application web d'IfcTester (**Start IfcTester Webapp**).

> [Pratique] Comme Bonsai utilise IfcTester, ses résultats doivent être les mêmes que ceux du script du cours. Vérifiez-le une fois avec les fichiers de 04_IDS/Exemple_Six_Facettes avant d'utiliser Bonsai en production : 3 pompes applicables, 1 conforme et 2 non conformes sur le fichier fautif.

## Variante IFC2x3

La référence du cours reste **IFC 4.3** (ISO 16739-1:2024). Beaucoup de logiciels et de projets échangent pourtant encore en **IFC2x3**. Un fichier IDS déclare sa version IFC dans chaque spécification (attribut ifcVersion) : un même IDS ne sert pas pour les deux versions. Le cours fournit donc une variante de ses six fichiers, dans le dossier 04_IDS/IDS_Exemples_IFC2X3.

> [Pratique] Constat fait avec IfcTester 0.9.0 : un IDS déclaré en IFC4X3_ADD2, appliqué à un fichier IFC2x3, est signalé non conforme pour version IFC incompatible. L'EIR doit fixer la version IFC des livraisons, et les IDS doivent être écrits pour cette version.

**Tableau des différences utiles au contrôle.** Classes, types prédéfinis et propriétés vérifiés dans les schémas IFC2X3 et IFC4X3_ADD2 et dans les gabarits de propriétés fournis avec IfcOpenShell 0.9.0 (13/12/2026).

| Sujet | IFC 4.3 (référence) | IFC2x3 (variante) | Traduction dans l'IDS IFC2X3 |
| --- | --- | --- | --- |
| Transformateur | IfcTransformer, type prédéfini VOLTAGE | Pas d'IfcTransformer : IfcEnergyConversionDevice typé par un IfcTransformerType VOLTAGE | entity IFCENERGYCONVERSIONDEVICE + predefinedType VOLTAGE (lu sur le type) |
| Centrale de traitement d'air | IfcUnitaryEquipment, AIRHANDLER | IfcEnergyConversionDevice typé par un IfcUnitaryEquipmentType AIRHANDLER | entity IFCENERGYCONVERSIONDEVICE + predefinedType AIRHANDLER |
| Disjoncteur | IfcProtectiveDevice, CIRCUITBREAKER | IfcFlowController typé par un IfcProtectiveDeviceType CIRCUITBREAKER | même principe, à partir de IFCFLOWCONTROLLER |
| Pompe | IfcPump | IfcFlowMovingDevice typé par un IfcPumpType | même principe |
| Sprinkleur | IfcFireSuppressionTerminal, SPRINKLER | IfcFlowTerminal typé par un IfcFireSuppressionTerminalType SPRINKLER | même principe |
| Tableau électrique | IfcElectricDistributionBoard | Pas de classe équivalente directe ; IfcElectricDistributionPoint | à définir avec les exportateurs utilisés |
| Portes, murs, poutres, poteaux, éléments de charpente | Type prédéfini sur l'occurrence (DOOR, STANDARD, BEAM, COLUMN, MEMBER) | Pas de type prédéfini sur l'occurrence | applicabilité sans predefinedType |
| Murs | IfcWall | IfcWall ou IfcWallStandardCase, très fréquent dans les exports | liste IFCWALL et IFCWALLSTANDARDCASE : la facette entity ne prend pas les sous-classes |
| Semelles | IfcFooting, PAD_FOOTING ; Pset_FootingCommon.LoadBearing | IfcFooting, PAD_FOOTING existe ; Pset_FootingCommon absent | contrôle du type seulement |
| Classe de résistance du béton | Pset_ConcreteElementGeneral.StrengthClass | Pset_ConcreteElementGeneral existe mais sans StrengthClass | jeu propre au MOA (MOA_Beton.ClasseResistance) |
| Date de mise en service | Pset_ConstructionOccurence.InstallationDate (IfcDate) | Ni ce jeu, ni le type IfcDate | jeu propre au MOA (MOA_Exploitation.DateMiseEnService), texte AAAA-MM-JJ |
| Identifiant d'actif | Pset_ConstructionOccurence.AssetIdentifier | Absent | jeu propre au MOA (MOA_Exploitation.IdentifiantActif) |
| Caractéristiques du transformateur | Pset_TransformerTypeCommon sur le type ou l'occurrence | Pset_TransformerTypeCommon sur le type seulement | propriétés portées par le type, héritées par l'occurrence lors du contrôle |
| Couplage du transformateur | Pset_TransformerTypeCommon.TransformerVectorGroup, liste fermée | Absent | non contrôlé dans la variante, ou jeu propre au MOA |
| Fabricant, référence, n° de série | Pset_ManufacturerTypeInformation, Pset_ManufacturerOccurrence | Mêmes jeux et mêmes noms | identique |
| Degré coupe-feu des portes | Pset_DoorCommon.FireRating | Identique | identique |

> [Norme] Les jeux MOA_Beton et MOA_Exploitation sont inventés pour les exemples du cours. Dans un projet réel, ils sont définis dans le dictionnaire du maître d'ouvrage (module 8), jamais avec le préfixe Pset_.

**Les six fichiers de la variante.** Mêmes identifiants et mêmes exigences que les fichiers IFC 4.3 ; chaque fichier explique en commentaire ce qui change. Tous ont été validés contre le schéma XSD IDS 1.0 et testés avec IfcTester 0.9.0 sur un IFC2x3 conforme et un IFC2x3 fautif.

| Fichier IFC2X3 | Changement principal par rapport à IFC 4.3 |
| --- | --- |
| IDS-ARC-001_IFC2X3_Portes_coupe_feu | Applicabilité sans type prédéfini |
| IDS-STR-001_IFC2X3_Elements_beton | Classe de résistance dans MOA_Beton |
| IDS-CVC-001_IFC2X3_Equipements_maintenables | IfcEnergyConversionDevice typé AIRHANDLER ; date dans MOA_Exploitation |
| IDS-GEN-001_IFC2X3_Classification_et_objets_generiques | Murs IFCWALL et IFCWALLSTANDARDCASE |
| IDS-ELE-001_IFC2X3_Transformateurs_HT_MT | IfcEnergyConversionDevice typé VOLTAGE ; identifiant d'actif dans MOA_Exploitation ; couplage non contrôlé |
| IDS-STR-002_IFC2X3_Fondations_et_charpente | Semelles : type seulement |

# Schémas explicatifs

![La place de l'IDS dans la chaîne des exigences](schema:m10_chaine_ids)

![Structure d'un fichier IDS 1.0](schema:m10_structure_ids)

# Exemple simple

> [Exemple pédagogique] Extrait du fichier IDS-ARC-001 (exigence EX-ARC-001).

```
<ids:specification name="EX-ARC-001 Degré coupe-feu des portes"
                   ifcVersion="IFC4X3_ADD2" identifier="IDS-ARC-001">
  <ids:applicability minOccurs="1" maxOccurs="unbounded">
    <ids:entity>
      <ids:name><ids:simpleValue>IFCDOOR</ids:simpleValue></ids:name>
      <ids:predefinedType><ids:simpleValue>DOOR</ids:simpleValue></ids:predefinedType>
    </ids:entity>
  </ids:applicability>
  <ids:requirements>
    <ids:property dataType="IFCLABEL" cardinality="required">
      <ids:propertySet><ids:simpleValue>Pset_DoorCommon</ids:simpleValue></ids:propertySet>
      <ids:baseName><ids:simpleValue>FireRating</ids:simpleValue></ids:baseName>
      <ids:value>
        <xs:restriction base="xs:string">
          <xs:enumeration value="SANS"/>
          <xs:enumeration value="EI 30"/>
          <xs:enumeration value="EI 60"/>
          <xs:enumeration value="EI 120"/>
        </xs:restriction>
      </ids:value>
    </ids:property>
  </ids:requirements>
</ids:specification>
```

Lecture : « Toutes les portes de type DOOR (au moins une attendue) doivent porter Pset_DoorCommon.FireRating, de type IfcLabel, avec une valeur de la liste. » Résultat sur le fichier fautif : la porte qui porte « 60 minutes » est signalée non conforme.

# Exemple professionnel

> [Exemple pédagogique] Extrait du fichier IDS-ELE-001 (cas B, exigence EX-ELE-001). Les propriétés sont standard IFC 4.3 ; le motif d'identifiant est inventé pour l'exercice.

```
<ids:applicability minOccurs="1" maxOccurs="unbounded">
  <ids:entity>
    <ids:name><ids:simpleValue>IFCTRANSFORMER</ids:simpleValue></ids:name>
    <ids:predefinedType><ids:simpleValue>VOLTAGE</ids:simpleValue></ids:predefinedType>
  </ids:entity>
</ids:applicability>
<ids:requirements>
  <ids:property dataType="IFCELECTRICVOLTAGEMEASURE" cardinality="required">
    <ids:propertySet><ids:simpleValue>Pset_TransformerTypeCommon</ids:simpleValue></ids:propertySet>
    <ids:baseName><ids:simpleValue>PrimaryVoltage</ids:simpleValue></ids:baseName>
  </ids:property>
  <ids:property dataType="IFCPOWERMEASURE" cardinality="required">
    <ids:propertySet><ids:simpleValue>Pset_TransformerTypeCommon</ids:simpleValue></ids:propertySet>
    <ids:baseName><ids:simpleValue>MaximumApparentPower</ids:simpleValue></ids:baseName>
    <ids:value><xs:restriction base="xs:double"><xs:minExclusive value="0"/></xs:restriction></ids:value>
  </ids:property>
  <ids:property dataType="IFCLABEL" cardinality="required">
    <ids:propertySet><ids:simpleValue>Pset_ConstructionOccurence</ids:simpleValue></ids:propertySet>
    <ids:baseName><ids:simpleValue>AssetIdentifier</ids:simpleValue></ids:baseName>
    <ids:value><xs:restriction base="xs:string"><xs:pattern value="PS-[A-Z]{3}-TR-[0-9]{3}"/></xs:restriction></ids:value>
  </ids:property>
  <!-- + SecondaryVoltage, TransformerVectorGroup (liste IFC 4.3), Manufacturer, SerialNumber -->
</ids:requirements>
```

Résultats du contrôle (fichier 04_IDS/Rapports_Controle/Synthese_controles.md) :

| IFC | Transformateurs contrôlés | Conformes | Non conformes | Cause |
| --- | --- | --- | --- | --- |
| Cas_B_Poste_Source_conforme.ifc | 2 | 2 | 0 | — |
| Cas_B_Poste_Source_fautif.ifc | 2 | 1 | 1 | TR2 : identifiant « TR2 » hors motif ; couplage « YNd11 » hors liste IFC 4.3 |

**Même exigence, variante IFC2X3** (extrait de IDS-ELE-001_IFC2X3) : seule l'applicabilité et l'identifiant d'actif changent.

```
<ids:specification name="EX-ELE-001 Données des transformateurs" ifcVersion="IFC2X3" identifier="IDS-ELE-001">
  <ids:applicability minOccurs="1" maxOccurs="unbounded">
    <ids:entity>
      <ids:name><ids:simpleValue>IFCENERGYCONVERSIONDEVICE</ids:simpleValue></ids:name>
      <ids:predefinedType><ids:simpleValue>VOLTAGE</ids:simpleValue></ids:predefinedType>
    </ids:entity>
  </ids:applicability>
  <ids:requirements>
    <!-- PrimaryVoltage, SecondaryVoltage, MaximumApparentPower : portés par l'IfcTransformerType -->
    <ids:property dataType="IFCLABEL" cardinality="required">
      <ids:propertySet><ids:simpleValue>MOA_Exploitation</ids:simpleValue></ids:propertySet>
      <ids:baseName><ids:simpleValue>IdentifiantActif</ids:simpleValue></ids:baseName>
      <ids:value><xs:restriction base="xs:string"><xs:pattern value="PS-[A-Z]{3}-TR-[0-9]{3}"/></xs:restriction></ids:value>
    </ids:property>
  </ids:requirements>
</ids:specification>
```

Résultat sur Cas_B_Poste_Source_IFC2X3_fautif.ifc : TR2 non conforme (identifiant « TR2 » hors format). Le couplage n'étant pas contrôlé dans la variante, l'erreur « YNd11 » de la version IFC 4.3 n'a pas d'équivalent.

> [Pratique] La sélection d'un IfcEnergyConversionDevice par le type prédéfini de son type (VOLTAGE) a été vérifiée avec IfcTester. Avant d'utiliser un autre outil sur des fichiers IFC2x3, vérifiez qu'il fait la même résolution, avec les fichiers de test de la variante.

**Les six facettes dans une seule spécification** (04_IDS/Exemple_Six_Facettes/IDS-GMAO-001_Pompes_six_facettes.ids, généré et testé par _scripts/generer_exemple_six_facettes.py).

> [Exemple pédagogique] CHU fictif, exigence EX-GMAO-001 : « les pompes affectées au système de chauffage sont repérées, codées, classées, décrites et localisées, pour l'import en GMAO ». Le format du code d'actif et la classification CLASSIF_MOA_EXEMPLE sont inventés pour le cours.

```
<ids:applicability minOccurs="1" maxOccurs="unbounded">
  <ids:entity><ids:name><ids:simpleValue>IFCPUMP</ids:simpleValue></ids:name></ids:entity>
  <ids:partOf relation="IFCRELASSIGNSTOGROUP">
    <ids:entity><ids:name><ids:simpleValue>IFCDISTRIBUTIONSYSTEM</ids:simpleValue></ids:name></ids:entity>
  </ids:partOf>
</ids:applicability>
<ids:requirements>
  <ids:attribute cardinality="required">  Name : P-[0-9]{2}-[A-Z]  </ids:attribute>
  <ids:property dataType="IFCLABEL" cardinality="required" uri="(bSDD AssetIdentifier)">
      Pset_ConstructionOccurence.AssetIdentifier : CHU-B[0-9]{2}-N[0-9]{2}-PMP-[0-9]{4}  </ids:property>
  <ids:property dataType="IFCIDENTIFIER" cardinality="optional">
      Pset_ManufacturerOccurrence.SerialNumber : au moins 4 caractères  </ids:property>
  <ids:classification cardinality="required">  CLASSIF_MOA_EXEMPLE : CVC-PMP-[0-9]{2}  </ids:classification>
  <ids:material cardinality="required">  (Fonte|Acier|Inox).*  </ids:material>
  <ids:partOf relation="IFCRELCONTAINEDINSPATIALSTRUCTURE" cardinality="required">  IFCSPACE  </ids:partOf>
</ids:requirements>
```

(Extrait simplifié : le fichier complet donne chaque valeur dans sa balise xs:restriction.)

**Résultat réel du contrôle (IfcTester 0.9.0, 14/12/2026).** Fichier conforme : 3 pompes applicables, 3 conformes, 18 vérifications sur 18 réussies. Fichier fautif : 3 pompes applicables, 1 conforme, 2 non conformes, 12 vérifications sur 18 réussies :

| Facette | Objet en échec | Raison donnée par IfcTester |
| --- | --- | --- |
| attribute | pompe 3 | The attribute value "pompe 3" does not match the requirement |
| property (requise) | P-01-B | The property value "CHU-B1-N00-PMP-12" does not match the requirements |
| property (optionnelle) | pompe 3 | The property value "SN" does not match the requirements |
| classification | pompe 3 | The entity has no classification |
| material | pompe 3 | The material names and categories of "{'PVC', None}" does not match the requirement |
| partOf | pompe 3 | The entity has a relationship with incorrect entities: "IFCBUILDINGSTOREY" |

La pompe P-01-B n'a pas de numéro de série : l'exigence optionnelle ne la signale pas. La pompe 3 en porte un trop court : elle est signalée. Le fichier BCF IDS-GMAO-001__Cas_CHU_Pompes_fautif.bcf contient un sujet par écart.

**En IFC2x3**, cette spécification ne se transpose pas telle quelle : la classe IfcPump n'existe pas (IfcFlowMovingDevice typé par un IfcPumpType) et Pset_ConstructionOccurence non plus (code d'actif dans MOA_Exploitation.IdentifiantActif, voir la variante IFC2X3 ci-dessus). La variante IFC2X3 de cet exemple n'a pas été produite.

# Application sur un projet marocain

> [Exemple pédagogique]

Pour un maître d'ouvrage marocain, l'IDS présente un intérêt particulier : il permet de **contrôler objectivement** les livraisons, ce qui facilite la réception et réduit les discussions sur ce qui était « attendu ». Trois recommandations :

1. Annexer les fichiers IDS à l'EIR (chapitre 18) et les citer par identifiant dans les exigences (chapitre 7).
2. Publier les IDS **dès la consultation**, pour que les soumissionnaires mesurent l'effort demandé.
3. Rédiger les champs description et instructions en français : ils apparaissent dans les rapports de contrôle lus par les entreprises.

**Codification des actifs.** Les maîtres d'ouvrage marocains qui exploitent un patrimoine important (hôpitaux, réseaux, établissements publics) ont souvent déjà une règle de codification dans leur GMAO. Le bon réflexe est de la recopier telle quelle en expression régulière, de la tester sur des codes réels extraits de la GMAO, puis de la publier dans l'IDS dès la consultation. Si la règle n'existe pas encore, l'écrire avant l'EIR : c'est une décision d'exploitant, pas de BIM manager.

**Dictionnaire.** Publier un dictionnaire dans le bSDD n'est pas un préalable. Un maître d'ouvrage peut d'abord tenir son dictionnaire (module 8) avec les mêmes règles que le bSDD (définition, type, unité, valeurs admises), et réutiliser les URI des propriétés IFC 4.3 du bSDD dans ses IDS.

Pour le cas B, l'IDS-ELE-001 vérifie le format des identifiants d'actifs avant l'import en GMAO : une erreur détectée à la livraison coûte beaucoup moins cher qu'une erreur découverte à l'import.

# Procédure étape par étape

1. Choisir une exigence EX-xxx et ses propriétés PR-xxx dans le dictionnaire ; vérifier dans le bSDD si chaque propriété existe en standard IFC 4.3 et noter son URI.
2. Écrire l'applicabilité : classe IFC, type prédéfini, et éventuellement classification ou appartenance.
3. Fixer minOccurs/maxOccurs : au moins un objet attendu, facultatif ou interdit.
4. Écrire une facette d'exigence par propriété : jeu, nom, dataType, cardinalité.
5. Ajouter les restrictions de valeurs (liste, motif, bornes) ; pour un motif, le tester sur une liste de valeurs correctes et incorrectes, sans ^ ni $.
6. Renseigner identifier et instructions avec l'identifiant de l'exigence.
7. **Valider le fichier contre le schéma XSD officiel IDS 1.0.**
8. **Tester sur un IFC conforme** : tout doit passer.
9. **Tester sur un IFC fautif** construit exprès : chaque défaut doit être détecté.
10. Versionner l'IDS et le citer dans l'EIR.
11. Au contrôle (Bonsai ou script) : lire le statut de chaque spécification, sélectionner les objets en échec, exporter le BCF et le transmettre.

> [Pratique] Règle du cours : un fichier IDS qui n'a pas passé les étapes 7 à 9 n'est pas livré comme fichier fonctionnel.

# Tableau récapitulatif

| Élément | Rôle | Valeurs |
| --- | --- | --- |
| info | En-tête | title obligatoire ; version, date, milestone... |
| specification | Une règle | name, ifcVersion, identifier |
| applicability | Sélection des objets | facettes ; minOccurs/maxOccurs |
| requirements | Exigences | facettes avec cardinalité |
| cardinality | Présence | required, optional, prohibited |
| simpleValue | Valeur exacte | — |
| restriction | Valeurs admises | enumeration, pattern, bornes, longueur |
| pattern | Motif XML Schema | Porte sur toute la valeur ; ^ et $ sont des caractères ordinaires |
| uri | Lien vers le bSDD | Information, non contrôlée |
| MVD | Ce que le logiciel exporte | Fixée par la version IFC et la configuration d'export |
| IDS | Ce que la livraison contient | Annexe de l'EIR, propre au projet |

# Erreurs fréquentes

1. Écrire la classe IFC en casse mixte (IfcDoor) : IDS 1.0 attend des majuscules (IFCDOOR).
2. Oublier le dataType : la propriété est trouvée mais le type n'est pas vérifié.
3. Utiliser une version IFC différente de celle des livraisons.
4. Mettre minOccurs="1" sur une règle qui peut légitimement ne s'appliquer à aucun objet.
5. Livrer un IDS sans l'avoir validé contre le XSD.
6. Ne tester que sur un fichier conforme : on ne sait pas si la règle détecte les erreurs.
7. Tester une tension en kV alors que la valeur est comparée en unités SI.
8. Appliquer un IDS IFC 4.3 à une livraison IFC2x3, ou écrire IFCWALL seul pour des murs exportés en IfcWallStandardCase.
9. Encadrer un motif par ^ et $ : avec le dialecte XML Schema, plus aucune valeur correcte ne passe.
10. Croire que l'attribut uri est contrôlé : il ne l'est pas.
11. Demander une « MVD du projet » pour exprimer des exigences de propriétés : c'est le rôle de l'IDS.
12. Créer une propriété d'organisation qui existe déjà en standard IFC 4.3 (vérifier dans le bSDD d'abord).
13. Employer une version de l'IDS à l'autocontrôle et une autre à l'acceptation.
14. Conclure « livraison acceptée » parce que l'IDS est conforme, sans vérifier les documents ni les métadonnées.

# Bonnes pratiques

1. Une spécification par exigence, identifiée comme elle.
2. Majuscules pour les classes IFC et les types de données.
3. Validation XSD, puis test conforme et test fautif.
4. Instructions en français, utiles à l'entreprise qui corrige.
5. Préférer les propriétés standard : elles sont connues des outils.
6. Versionner les IDS comme les autres annexes de l'EIR.
7. Si les livraisons sont en IFC2x3, fournir une variante IDS IFC2X3 testée, en gardant IFC 4.3 comme référence.
8. Chaque motif est livré avec ses exemples de valeurs correctes et incorrectes.
9. Remplir description et instructions : Bonsai et les rapports les affichent à l'entreprise qui corrige.
10. Annoncer toute nouvelle version d'un IDS avant qu'elle serve à accepter une livraison, et dire à partir de quel jalon elle s'applique.

# Exercice d'application

**Exercice 1 (motif).** Les CTA du CHU fictif sont codées CHU-B<bâtiment sur deux chiffres>-<niveau>-CTA-<numéro sur trois chiffres>, où le niveau est N suivi de deux chiffres pour les étages, ou S1 à S3 pour les sous-sols. Écrivez le motif IDS et donnez trois valeurs refusées, chacune pour une raison différente.

**Exercice 2 (bSDD).** Cherchez dans le bSDD la propriété IFC 4.3 « SerialNumber » : relevez son URI, sa définition et son type. Faut-il créer une propriété d'organisation pour le numéro de série ?

**Exercice 3 (Bonsai).** Avec Bonsai, contrôlez Cas_CHU_Pompes_fautif.ifc avec IDS-GMAO-001, exportez le BCF et comparez le nombre de pompes en échec avec le tableau de l'exemple professionnel.

**Exercice 4 (spécification).** Écrivez la spécification IDS de l'exigence suivante (cas B) : « Toutes les semelles isolées (IfcFooting, PAD_FOOTING) doivent porter Pset_FootingCommon.LoadBearing à VRAI. Au moins une semelle est attendue. » Puis décrivez le test fautif qui prouve que votre règle détecte une erreur.

# Corrigé détaillé

**Exercice 1.** Motif : CHU-B[0-9]{2}-(N[0-9]{2}|S[1-3])-CTA-[0-9]{3}. Tests faits avec IfcTester 0.9.0 : « CHU-B02-S2-CTA-014 » et « CHU-B02-N04-CTA-001 » sont acceptés ; « CHU-B02-S4-CTA-014 » (sous-sol hors plage), « CHU-B02-N4-CTA-001 » (un seul chiffre de niveau) et « CHU-B02-S2-CTA-14 » (deux chiffres de numéro) sont refusés. Le même motif écrit ^CHU-...$ refuse aussi la valeur correcte. Barème sur 10 : motif juste (6), trois contre-exemples justifiés (4).

**Exercice 2.** URI : https://identifier.buildingsmart.org/uri/buildingsmart/ifc/4.3/prop/SerialNumber ; définition : « The manufacturer's serial number assigned to an occurrence of a product. » ; type : String (relevé par l'API du bSDD le 14/12/2026). Elle existe en standard, rangée dans Pset_ManufacturerOccurrence : on ne crée pas de propriété d'organisation.

**Exercice 3.** Non rejoué par le cours dans Bonsai. Résultat attendu, puisque Bonsai utilise IfcTester : 3 pompes applicables, 1 conforme, 2 non conformes (P-01-B et pompe 3), et six exigences en échec. Un écart avec ce résultat est à signaler et à expliquer (version de Bonsai, fichier chargé en mémoire modifié...).

**Exercice 4.** Deux écritures sont possibles. La première sélectionne toutes les semelles et exige le type : c'est celle du fichier IDS-STR-002, qui détecte aussi une semelle mal typée.

```
<ids:specification name="EX-STR-010 Semelles isolées" ifcVersion="IFC4X3_ADD2" identifier="IDS-STR-010">
  <ids:applicability minOccurs="1" maxOccurs="unbounded">
    <ids:entity><ids:name><ids:simpleValue>IFCFOOTING</ids:simpleValue></ids:name></ids:entity>
  </ids:applicability>
  <ids:requirements>
    <ids:entity>
      <ids:name><ids:simpleValue>IFCFOOTING</ids:simpleValue></ids:name>
      <ids:predefinedType><ids:simpleValue>PAD_FOOTING</ids:simpleValue></ids:predefinedType>
    </ids:entity>
    <ids:property dataType="IFCBOOLEAN" cardinality="required">
      <ids:propertySet><ids:simpleValue>Pset_FootingCommon</ids:simpleValue></ids:propertySet>
      <ids:baseName><ids:simpleValue>LoadBearing</ids:simpleValue></ids:baseName>
      <ids:value><ids:simpleValue>TRUE</ids:simpleValue></ids:value>
    </ids:property>
  </ids:requirements>
</ids:specification>
```

**Test fautif.** Le fichier Cas_B_Poste_Source_fautif.ifc contient une semelle de type STRIP_FOOTING : la règle la signale non conforme. Un second test consisterait à retirer LoadBearing d'une semelle PAD_FOOTING.

**Variante.** Mettre PAD_FOOTING dans l'applicabilité ne contrôle que les semelles déjà bien typées : une semelle mal typée échappe au contrôle. C'est une erreur de conception fréquente.

Barème de l'exercice 4 sur 20 : structure (4), applicabilité et cardinalité (4), propriété et dataType (4), valeur booléenne (2), test fautif (4), analyse de la variante (2).

# Questions d'auto-évaluation

1. L'IDS contrôle-t-il les collisions géométriques ? a) Oui ; b) Non.
2. Citez les six facettes.
3. Que signifie minOccurs="0" maxOccurs="0" sur l'applicabilité ?
4. Quelle est la différence entre optional et required ?
5. Quelles sont les trois vérifications avant de livrer un IDS ?
6. En IFC2x3, quelle classe porte un transformateur ?
7. Une MVD et un IDS, lequel exprime les exigences propres au projet ?
8. L'attribut uri d'une facette property est-il contrôlé ?
9. Le motif ^PS-[0-9]{3}$ accepte-t-il la valeur PS-001 ?
10. Dans Bonsai, quel bouton produit le fichier des écarts à transmettre ?

**Réponses.** 1 b ; 2 entity, attribute, property, classification, material, partOf ; 3 aucun objet de ce type ne doit exister ; 4 optional admet l'absence mais exige la conformité si présente ; 5 validation XSD, test conforme, test fautif ; 6 un IfcEnergyConversionDevice typé par un IfcTransformerType VOLTAGE ; 7 l'IDS ; 8 non, c'est une information ; 9 non, ^ et $ sont des caractères ordinaires en XML Schema ; 10 Export BCF.

# Résumé du module

- L'IDS 1.0 traduit la partie **alphanumérique** de l'EIR en règles lisibles par une machine ; la **MVD** dit ce que le logiciel exporte, l'**IDS** ce que la livraison contient.
- Les termes se préparent **avant** l'IDS, dans un dictionnaire (bSDD ou dictionnaire du MOA) ; l'attribut **uri** relie la facette à sa définition.
- Un code d'actif se contrôle par un **motif XML Schema**, qui porte sur toute la valeur, sans ^ ni $.
- **Bonsai** exécute IfcTester dans une interface graphique et exporte les écarts en **BCF**.
- Une **spécification** = une applicabilité + des exigences, avec **six facettes** et des **cardinalités**.
- Les **restrictions** (liste, motif, bornes) rendent les valeurs contrôlables.
- Tout IDS est **validé contre le XSD** et **testé sur un IFC conforme et un IFC fautif** avant d'être livré.
- La **variante IFC2X3** traduit les mêmes exigences avec les classes et propriétés d'IFC2x3 ; certaines propriétés standard d'IFC 4.3 y deviennent des propriétés propres au maître d'ouvrage.

**Pièce à produire :** les fichiers IDS du projet de l'apprenant, avec leurs rapports de test.

#! Références citées dans ce module

| Référence | Usage | Statut au 14/12/2026 |
| --- | --- | --- |
| IDS 1.0 (buildingSMART) | Standard du module | Version finale, juin 2024 ; XSD version 1.0.0 |
| ISO 16739-1:2024 (IFC 4.3) | Classes, propriétés, types | En vigueur ; référence du cours |
| IFC2x3 (buildingSMART) | Variante des fichiers IDS | Version antérieure, encore très utilisée ; schéma IFC2X3 d'IfcOpenShell 0.9.0 |
| IfcTester 0.9.0 | Outil de test utilisé | Logiciel libre (IfcOpenShell) |
| Manuel utilisateur IDS (buildingSMART/IDS, dossier Documentation/UserManual) | Facettes, cardinalités, restrictions, motifs, attribut uri | Consulté le 14/12/2026 |
| buildingSMART, MVD policy IFC4.x (2021) | Distinction MVD et IDS | Consultée le 14/12/2026 |
| bSDD : guide de publication (technical.buildingsmart.org) et API (api.bsdd.buildingsmart.org) | Préparer les termes ; URI AssetIdentifier et SerialNumber | Consultés le 14/12/2026 ; aucun dictionnaire publié par le cours |
| Bonsai (dépôt IfcOpenShell, branche v0.8.0, module tester) | Contrôle IDS et export BCF | Code source lu le 14/12/2026 ; non exécuté |
