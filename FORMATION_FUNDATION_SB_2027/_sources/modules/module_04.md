---
titre: Transformer les objectifs en exigences d'information
sous_titre: Écrire des exigences identifiées, mesurables et vérifiables
version: "1.1 — fil complet OIR à EIR, choix du contenant, passage d'état du contrôle"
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
7. Suivre une exigence depuis un objectif de l'organisation, et la remonter.
8. Choisir le contenant adapté à chaque information, sans tout faire passer par l'IFC.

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

> [Exemple pédagogique] **Souhait, méthode ou exigence ?** Trois phrases sur les pompes du cas A.

| Phrase | Nature | Pourquoi |
| --- | --- | --- |
| « Les pompes devraient être bien documentées. » | Souhait | Rien n'est nommé, rien ne se compte |
| « Les pompes seront saisies dans Revit avec une famille hébergée. » | Méthode | Elle dit comment travailler, pas ce qui est livré |
| « EX-PLB-001 : au DOE, 100 % des pompes portent fabricant et numéro de série. » | Exigence | Identifiée, mesurable, vérifiable |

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

> [Exemple pédagogique] **Remonter d'une anomalie à une décision (cas B).** Le rapport signale : « TR2, AssetIdentifier, valeur TR2 refusée ». On lit le nom de la règle : IDS-ELE-001. Elle contrôle EX-ELE-001, décrite par LOIN-ELE-01 et PR-ELE-001-07, et l'exigence renvoie à D-B03, « créer les actifs en GMAO sans ressaisie ». En cinq étapes, le titulaire comprend que son écart n'est pas une question de forme : avec ce code, la fiche ne sera pas créée.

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

> [Exemple pédagogique] **Le test appliqué à cinq demandes du cas A.**

| Demande | Qui l'utilise, pour quelle décision ? | Verdict |
| --- | --- | --- |
| Degré coupe-feu des portes | Service patrimoine, contrôles réglementaires (D-02) | On garde |
| Numéro de série des CTA | Exploitant, maintenance (D-03) | On garde |
| Couleur des portes de bureau | Personne au registre | On retire |
| Poids des chemins de câbles | Le BET l'utilise dans son calcul, pas le maître d'ouvrage | On retire de l'EIR |
| Surface des locaux | Direction de projet, comparaison au programme (D-04) | On garde |

## Suivre le fil, de l'organisation au marché

Le test d'utilité se fait en remontant la cascade du module 2. L'exemple ci-dessous suit un seul objectif jusqu'à une règle de contrôle.

> [Exemple pédagogique] Situation fictive : un office gère 60 immeubles avec ascenseurs et reçoit trop de plaintes pour pannes.

![Un objectif, quatre niveaux d'exigences](schema:m04_fil)

| Niveau | Ce qui est écrit | Décision servie |
| --- | --- | --- |
| OIR | Connaître chaque année, pour tout le parc, l'âge et le taux de panne des ascenseurs | Répartir le budget de rénovation |
| PIR | Comparer, avant la consultation, deux solutions d'ascenseur sur le coût et l'entretien | Choisir la solution du nouvel immeuble |
| AIR | Disposer pour chaque appareil de l'identifiant d'actif, du fabricant, du numéro de série, de la mise en service et de la fin de garantie | Lancer la maintenance et suivre les pannes |
| EIR (EX-GEN-010) | Le titulaire livre ces cinq données au jalon DOE, pour 100 % des ascenseurs | Accepter ou refuser la livraison |

En lisant de bas en haut, chaque ligne justifie la précédente. Si une exigence ne remonte à rien, posez la question avant de la supprimer : il manque peut-être une ligne au registre.

Plus on descend, plus l'écriture devient précise. Un OIR peut rester général. Une exigence d'EIR doit pouvoir être contrôlée : si personne ne sait comment la vérifier, elle n'est pas finie.

## Choisir le bon contenant

Exiger des formats ouverts est une bonne règle. Exiger que **toutes** les informations passent par l'IFC est une erreur : un budget, un contrat ou un procès-verbal signé n'ont pas leur place dans un modèle. Le format se choisit selon la nature de l'information et l'outil de celui qui la reçoit.

| Nature de l'information | Contenant adapté | Exemple |
| --- | --- | --- |
| Objets de l'ouvrage et leurs données | IFC, avec sa version | Portes, locaux, équipements et leurs propriétés |
| Règles à contrôler sur ces objets | IDS | « Chaque porte coupe-feu porte son degré » |
| Anomalies et demandes sur ces objets | BCF | Gaine qui traverse une poutre |
| Données d'équipement à importer | Tableur structuré, COBie (module 16) | Fabricant, numéro de série, garantie |
| Document à lire, à signer ou à prouver | PDF | Procès-verbal d'essai, notice, avis technique |
| Suivi financier, planning | Tableur ou format de l'outil métier | Situation de travaux |

Une même exigence peut avoir deux contenants : la donnée dans l'IFC et la preuve en PDF. Il faut alors dire lequel fait foi en cas d'écart (module 13) et comment le document est relié à l'objet.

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
9. **Tout demander en IFC**, y compris les contrats, les budgets et les documents signés.
10. **Demander « un format ouvert »** sans dire lequel, ni sa version.

# Bonnes pratiques

1. Une exigence, un titulaire, une information, un critère.
2. Utiliser les propriétés IFC normalisées quand elles existent ; les vérifier dans la documentation IFC 4.3.
3. Écrire le critère d'acceptation avant de rédiger le reste : s'il est impossible à écrire, l'exigence est mal posée.
4. Prévoir des seuils progressifs par jalon, écrits dans l'EIR.
5. Préférer les listes fermées de valeurs aux textes libres.
6. Faire relire par quelqu'un qui devra contrôler.
7. Garder la matrice dans un tableur structuré, source unique des documents produits.
8. Tracer chaque exigence jusqu'à son contrôle.
9. Remonter chaque exigence jusqu'à l'OIR ou au besoin du projet, au moins une fois, avec le maître d'ouvrage.
10. Écrire, pour chaque information, le contenant et celui qui fait foi s'il y en a deux.

# Exercice d'application

**Exercice 1 (45 minutes).** Réécrivez les trois exigences suivantes avec les dix attributs :

a) « Les équipements électriques devront être modélisés avec leurs caractéristiques. »
b) « Les locaux seront renseignés. »
c) « La structure sera livrée en LOD 350. »

**Exercice 2 (45 minutes).** À partir de votre registre du module 3, rédigez au moins six exigences complètes dans la matrice. Pour chacune, indiquez si elle est contrôlable par IDS.

**Exercice 3 (20 minutes).** Pour chacune des informations suivantes, indiquez le contenant adapté et justifiez : a) débit nominal d'une pompe ; b) procès-verbal d'essai de cette pompe ; c) montant de la situation de travaux n° 4 ; d) conflit entre une canalisation et un voile ; e) règle « chaque pompe porte un numéro de série ».

# Corrigé détaillé

**a) Équipements électriques.** Exemple de réécriture : EX-ELE-002 ; objectif : maintenance des tableaux électriques (registre D-03) ; responsable : entreprise du lot électricité ; objet : tableaux électriques (IfcElectricDistributionBoard, type DISTRIBUTIONBOARD) ; information : courant assigné (Pset_ElectricalDeviceCommon.RatedCurrent), indice de protection (Pset_ElectricalDeviceCommon.IP_Code), fabricant (Pset_ManufacturerTypeInformation.Manufacturer) ; format IFC 4.3 ; jalon DOE ; contrôle IDS ; critère : 100 % des tableaux portent les trois propriétés, courant assigné de type IfcElectricCurrentMeasure. Les propriétés citées ont été vérifiées dans les gabarits de propriétés IFC 4.3 fournis avec IfcOpenShell.

**b) Locaux.** EX-ARC-010 ; objectif : vérifier la conformité des surfaces au programme (D-01) ; responsable : maîtrise d'œuvre ; objet : espaces (IfcSpace) ; information : nom du local, numéro (attribut Name), surface nette prévue (Pset_SpaceCommon.NetPlannedArea) ; format IFC + tableau ; jalon APD ; contrôle IDS (présence) + revue (écart au programme) ; critère : 100 % des espaces portent nom et surface ; écart au programme justifié pour chaque local au-delà de la tolérance fixée dans l'EIR.

**c) Structure LOD 350.** Le « LOD 350 » ne décrit pas un besoin. La réécriture renvoie aux usages (métrés, coordination, exécution) et à la matrice LOIN (module 6), puis fixe les exigences alphanumériques (EX-STR-001 : fonction porteuse, classe de résistance) avec leur contrôle IDS.

**Exercice 2.** Critères de notation sur 20 : identifiant conforme à la convention (2) ; rattachement au registre (3) ; objet en classe IFC existante (3) ; information nommée (3) ; jalon (2) ; critère avec population, condition, seuil et méthode (5) ; indication de contrôlabilité IDS justifiée (2).

**Exercice 3.** a) IFC, propriété de l'objet, et tableur si la GMAO l'importe ; b) PDF, relié à l'objet par une référence ou un identifiant ; c) tableur ou outil de suivi financier, pas l'IFC ; d) BCF, avec les deux objets et un point de vue ; e) IDS. Une réponse « tout en IFC » est incorrecte pour b, c, d et e.

# Questions d'auto-évaluation

1. Combien d'attributs compte une exigence dans la méthode du cours ? a) 5 ; b) 10 ; c) 15.
2. Un critère d'acceptation comporte : a) population, condition, seuil, méthode ; b) un logiciel et une version ; c) une date et un prix.
3. Que devient l'identifiant d'une exigence supprimée ? a) Il est réutilisé ; b) Il est conservé et marqué « supprimée ».
4. « Maquette complète » est : a) un critère mesurable ; b) une appréciation subjective.
5. Le test d'utilité pose la question : a) « Combien ça coûte ? » ; b) « Qui l'utilise, pour quelle décision ? ».
6. Un seuil de 80 % est acceptable : a) jamais ; b) pour une livraison intermédiaire, s'il est écrit dans l'EIR.
7. Pset_DoorCommon.FireRating est : a) une propriété IFC normalisée ; b) un paramètre Revit propriétaire.
8. Pourquoi nommer l'objet par sa classe IFC ? a) Pour permettre un contrôle automatique ; b) Pour faire joli.
9. Une situation de travaux doit-elle être livrée en IFC ? a) Oui, tout doit être en IFC ; b) Non, dans un tableur ou l'outil financier.
10. Une exigence que l'on ne peut rattacher à aucun besoin est : a) à garder par sécurité ; b) à questionner, puis à supprimer si rien ne la justifie.

**Réponses.** 1 b ; 2 a ; 3 b ; 4 b ; 5 b ; 6 b ; 7 a ; 8 a ; 9 b ; 10 b.

# Résumé du module

- Une exigence est une **obligation de livrer une information précise**, identifiée, mesurable et vérifiable.
- Elle se décrit par **dix attributs**, de l'identifiant au critère d'acceptation.
- La **convention d'identifiants** EX, LOIN, PR, IDS relie l'exigence à tous les documents qui en découlent.
- Le **critère d'acceptation** comporte une population, une condition, un seuil et une méthode.
- Le **test d'utilité** élimine les exigences sans décision ni utilisateur ; on le fait en **remontant** de l'EIR à l'OIR.
- Le **contenant** suit la nature de l'information : IFC pour les objets, BCF pour les anomalies, tableur ou PDF pour le reste.

**Pièce à produire :** la matrice des exigences, au moins six lignes complètes, qui servira aux modules 5 à 10.

#! Références citées dans ce module

| Référence | Usage | Statut au 13/12/2026 |
| --- | --- | --- |
| ISO 19650-1:2018 et -2:2018 | Exigences et critères d'acceptation | En vigueur, révision en cours |
| ISO 16739-1:2024 (IFC 4.3) | Classes et propriétés citées | En vigueur |
| IDS 1.0 | Contrôle des exigences | Standard final buildingSMART |
