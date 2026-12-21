---
titre: Transformer les objectifs en exigences d'information
sous_titre: Écrire des exigences identifiées, mesurables et vérifiables
version: "1.0 — production d'ensemble des modules 2 à 15"
fichier: Module_04_Exigences.docx
---

#! Fiche du module

| Rubrique | Contenu |
| --- | --- |
| Bloc | B. Définir les besoins |
| Durée | 5 heures (2 h de cours, 2 h 30 d'exercices, 30 min d'auto-évaluation) |
| Niveau | Intermédiaire ; modules 1 à 3 acquis |
| Pièce du dossier de l'apprenant | Matrice des exigences d'information (première version), à partir du registre du module 3 |
| Modèle associé | 02_TEMPLATES/Matrice_Exigences.xlsx (étape 7) |

# Objectifs pédagogiques

À la fin de ce module, l'apprenant est capable de :

1. Décrire les dix attributs d'une exigence d'information et justifier chacun.
2. Appliquer une convention d'identifiants qui assure la traçabilité jusqu'aux fichiers IDS.
3. Transformer une ligne du registre des besoins en exigence complète.
4. Reconnaître une exigence mal écrite et la corriger.
5. Distinguer un critère d'acceptation mesurable d'une appréciation subjective.
6. Éliminer les exigences inutiles avec le test « qui l'utilise, pour quelle décision ? ».

# Prérequis

Module 3 : le registre des besoins validé. Chaque ligne D-xx du registre devient une ou plusieurs exigences EX-xxx dans ce module.

# Explication théorique approfondie

## Ce qu'est une exigence d'information

Une exigence d'information est une **obligation de livrer une information précise**, adressée à un titulaire, à un moment donné, sous une forme donnée, avec une règle qui permet de dire si elle est satisfaite. Elle n'est ni un souhait, ni une description de méthode.

Trois qualités sont indispensables :

- **Identifiée** : elle porte un identifiant unique, stable, qui permet de la citer dans le contrat, la matrice LOIN, le dictionnaire, l'IDS et le rapport de contrôle.
- **Mesurable** : la quantité ou la proportion attendue est chiffrée (100 % des portes, toutes les CTA, chaque local).
- **Vérifiable** : une personne extérieure peut constater, sans débat, si elle est satisfaite.

> [Norme] L'ISO 19650-1:2018 et l'ISO 19650-2:2018 demandent que les exigences d'information s'accompagnent de critères d'acceptation. Les dix attributs ci-dessous sont une méthode de ce cours pour rendre ces exigences opérationnelles ; ils ne sont pas énumérés tels quels par la norme.

## Les dix attributs d'une exigence

| N° | Attribut | Question à laquelle il répond | Exemple |
| --- | --- | --- | --- |
| 1 | Identifiant unique | Comment la citer sans ambiguïté ? | EX-CVC-001 |
| 2 | Objectif | Quelle décision ou quel usage sert-elle ? | Alimenter la GMAO pour démarrer la maintenance (D-03) |
| 3 | Responsable de livraison | Quel titulaire la livre ? | Titulaire du lot CVC |
| 4 | Objet ou système concerné | Sur quels objets porte-t-elle ? | Centrales de traitement d'air (IfcUnitaryEquipment, type AIRHANDLER) |
| 5 | Information attendue | Quelles données exactement ? | Fabricant, référence, numéro de série, date de mise en service |
| 6 | Format | Sous quelle forme ? | IFC 4.3 et fichier tabulaire pour la GMAO |
| 7 | Niveau de besoin d'information | Avec quel niveau de détail ? | Renvoi à la matrice LOIN, ligne LOIN-CVC-01 |
| 8 | Jalon de livraison | Quand ? | DOE, au plus tard aux opérations préalables à la réception |
| 9 | Moyen de contrôle | Comment est-elle vérifiée ? | Contrôle automatique par IDS-CVC-001 + contrôle visuel des fiches |
| 10 | Critère d'acceptation | Quand est-elle satisfaite ? | 100 % des CTA portent les quatre données ; aucune valeur vide |

Ces dix attributs forment les colonnes de la matrice des exigences.

## La convention d'identifiants

L'identifiant est la colonne vertébrale de la traçabilité. Ce cours propose la convention suivante, à adapter au maître d'ouvrage :

- **EX-DOM-NNN** pour une exigence : DOM est le domaine (ARC architecture, STR structure, ELE électricité, CVC, PLB plomberie, SSI sécurité incendie, GEN général), NNN un numéro d'ordre.
- **LOIN-DOM-NN** pour la ligne de la matrice LOIN associée.
- **PR-DOM-NNN-NN** pour une propriété du dictionnaire issue de l'exigence.
- **IDS-DOM-NNN** pour la spécification IDS qui la contrôle.

Une exigence EX-CVC-001 se retrouve ainsi dans LOIN-CVC-01, PR-CVC-001-01 à PR-CVC-001-04, IDS-CVC-001 et dans chaque ligne du rapport de contrôle. Un auditeur peut remonter de n'importe quelle anomalie jusqu'à la décision du maître d'ouvrage qui la justifie.

> [Pratique] Un identifiant ne se réutilise jamais. Une exigence supprimée garde son numéro, marqué « supprimée », pour que les documents qui la citaient restent compréhensibles.

## Le critère d'acceptation : le cœur de l'exigence

Un critère d'acceptation transforme une attente en règle de décision. Il répond à la question « à partir de quand cette livraison est-elle conforme ? ». Il comporte toujours :

- **une population** : quels objets sont comptés (toutes les portes de fonction coupe-feu) ;
- **une condition** : ce que chaque objet doit satisfaire (porter une valeur de degré coupe-feu dans la liste fermée) ;
- **un seuil** : la proportion exigée (100 %, ou un seuil inférieur justifié pour une livraison intermédiaire) ;
- **une méthode** : comment on compte (contrôle IDS, revue manuelle d'un échantillon).

Les seuils inférieurs à 100 % se justifient pour des livraisons intermédiaires (par exemple 80 % en APD, 100 % au DOE). Ils doivent être écrits dans l'EIR, jamais négociés après coup.

## Le test d'utilité

Chaque exigence doit pouvoir répondre à la question « **qui l'utilise, pour quelle décision ?** ». Une exigence qui ne renvoie à aucune ligne du registre des besoins est suspecte : soit le registre est incomplet, soit l'exigence est inutile. Dans le second cas, elle sort de l'EIR.

Ce test protège à la fois le maître d'ouvrage (qui ne paie pas pour des informations inutiles) et le titulaire (qui ne perd pas de temps à les produire).

# Schémas explicatifs

![De l'objectif à l'exigence vérifiable](schema:m04_entonnoir)

Le passage d'un objectif à une règle de contrôle se fait par réductions successives de l'ambiguïté : l'objectif (« exploiter efficacement ») devient une décision (« démarrer la maintenance dès la réception »), puis un besoin (« connaître les équipements maintenables »), puis une exigence aux dix attributs, enfin une règle contrôlable automatiquement (module 10).

# Exemple simple

> [Exemple pédagogique]

**Mauvaise exigence :** « Les portes doivent être renseignées. »

Problèmes : quelles portes ? renseignées de quoi ? par qui ? quand ? comment vérifier ?

**Exigence corrigée (EX-ARC-001) :**

| Attribut | Valeur |
| --- | --- |
| Identifiant | EX-ARC-001 |
| Objectif | Planifier les contrôles réglementaires des portes coupe-feu (registre D-02) |
| Responsable | Titulaire du lot menuiseries, via l'entreprise générale |
| Objet | Portes (IfcDoor, type DOOR) |
| Information | Degré de résistance au feu dans Pset_DoorCommon.FireRating |
| Format | IFC 4.3 |
| Niveau | LOIN-ARC-01 |
| Jalon | DOE |
| Contrôle | IDS-ARC-001 (fichier fourni dans 04_IDS) |
| Critère d'acceptation | 100 % des portes portent une valeur de la liste fermée (SANS, EI 30, EI 60, EI 120 — liste d'exemple à adapter au projet) |

Le fichier IDS correspondant a été testé sur deux maquettes : il accepte la maquette conforme et détecte la porte fautive de la maquette de test (voir 04_IDS/Rapports_Controle).

# Exemple professionnel

> [Exemple pédagogique] Dix mauvaises exigences relevées dans des cahiers des charges, et leur réécriture.

| N° | Exigence d'origine | Défaut principal | Réécriture (résumée) |
| --- | --- | --- | --- |
| 1 | « Maquette complète et cohérente » | Ni population, ni condition, ni seuil | EX-GEN-002 : aucun objet générique (IfcBuildingElementProxy) dans la livraison ; contrôle IDS ; seuil zéro |
| 2 | « LOD 400 pour tous les lots » | Échelle non définie, sans usage | Renvoi à la matrice LOIN par usage et jalon (module 6) |
| 3 | « Tous les paramètres renseignés » | Population et information non définies | Liste fermée de propriétés par classe IFC, issue du dictionnaire (module 8) |
| 4 | « Fournir le DOE numérique » | Contenu non défini | Liste des documents exigés par type d'équipement, liés aux objets, au jalon DOE, 100 % présents |
| 5 | « Utiliser Revit 2025 » | Impose un outil, pas un résultat | Livraison en IFC 4.3, contrôlée par IDS ; outil libre |
| 6 | « Classification Uniclass » | Table et niveau non précisés | Classification des systèmes en table Ss, au code le plus fin en usage, dans un champ distinct (module 7) |
| 7 | « Quantités exactes » | Méthode non définie | Quantités par article du BPU du marché, avec règle de mesure écrite et tolérance |
| 8 | « Respecter la norme ISO 19650 » | Aucune obligation précise | Citer les éditions et les processus appliqués, et les exigences qui en découlent |
| 9 | « Données GMAO » | Données et format non définis | EX-CVC-001 : quatre propriétés nommées, IFC et fichier tabulaire, 100 % des CTA |
| 10 | « Livrer à la fin du marché » | Jalon trop tardif | Livraisons par jalon, avant chaque décision, avec contrôle intermédiaire |

# Application sur un projet marocain

> [Exemple pédagogique] Cas A, fictif.

À partir du registre du siège administratif, la personne chargée de la démarche rédige les premières exigences. Extrait de la matrice :

| Id | Objectif (registre) | Responsable | Objet | Information | Format | Jalon | Contrôle | Critère |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| EX-ARC-001 | D-02 contrôles réglementaires | Entreprise générale | Portes | Degré coupe-feu | IFC | DOE | IDS-ARC-001 | 100 %, liste fermée |
| EX-STR-001 | D-01 coût d'objectif et métrés | BET structure puis entreprise | Poutres et poteaux béton | Fonction porteuse, classe de résistance | IFC | APD puis EXE | IDS-STR-001 | 100 % ; format « Cxx/yy » |
| EX-CVC-001 | D-03 maintenance | Entreprise CVC | CTA | Fabricant, référence, n° de série, date de mise en service | IFC + tableur | DOE | IDS-CVC-001 | 100 % |
| EX-GEN-001 | D-05 rapprochement BPU | Maîtrise d'œuvre | Murs | Code de classification contractuelle | IFC | DCE | IDS-GEN-001 | 100 % ; code conforme au format du système |
| EX-GEN-002 | Qualité générale | Tous | Tous objets | Pas d'objet générique | IFC | Toutes livraisons | IDS-GEN-001 | Zéro objet générique |

Remarque : la colonne « Code article BPU » n'est pas remplie ici. Conformément à la décision du maître d'ouvrage du cours, les codes BPU restent « à renseigner depuis le BPU du marché » et sont stockés dans un champ distinct de la classification (module 7).

# Procédure étape par étape

1. **Partir d'une ligne du registre** (D-xx) validée par le maître d'ouvrage.
2. **Décomposer** : une décision peut exiger plusieurs informations, portées par des titulaires différents ; créer une exigence par couple (titulaire, information).
3. **Attribuer l'identifiant** EX-DOM-NNN.
4. **Nommer l'objet** avec sa classe IFC (et son type prédéfini si utile) ; vérifier que la classe existe dans le schéma IFC 4.3.
5. **Nommer l'information** avec la propriété IFC normalisée si elle existe (module 8), sinon une propriété du maître d'ouvrage.
6. **Fixer le format et le jalon.**
7. **Écrire le critère d'acceptation** : population, condition, seuil, méthode.
8. **Choisir le moyen de contrôle** : IDS si l'exigence est automatisable, revue manuelle sinon.
9. **Appliquer le test d'utilité** et supprimer ce qui ne sert pas.
10. **Faire relire** la matrice par un tiers qui doit pouvoir dire, pour chaque ligne, comment il la contrôlerait.

# Tableau récapitulatif

| Bonne exigence | Mauvaise exigence |
| --- | --- |
| Identifiant unique EX-DOM-NNN | Pas d'identifiant, ou numéro de paragraphe |
| Rattachée à une décision du registre | Sans usage connu |
| Objet nommé par sa classe IFC | « Les éléments », « la maquette » |
| Information nommée (propriété) | « Les paramètres », « les données » |
| Format ouvert et jalon précis | Logiciel imposé, « à la fin » |
| Critère : population, condition, seuil, méthode | « Complet », « cohérent », « de qualité » |
| Contrôle automatisable si possible | Contrôle laissé à l'appréciation |

# Erreurs fréquentes

1. **Écrire une exigence par chapitre** au lieu d'une par couple titulaire-information.
2. **Confondre information et contenant** : « fournir la maquette CVC » n'est pas une information.
3. **Oublier le responsable** : une exigence sans titulaire désigné n'est livrée par personne.
4. **Un critère d'acceptation subjectif** : « satisfaisant », « suffisant ».
5. **Un seuil négocié après coup** au lieu d'être écrit à l'avance.
6. **Réutiliser un identifiant** supprimé pour une autre exigence.
7. **Inventer une propriété IFC** qui n'existe pas dans le schéma.
8. **Ne pas relier l'exigence au registre** : elle devient indéfendable en cas de contestation.

# Bonnes pratiques

1. Une exigence, un titulaire, une information, un critère.
2. Utiliser les propriétés IFC normalisées quand elles existent ; les vérifier dans la documentation IFC 4.3.
3. Écrire le critère d'acceptation avant de rédiger le reste : s'il est impossible à écrire, l'exigence est mal posée.
4. Prévoir des seuils progressifs par jalon, écrits dans l'EIR.
5. Préférer les listes fermées de valeurs aux textes libres.
6. Faire relire par quelqu'un qui devra contrôler.
7. Garder la matrice dans un tableur structuré, source unique des documents produits.
8. Tracer chaque exigence jusqu'à son contrôle.

# Exercice d'application

**Exercice 1 (45 minutes).** Réécrivez les trois exigences suivantes avec les dix attributs :

a) « Les équipements électriques devront être modélisés avec leurs caractéristiques. »
b) « Les locaux seront renseignés. »
c) « La structure sera livrée en LOD 350. »

**Exercice 2 (45 minutes).** À partir de votre registre du module 3, rédigez au moins six exigences complètes dans la matrice. Pour chacune, indiquez si elle est contrôlable par IDS.

# Corrigé détaillé

**a) Équipements électriques.** Exemple de réécriture : EX-ELE-002 ; objectif : maintenance des tableaux électriques (registre D-03) ; responsable : entreprise du lot électricité ; objet : tableaux électriques (IfcElectricDistributionBoard, type DISTRIBUTIONBOARD) ; information : courant assigné (Pset_ElectricalDeviceCommon.RatedCurrent), indice de protection (Pset_ElectricalDeviceCommon.IP_Code), fabricant (Pset_ManufacturerTypeInformation.Manufacturer) ; format IFC 4.3 ; jalon DOE ; contrôle IDS ; critère : 100 % des tableaux portent les trois propriétés, courant assigné de type IfcElectricCurrentMeasure. Les propriétés citées ont été vérifiées dans les gabarits de propriétés IFC 4.3 fournis avec IfcOpenShell.

**b) Locaux.** EX-ARC-010 ; objectif : vérifier la conformité des surfaces au programme (D-01) ; responsable : maîtrise d'œuvre ; objet : espaces (IfcSpace) ; information : nom du local, numéro (attribut Name), surface nette prévue (Pset_SpaceCommon.NetPlannedArea) ; format IFC + tableau ; jalon APD ; contrôle IDS (présence) + revue (écart au programme) ; critère : 100 % des espaces portent nom et surface ; écart au programme justifié pour chaque local au-delà de la tolérance fixée dans l'EIR.

**c) Structure LOD 350.** Le « LOD 350 » ne décrit pas un besoin. La réécriture renvoie aux usages (métrés, coordination, exécution) et à la matrice LOIN (module 6), puis fixe les exigences alphanumériques (EX-STR-001 : fonction porteuse, classe de résistance) avec leur contrôle IDS.

**Exercice 2.** Critères de notation sur 20 : identifiant conforme à la convention (2) ; rattachement au registre (3) ; objet en classe IFC existante (3) ; information nommée (3) ; jalon (2) ; critère avec population, condition, seuil et méthode (5) ; indication de contrôlabilité IDS justifiée (2).

# Questions d'auto-évaluation

1. Combien d'attributs compte une exigence dans la méthode du cours ? a) 5 ; b) 10 ; c) 15.
2. Un critère d'acceptation comporte : a) population, condition, seuil, méthode ; b) un logiciel et une version ; c) une date et un prix.
3. Que devient l'identifiant d'une exigence supprimée ? a) Il est réutilisé ; b) Il est conservé et marqué « supprimée ».
4. « Maquette complète » est : a) un critère mesurable ; b) une appréciation subjective.
5. Le test d'utilité pose la question : a) « Combien ça coûte ? » ; b) « Qui l'utilise, pour quelle décision ? ».
6. Un seuil de 80 % est acceptable : a) jamais ; b) pour une livraison intermédiaire, s'il est écrit dans l'EIR.
7. Pset_DoorCommon.FireRating est : a) une propriété IFC normalisée ; b) un paramètre Revit propriétaire.
8. Pourquoi nommer l'objet par sa classe IFC ? a) Pour permettre un contrôle automatique ; b) Pour faire joli.

**Réponses.** 1 b ; 2 a ; 3 b ; 4 b ; 5 b ; 6 b ; 7 a ; 8 a.

# Résumé du module

- Une exigence est une **obligation de livrer une information précise**, identifiée, mesurable et vérifiable.
- Elle se décrit par **dix attributs**, de l'identifiant au critère d'acceptation.
- La **convention d'identifiants** EX, LOIN, PR, IDS relie l'exigence à tous les documents qui en découlent.
- Le **critère d'acceptation** comporte une population, une condition, un seuil et une méthode.
- Le **test d'utilité** élimine les exigences sans décision ni utilisateur.

**Pièce à produire :** la matrice des exigences, au moins six lignes complètes, qui servira aux modules 5 à 10.

#! Références citées dans ce module

| Référence | Usage | Statut au 13/12/2026 |
| --- | --- | --- |
| ISO 19650-1:2018 et -2:2018 | Exigences et critères d'acceptation | En vigueur, révision en cours |
| ISO 16739-1:2024 (IFC 4.3) | Classes et propriétés citées | En vigueur |
| IDS 1.0 | Contrôle des exigences | Standard final buildingSMART |
