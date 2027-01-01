---
titre: Rédiger concrètement un EIR
sous_titre: Les dix-huit chapitres d'un EIR cohérent avec les matrices des modules 3 à 8
version: "1.1 — six questions, exemple public réel, repères communs, sécurité, réponse attendue du candidat"
fichier: Module_09_Rediger_EIR.docx
---

#! Fiche du module

| Rubrique | Contenu |
| --- | --- |
| Bloc | D. Rédiger |
| Durée | 8 heures |
| Niveau | Intermédiaire |
| Pièce du dossier de l'apprenant | EIR complet du projet |
| Modèle associé | 02_TEMPLATES/Modele_EIR.docx (étape 7) |

# Objectifs pédagogiques

1. Connaître le plan type en dix-huit chapitres proposé par le cours et la raison d'être de chaque chapitre.
2. Rédiger chaque chapitre à partir des matrices produites aux modules 3 à 8, sans ressaisie ni contradiction.
3. Distinguer, dans la rédaction, ce qui est exigé (« doit »), recommandé (« devrait ») et informatif.
4. Auditer un EIR existant et en relever les défauts.
5. Assembler l'EIR et ses annexes en un ensemble versionné.
6. Vérifier qu'un EIR répond à six questions simples, et le comparer à un EIR public réel.
7. Écrire les règles de repère commun, de CDE et de sécurité.
8. Dire au candidat quelle réponse est attendue, pour pouvoir comparer les offres.

# Prérequis

Modules 3 à 8 : registre des besoins, matrice des exigences, matrice des usages, matrice LOIN, table de classification, dictionnaire des propriétés.

# Explication théorique approfondie

## Un plan type, pas un plan normatif

L'ISO 19650-2 dit ce que les exigences d'échange d'information doivent couvrir ; elle n'impose pas de plan de document. Les maîtres d'ouvrage qui publient leur EIR, comme le ministère britannique de l'Éducation en janvier 2026, ont chacun leur plan. Le cours retient dix-huit chapitres, regroupés en six passes de rédaction.

> [Norme] Le plan ci-dessous est un choix pédagogique. Il couvre les contenus que l'ISO 19650-2 attend des exigences d'échange d'information, mais ni son découpage ni sa numérotation ne sont normatifs.

> [Exemple pédagogique] **Adapter le plan à un petit marché.** Pour remplacer les portes coupe-feu d'un étage, dix-huit chapitres de plusieurs pages seraient absurdes. On garde les mêmes questions, sur trois pages : objectif (planifier les contrôles), exigence EX-ARC-001, format, jalon, contrôle, acceptation. Les chapitres sans objet portent la mention « sans objet pour ce marché », afin que personne ne croie à un oubli.

## Le principe de rédaction : l'EIR assemble, il n'invente pas

Un EIR bien construit **ne crée aucune information nouvelle** : il assemble les décisions prises dans les matrices. Chaque chapitre a une source :

| Ch. | Titre | Source principale |
| --- | --- | --- |
| 1 | Objet, périmètre et statut du document | Marché |
| 2 | Présentation du projet et du maître d'ouvrage | Programme |
| 3 | Objectifs du maître d'ouvrage | Registre des besoins (module 3) |
| 4 | Usages BIM retenus | Matrice des usages (module 5) |
| 5 | Acteurs, rôles et responsabilités | Organigramme du projet (module 2) |
| 6 | Références normatives et documents applicables | Référentiel des sources |
| 7 | Exigences d'information | Matrice des exigences (module 4) |
| 8 | Niveau d'information nécessaire | Matrice LOIN (module 6) |
| 9 | Classification et identification | Table de classification (module 7) |
| 10 | Dictionnaire des propriétés | Dictionnaire (module 8) |
| 11 | Formats et standards d'échange | Usages + politique du MOA |
| 12 | Environnement commun de données, nommage, états | Processus ISO 19650 (module 2) |
| 13 | Jalons et plan de livraison | Calendrier du marché |
| 14 | Méthode de vérification | IDS et revues (modules 10 et 11) |
| 15 | Critères d'acceptation et non-conformités | Contrat (module 13) |
| 16 | Réception et DOE numérique | Usage 10 |
| 17 | Exploitation, GMAO et modèle d'information de l'actif | Usages 11 à 13 |
| 18 | Annexes | Matrices, dictionnaire, IDS, gabarits |

> [Exemple pédagogique] **Une phrase d'EIR et ses sources (cas A).** « Au DOE, 100 % des CTA portent fabricant, référence, numéro de série et date de mise en service. » Le DOE vient du registre (D-03), les CTA et les quatre informations viennent de la matrice des exigences (EX-CVC-001), le nom exact des propriétés vient du dictionnaire, et le 100 % vient du critère d'acceptation. Si, en rédigeant, vous avez envie d'ajouter « et le niveau sonore », arrêtez-vous : il n'est dans aucune matrice. Retournez voir l'exploitant avant de l'écrire.

## Les six passes de rédaction

1. **Cadre et objectifs (ch. 1 à 6)** : on dit pourquoi l'information est demandée et par qui.
2. **Exigences et LOIN (ch. 7 et 8)** : le cœur du document.
3. **Données (ch. 9 et 10)** : comment l'information est nommée et rangée.
4. **Échanges et CDE (ch. 11 à 13)** : comment et quand elle circule.
5. **Vérification et réception (ch. 14 à 16)** : comment elle est acceptée ou refusée.
6. **Exploitation et annexes (ch. 17 et 18)** : ce qu'elle devient après la réception.

> [Exemple pédagogique] **Le calendrier d'une rédaction (cas B, durées fictives).** Passe 1, une demi-journée avec le chef de projet. Passe 2, deux jours, car les sept exigences des équipements sont relues par la maintenance. Passe 3, une journée avec le service informatique, pour le format des identifiants. Passe 4, une journée, dont la moitié sur les accès au CDE. Passe 5, une journée avec le service des marchés. Passe 6, une demi-journée pour numéroter les annexes. L'essentiel du temps va aux exigences et aux accès, pas à la mise en page.

## Les six questions auxquelles un EIR répond

Avant de relire chapitre par chapitre, vérifiez que l'ensemble répond à six questions. Un EIR clair se reconnaît à ceci : deux candidats qui le lisent séparément comprennent la même chose.

![Un EIR répond à six questions](schema:m09_questions)

| Question | Chapitres | Signe d'une réponse insuffisante |
| --- | --- | --- |
| Pourquoi cette information est-elle demandée ? | 3 et 4 | Aucun objectif cité dans les exigences |
| Quelle information ? | 7, 9 et 10 | « Toutes les informations utiles » |
| Avec quelle précision ? | 8 | Un LOD global |
| Sous quelle forme et par quel circuit ? | 11 et 12 | « Un format ouvert », sans version |
| Quand ? | 13 | « À la fin du marché » |
| Comment sera-t-elle acceptée ? | 14 à 16 | « Sera vérifiée par le maître d'ouvrage » |

La question « pourquoi » manque le plus souvent. C'est pourtant elle qui permet au titulaire de proposer mieux que ce qui est demandé.

> [Exemple pédagogique] **Les six réponses pour les groupes électrogènes du CHU.**

| Question | Réponse dans l'EIR |
| --- | --- |
| Pourquoi ? | Assurer la continuité électrique et planifier l'entretien (D-04) |
| Quoi ? | Puissance maximale, fabricant, numéro de série, identifiant d'actif |
| Quelle précision ? | Volume 3D simple ; valeurs relevées sur l'appareil posé |
| Quelle forme, quel circuit ? | IFC 4.3, déposé dans le CDE par le lot électricité, autorisé par l'entreprise générale |
| Quand ? | À la réception |
| Comment l'accepter ? | IDS-CHU-ELE-001, 100 % des groupes |

## Trois volets, trois relecteurs

Le contenu d'un EIR peut aussi se lire en trois volets. Ce découpage ne change pas le plan en dix-huit chapitres ; il sert à répartir la relecture.

| Volet | Ce qu'il contient | Chapitres | Relecteur conseillé |
| --- | --- | --- | --- |
| Gestion | Rôles, circuit du CDE, nommage, normes du projet, coordination | 5, 6, 12 | Chef de projet du maître d'ouvrage |
| Commercial | Livrables, jalons, points de décision, critères, sécurité | 1, 13 à 16 | Service des marchés |
| Technique | Formats, versions, niveau d'information, propriétés | 7 à 11, 17 | Référent BIM et exploitant |

> [Pratique] Découpage en trois volets adapté de Abanda, Balu, Adukpo et Akintola, « Decoding ISO 19650 Through Process Modelling », Buildings, 2025, 15(3), 431, licence CC BY 4.0. Modifications : traduit, simplifié, rattaché aux chapitres du cours ; la colonne des relecteurs est un ajout.

> [Exemple pédagogique] **Ce que chaque relecteur a trouvé au cas A.** Le chef de projet : « Le chapitre 5 ne dit pas qui accepte les livraisons en août. » Le service des marchés : « Le délai de correction du chapitre 15 contredit le CPS. » L'exploitant : « Il manque le format de nos identifiants au chapitre 9. » Trois erreurs différentes, qu'un relecteur unique aurait eu peu de chances de voir toutes.

## Le vocabulaire de l'obligation

Le cours reprend la convention des documents normatifs :

- **doit** : exigence contractuelle, vérifiée ;
- **devrait** : recommandation, non sanctionnée ;
- **peut** : possibilité laissée au titulaire.

> [Pratique] Un EIR qui écrit « le titulaire veillera à » ou « dans la mesure du possible » n'exige rien. Chaque « doit » renvoie à une exigence EX-xxx et à un contrôle.

> [Exemple pédagogique] **Trois verbes sur le même sujet (cas B).** « Le titulaire **doit** livrer le numéro de série de chaque transformateur à la réception » : son absence entraîne un refus. « Le titulaire **devrait** livrer une première version un mois avant » : c'est conseillé, son absence n'est pas une faute. « Le titulaire **peut** ajouter des photos de la plaque » : c'est accepté, jamais réclamé.

## Ce que chaque chapitre doit contenir

**Ch. 1 — Objet, périmètre et statut.** Ce que couvre l'EIR (phases, lots), sa version, sa place dans le marché (renvoi au module 13). Question au MOA : l'EIR est-il une pièce contractuelle ou une annexe informative ?

**Ch. 2 — Projet et maître d'ouvrage.** Description courte, localisation, principales contraintes. Erreur fréquente : recopier le programme entier.

**Ch. 3 — Objectifs.** Les décisions du registre (D-xx), reformulées. Chaque objectif sera cité par au moins une exigence.

**Ch. 4 — Usages.** Les usages retenus, avec les usages explicitement non retenus et pourquoi. Dire ce qui n'est pas demandé évite les malentendus et les surcoûts.

**Ch. 5 — Acteurs.** Le maître d'ouvrage et son représentant, l'assistant à maîtrise d'ouvrage s'il existe, la partie désignée principale, les équipes de production ; la personne qui accepte les livraisons.

**Ch. 6 — Références.** Les normes et documents applicables, **avec leur édition**. Au 13/12/2026 : ISO 19650-1:2018 et -2:2018 en vigueur (révision en cours), IFC 4.3 (ISO 16739-1:2024), IDS 1.0. Ne citer que ce qui est réellement appliqué.

**Ch. 7 — Exigences.** La matrice des exigences, ou un renvoi à l'annexe. Chaque exigence avec ses dix attributs (module 4).

**Ch. 8 — LOIN.** Le principe (ISO 7817-1:2024) et la matrice LOIN en annexe. Interdire explicitement de remplacer le LOIN par un « LOD » global.

**Ch. 9 — Classification.** Système, table et version ; mécanisme IFC ; séparation des quatre champs ; format des identifiants d'actifs.

**Ch. 10 — Dictionnaire.** Règle « standard d'abord », nom des jeux propres au MOA, renvoi au dictionnaire en annexe.

**Ch. 11 — Formats.** IFC 4.3 (ou IFC 4 si les logiciels des titulaires l'imposent, à décider), BCF pour les anomalies, PDF pour les documents, tableur pour les données tabulaires. Préciser les vues d'export si nécessaire.

**Ch. 12 — CDE.** Plateforme fournie par qui, états (en cours, partagé, publié, archivé), règles de nommage, métadonnées obligatoires. À noter : le projet de révision ISO/DIS 19650-1 ajoute un état « soumis » ; l'EIR doit dire quelle convention il applique.

**Ch. 13 — Jalons.** Liste des livraisons, dates ou événements déclencheurs, contenu attendu à chaque jalon.

**Ch. 14 — Vérification.** Ce qui est contrôlé automatiquement (IDS), ce qui est revu manuellement, par qui, avec quel outil, dans quel délai.

**Ch. 15 — Acceptation.** Seuils (100 %, zéro objet générique...), traitement des non-conformités, délai de correction, conséquences contractuelles (à valider juridiquement, module 13).

**Ch. 16 — Réception.** Contenu du DOE numérique, liens objets-documents, conditions de la réception de l'information.

**Ch. 17 — Exploitation.** Données transmises à la GMAO, format d'import, modèle d'information de l'actif (AIM), mise à jour après réception.

**Ch. 18 — Annexes.** Matrices, dictionnaire, table de classification, fichiers IDS, gabarits ; chacune versionnée.

> [Exemple pédagogique] **Cinq chapitres écrits en une ou deux phrases (cas A).**

| Chapitre | Texte possible |
| --- | --- |
| 4. Usages | « La planification 4D n'est pas demandée : le terrain est libre et les travaux se font en une phase. » |
| 9. Classification | « Les systèmes sont classés selon Uniclass 2015, par une référence de classification IFC. Le code d'article du BPU est porté par une propriété séparée. » |
| 11. Formats | « Les modèles sont livrés en IFC 4.3, schéma IFC4X3_ADD2. Le format natif est remis en complément, sans valeur de référence. » |
| 13. Jalons | « Livraison DOE : quatre semaines avant la date prévue pour la réception. » |
| 15. Acceptation | « Toute exigence marquée 100 % est refusée dès le premier écart. Le titulaire dispose de dix jours ouvrés pour livrer une nouvelle révision. » |

Les durées sont des exemples ; elles se fixent avec le service des marchés.

## Exiger un résultat, pas un logiciel

Le chapitre 11 décrit ce que l'échange doit permettre. Il ne choisit pas l'outil du titulaire. Cinq points à écrire :

- le format contractuel de chaque type de livrable, **avec sa version** ;
- le fichier natif, seulement si un usage le justifie (reprise des études par un autre titulaire, par exemple), en plus du format ouvert ;
- les logiciels et versions que le candidat compte utiliser, à déclarer dans son BEP ;
- l'interdiction de changer de version en cours de marché sans prévenir ni tester ;
- un **essai d'échange** pendant la mobilisation, avant la première livraison : un petit modèle, tous les logiciels, et un contrôle IDS.

> [Pratique] Citer une marque dans un marché public peut aussi poser une question de concurrence. À voir avec le service des marchés.

Pour les données d'exploitation, attention aux anciens modèles d'EIR qui demandent « COBie selon la BS 1192-4 ». Cette norme britannique a été retirée en 2022. COBie reste utilisé, mais l'EIR doit alors définir lui-même les feuilles et les colonnes attendues (module 16).

## Un repère commun pour tous les modèles

Des modèles justes mais décalés de quelques mètres, ou tournés, font perdre des semaines. L'EIR fixe le repère au chapitre 11, et le BEP dit comment chacun l'applique.

![Deux repères reliés par une position et un angle](schema:m09_reperes)

| À fixer | Ce que l'on écrit |
| --- | --- |
| Système de coordonnées | Système projeté et altitude de référence, donnés par le géomètre |
| Point connu sur le terrain | Une borne ou un angle de parcelle, avec ses coordonnées |
| Origine du projet | Un croisement d'axes du bâtiment, décrit par rapport au point connu |
| Orientation | L'angle entre le nord géographique et le nord du projet |
| Unités et tolérance | Unité de longueur, écart admis entre deux modèles superposés |
| Fichier de référence | Son nom et la personne qui en répond ; les autres modèles en reprennent les coordonnées |

Le contrôle est simple et se fait dès le premier échange : superposer les modèles, puis vérifier deux points connus, éloignés l'un de l'autre. Un seul point ne suffit pas, car il ne montre pas une erreur d'angle.

> [Exemple pédagogique] **Ce que deux points révèlent (cas B, valeurs fictives).** On superpose le modèle du génie civil et celui de la charpente. Au portique P1, près de l'origine, l'écart est de 2 mm. Au dernier portique, 80 m plus loin, il est de 1,40 m. Un écart qui grandit avec la distance signale une rotation : ici, environ un degré entre les deux modèles. Si l'on n'avait vérifié que P1, les massifs du bout du poste auraient été coulés à côté de la charpente.

## Le chapitre 12 : ce qu'il faut décider avant d'ouvrir le CDE

| Sujet | Questions à trancher |
| --- | --- |
| Solution | Qui la fournit, qui la paie, où les données sont-elles hébergées ? |
| Nommage | Quels champs, dans quel ordre, avec quel séparateur ? |
| Métadonnées | Quels codes de révision, d'état et de classification ? |
| Passages d'état | Qui contrôle, qui autorise, qui accepte, en combien de jours ? |
| Droits | Quels rôles, quels accès, qui les ferme quand une personne part ? |
| Archive | Combien de temps est-elle conservée, et dans quel format est-elle remise à la fin ? |
| Continuité | Comment le titulaire suivant reprend-il les informations publiées ? |

Ces choix se font avant le démarrage. Les fixer ensuite oblige à renommer et à reclasser des centaines de fichiers.

> [Exemple pédagogique] **Les sept réponses du cas A.**

| Sujet | Décision |
| --- | --- |
| Solution | Fournie par le maître d'ouvrage ; hébergement validé par son service informatique |
| Nommage | Projet, émetteur, zone, niveau, type, discipline, numéro, séparés par un tiret |
| Métadonnées | Révision, état et classification obligatoires au dépôt |
| Passages d'état | Le lot contrôle, l'entreprise générale autorise, le maître d'ouvrage accepte en 5 jours ouvrés |
| Droits | Accès par lot ; fermeture le jour du départ, demandée par le chef de projet |
| Archive | Remise en formats ouverts avec le tableau des métadonnées ; durée à fixer avec le service des marchés |
| Continuité | Le mainteneur reçoit un accès en lecture aux fichiers publiés |

## La sécurité dans l'EIR

L'évaluation de sensibilité (module 2) donne un résultat qui s'écrit dans l'EIR, même quand il est négatif : « aucune information sensible identifiée, évaluation du [date] ». Quand il y en a, l'EIR indique les informations concernées, les personnes autorisées, les règles de diffusion et la personne à prévenir en cas d'incident. La liste détaillée des points sensibles, elle, ne se met pas dans un document distribué à tous les candidats : elle est remise séparément, selon les règles du maître d'ouvrage.

> [Exemple pédagogique] **Deux paragraphes possibles.** Cas A : « Évaluation du [date] : les plans du local serveur et du contrôle d'accès sont réservés à trois personnes nommées. Le reste du projet est accessible aux intervenants du marché. » Cas B : « Certaines informations du poste sont sensibles. Leur liste est remise au titulaire après signature d'un engagement de confidentialité. » La seconde rédaction prévient sans dire quoi : publier la liste des points sensibles reviendrait à les désigner.

## Dire au candidat ce que l'on attend de sa réponse

Deux offres ne se comparent que si elles suivent le même plan. L'EIR, ou le règlement de la consultation, demande donc un BEP de réponse structuré. Un plan utilisable en quatre blocs :

| Bloc | Contenu attendu | Ce que le maître d'ouvrage y cherche |
| --- | --- | --- |
| Projet et équipe | Compréhension du projet, organisation, rôles, personnes proposées et remplaçants | L'équipe a-t-elle compris la demande ? |
| Stratégie de livraison | Répartition des responsabilités, découpage et assemblage des modèles, risques de livraison | Qui assemble, et que se passe-t-il en cas de retard ? |
| Standard d'information | Nommage proposé, écarts demandés par rapport à l'EIR, sécurité | Les écarts sont-ils annoncés ou cachés ? |
| Méthodes et contrôle | Production, coordination, autocontrôle, logiciels et versions | Les livraisons seront-elles vérifiées avant d'arriver ? |

> [Pratique] Plan adapté de la figure 6 du même article (Abanda et al., 2025, CC BY 4.0), traduit, regroupé et complété par la colonne de droite. Un candidat qui signale une exigence difficile à tenir rend service : il vaut mieux le savoir avant la signature.

> [Exemple pédagogique] **Deux BEP pour le cas B.** Le candidat 1 écrit : « Nous respecterons toutes les exigences de l'EIR. » Le candidat 2 écrit : « EX-ELE-001 : notre responsable électricité relèvera les plaques à la mise en service. Écart demandé : le couplage exact figurera dans une propriété à part, car la liste IFC ne contient pas notre valeur. » Le premier ne dit rien. Le second a lu l'EIR, nomme un responsable et annonce une vraie difficulté, que l'on peut régler avant la signature.

## Un EIR public réel, pour comparer

Le ministère britannique de l'Éducation publie l'EIR de ses marchés de construction. Il a été relu pour ce cours le 1er janvier 2027. Quelques choix instructifs :

| Sujet | Ce que fait ce maître d'ouvrage | Ce que l'on peut en retenir |
| --- | --- | --- |
| Formats | IFC2x3 ou IFC4, avec la version exacte du schéma ; PDF, avec index au-delà de 50 pages ; XLSX ; formats natifs selon le plan de livraison | La version est toujours écrite |
| Acceptation | Quatre références : niveau d'information nécessaire, standard d'information, méthodes de production, usage des ressources partagées | Le candidat sait par rapport à quoi il sera jugé |
| Réponse du candidat | BEP de réponse, résumé des capacités, plan de mobilisation, registre des risques de livraison | Les pièces attendues sont nommées |
| Jalons | Une livraison 3 semaines avant la fin des travaux, une autre 4 semaines avant la fin de la période de garantie | Les dates sont liées à un événement, pas à un jour fixe |
| Sécurité | Un tri de sensibilité, dont le résultat est consigné dans le standard du projet | La question est posée à chaque projet |

Ces choix répondent aux besoins de ce ministère. Ils ne se copient pas dans un marché marocain ou français.

> [Pratique] Source : Department for Education, « Exchange Information Requirements », ER-DFE-XX-XX-T-X-0001, C01, janvier 2026, © Crown copyright 2026. Contient des informations du secteur public sous Open Government Licence v3.0. Contenu choisi, résumé et traduit pour ce cours.

> [Exemple pédagogique] **Transposer l'idée, pas le texte.** Le ministère lie ses livraisons à un événement. Pour le cas A, on reprend l'idée avec ses propres jalons : « Livraison 1 : quatre semaines avant la réception. Livraison 2 : mise à jour après la levée des réserves. » Le délai vient du calendrier du cas A, pas du document britannique.

# Schémas explicatifs

![Rédiger un EIR : six passes successives](schema:m09_redaction)

# Exemple simple

> [Exemple pédagogique] Rédaction du chapitre 14 pour une école.

« 14.1 Le maître d'ouvrage vérifie chaque livraison IFC à l'aide des fichiers IDS fournis en annexe 18.4. 14.2 Le contrôle est réalisé dans un délai de cinq jours ouvrés à compter du dépôt dans l'état « partagé » du CDE. 14.3 Le rapport de contrôle est transmis au titulaire au format BCF et en PDF. 14.4 Les exigences non couvertes par un IDS (cohérence géométrique, lisibilité des plans) font l'objet d'une revue par l'assistant à maîtrise d'ouvrage, consignée dans le même rapport. »

Chaque phrase dit qui, quoi, quand, comment : c'est vérifiable.

# Exemple professionnel

> [Exemple pédagogique] Extraits du chapitre 7 et du chapitre 15 de l'EIR du cas B (poste source générique).

**7.3 Transformateurs de puissance.** « Pour chaque transformateur, le titulaire du lot électricité doit livrer, au jalon Réception, un objet IfcTransformer de type VOLTAGE portant les propriétés PR-ELE-001-01 à PR-ELE-001-07 du dictionnaire (annexe 18.2). Cette exigence (EX-ELE-001) est contrôlée par le fichier IDS-ELE-001 (annexe 18.4). Critère : 100 % des transformateurs conformes. »

**15.2 Non-conformités.** « Toute non-conformité détectée par un contrôle IDS fait l'objet d'une anomalie BCF rattachée à l'objet concerné. Le titulaire dispose de dix jours ouvrés pour livrer une version corrigée. La livraison n'est acceptée que lorsque toutes les exigences de seuil 100 % sont satisfaites. Les conséquences contractuelles d'un refus sont fixées par le CPS. » (Durées : exemple pédagogique.)

# Application sur un projet marocain

> [Exemple pédagogique]

Pour un maître d'ouvrage public marocain, trois points demandent une attention particulière :

1. **La langue.** L'EIR est rédigé en français, langue des pièces du marché. Les noms IFC restent en anglais, exactement comme dans le schéma ; le dictionnaire donne le nom français à côté.
2. **Le lien avec le CPS.** L'EIR est une annexe ; c'est le CPS qui doit le rendre contractuel par un renvoi explicite (module 13). Rédiger l'EIR sans ce renvoi le prive d'effet.
3. **Le BPU.** Le chapitre 9 prévoit le rapprochement objets-articles, mais les codes restent « à renseigner depuis le BPU du marché ».

# Procédure étape par étape

1. Rassembler les six matrices validées (modules 3 à 8).
2. Ouvrir le modèle d'EIR en dix-huit chapitres.
3. Passe 1 : rédiger les chapitres 1 à 6.
4. Passe 2 : importer la matrice des exigences et la matrice LOIN (ch. 7 et 8, annexes).
5. Passe 3 : chapitres 9 et 10 à partir de la table de classification et du dictionnaire.
6. Passe 4 : chapitres 11 à 13 avec le calendrier du marché ; fixer le repère commun, les règles du CDE et le résultat de l'évaluation de sensibilité.
7. Passe 5 : chapitres 14 à 16, avec les fichiers IDS (module 10).
8. Passe 6 : chapitres 17 et 18 ; versionner chaque annexe.
9. Relire avec la grille d'audit ci-dessous.
10. Faire valider par le maître d'ouvrage et par le service des marchés.

# Tableau récapitulatif

Grille d'audit d'un EIR (utilisée dans l'exercice) :

| N° | Point de contrôle | Oui / Non |
| --- | --- | --- |
| 1 | Chaque objectif du ch. 3 est servi par au moins une exigence | |
| 2 | Chaque exigence a un identifiant, un responsable, un jalon, un contrôle, un critère | |
| 3 | Aucun « LOD » global ne remplace le LOIN | |
| 4 | Normes citées avec leur édition | |
| 5 | Classification : système, table et version précisés | |
| 6 | Quatre champs séparés (classe IFC, classification, BPU, identifiant d'actif) | |
| 7 | Propriétés existantes ou documentées dans le dictionnaire | |
| 8 | Formats ouverts pour les livrables contractuels | |
| 9 | États du CDE et nommage définis | |
| 10 | Méthode de vérification et délais | |
| 11 | Seuils d'acceptation et traitement des non-conformités | |
| 12 | Contenu du DOE numérique et données GMAO | |
| 13 | Annexes versionnées | |
| 14 | Renvoi contractuel prévu dans le CPS | |
| 15 | Repère commun : coordonnées, origine, orientation, unités, fichier de référence | |
| 16 | CDE : passages d'état, droits, archive et reprise en fin de marché | |
| 17 | Évaluation de sensibilité faite et datée, même si elle est négative | |
| 18 | Contenu attendu de la réponse du candidat (BEP de réponse) | |

# Erreurs fréquentes

1. Rédiger l'EIR avant les matrices.
2. Copier un EIR étranger sans l'adapter au projet.
3. Écrire des intentions (« veillera à ») au lieu d'exigences.
4. Citer « ISO 19650 » sans partie ni édition.
5. Contredire une annexe dans le corps du texte.
6. Oublier les usages non retenus.
7. Ne pas prévoir qui contrôle, ni en combien de temps.
8. Oublier le repère commun : les modèles sont justes, mais ne se superposent pas.
9. Définir un sigle de deux façons, ou ne pas le définir : beaucoup de désaccords viennent d'un mot compris différemment.
10. Publier la liste des points sensibles dans un EIR diffusé à tous les candidats.

# Bonnes pratiques

1. L'EIR assemble les matrices ; il ne crée pas d'information.
2. Un « doit » = une exigence = un contrôle.
3. Annexes en tableur, versionnées, citées par identifiant.
4. Dater les références normatives.
5. Relire avec la grille d'audit.
6. Faire valider par le service des marchés avant publication.
7. Faire relire l'EIR par deux personnes qui ne se concertent pas : ce qu'elles comprennent différemment est à réécrire.
8. Prévoir un essai d'échange avant la première livraison.
9. Demander à tous les candidats le même plan de réponse.

# Exercice d'application

**Exercice 1 — Auditer.** Voici un extrait d'EIR. Auditez-le avec la grille et proposez une réécriture.

« Le titulaire devra fournir une maquette BIM conforme à la norme ISO 19650, au niveau LOD 400, en format natif et IFC. Les équipements devront comporter toutes les informations utiles à la maintenance. La maquette sera vérifiée par le maître d'ouvrage. Les codes de classification Uniclass seront utilisés, par exemple EF_20_20 pour les poutres. »

**Exercice 2 — Écrire le repère commun (30 minutes).** Situation fictive : un siège administratif, trois bureaux d'études, un relevé de géomètre disponible. Rédigez l'article « Repère commun » du chapitre 11 et le contrôle à faire au premier échange. Ne donnez aucune coordonnée inventée : indiquez « à renseigner d'après le relevé du géomètre ».

**Exercice 3 — Comparer (45 minutes).** Prenez l'EIR public cité dans ce module, ou l'EIR d'un de vos projets. Répondez aux six questions et notez, pour chacune, l'endroit du document où se trouve la réponse.

# Corrigé détaillé

| Point de la grille | Constat | Correction |
| --- | --- | --- |
| 2 | Aucune exigence identifiée, ni responsable, ni jalon | Créer EX-CVC-001 (données de maintenance des CTA) avec ses dix attributs |
| 3 | « LOD 400 » global | Renvoyer à la matrice LOIN (annexe), par objet, usage et jalon |
| 4 | « ISO 19650 » sans partie ni édition | ISO 19650-1:2018 et ISO 19650-2:2018 |
| 7 | « Toutes les informations utiles » | Lister les propriétés : Manufacturer, ModelReference, SerialNumber, InstallationDate |
| 8 | Format natif exigé sans motif | IFC 4.3 contractuel ; natif éventuellement en information, à justifier |
| 5 | Code EF_20_20 non en usage | Ss_20_20_75_70 (vérifié le 13/12/2026), table Systems v1.44 |
| 10 | « Sera vérifiée » : ni comment, ni quand | Contrôle IDS-CVC-001, délai, rapport BCF |
| 11 | Aucun critère d'acceptation | 100 % des CTA conformes |

**Réécriture proposée (exemple pédagogique).** « Le titulaire du lot CVC doit livrer, au jalon DOE, un fichier IFC 4.3 dans lequel chaque centrale de traitement d'air (IfcUnitaryEquipment, AIRHANDLER) porte les propriétés PR-CVC-001-01 à 04 (annexe 18.2). Exigence EX-CVC-001, contrôlée par IDS-CVC-001 dans un délai de cinq jours ouvrés ; critère : 100 % des CTA conformes. Les poutres en béton armé sont classées Ss_20_20_75_70 (Uniclass 2015, table Systems v1.44). »

**Exercice 2 — Réponse possible (exemple pédagogique).** « 11.6 Le relevé du géomètre, fichier [nom], fait foi pour les coordonnées et l'altitude. Système projeté et altitude de référence : à renseigner d'après le relevé. 11.7 L'origine du projet est le croisement des axes A et 1. Ses coordonnées et l'angle avec le nord géographique sont indiqués en annexe. 11.8 Tous les modèles sont livrés en mètres, dans ce repère. La maîtrise d'œuvre tient le fichier de référence. 11.9 Au premier échange, la maîtrise d'œuvre superpose les modèles et vérifie deux croisements d'axes éloignés. Un écart supérieur à la tolérance [à fixer] entraîne le renvoi du modèle. » Points attendus : une source unique, un responsable, un angle, deux points de contrôle, aucune valeur inventée.

**Exercice 3.** La réponse est bonne si chaque question renvoie à un endroit précis du document. Une question sans réponse n'est pas un échec de l'exercice : c'est le défaut à signaler.

Barème de l'exercice 1 sur 20 : défauts relevés (8), corrections justes (8), réécriture vérifiable (4).

# Questions d'auto-évaluation

1. L'ISO 19650-2 impose-t-elle un plan d'EIR en dix-huit chapitres ? a) Oui ; b) Non.
2. Quelle est la source du chapitre 7 ?
3. Que signifie « doit » dans l'EIR ?
4. Pourquoi lister les usages non retenus ?
5. Quel document rend l'EIR contractuel dans un marché public ?
6. Pourquoi vérifier deux points, et non un seul, quand on superpose deux modèles ?
7. Faut-il écrire le résultat de l'évaluation de sensibilité s'il est négatif ?
8. Pourquoi imposer le même plan de réponse à tous les candidats ?

**Réponses.** 1 b ; 2 la matrice des exigences ; 3 une exigence contractuelle vérifiée ; 4 pour éviter malentendus et surcoûts ; 5 le CPS, par un renvoi explicite (module 13) ; 6 un seul point ne montre pas une erreur d'angle ; 7 oui, avec sa date, pour prouver que la question a été posée ; 8 pour comparer les offres point par point.

# Résumé du module

- Le plan en **dix-huit chapitres** est un choix du cours, rédigé en **six passes**.
- L'EIR **assemble les matrices** des modules 3 à 8 : il n'invente aucune information.
- Un EIR complet répond à **six questions** : pourquoi, quoi, avec quelle précision, sous quelle forme, quand, et comment l'accepter.
- Il fixe aussi le **repère commun**, les règles du **CDE**, la **sécurité** et le **plan de réponse** du candidat.
- Chaque « doit » correspond à une **exigence identifiée** et à un **contrôle**.
- La **grille d'audit** en dix-huit points sert à relire tout EIR, le sien comme celui d'un autre.

**Pièce à produire :** l'EIR complet du projet de l'apprenant.

#! Références citées dans ce module

| Référence | Usage | Statut au 13/12/2026 |
| --- | --- | --- |
| ISO 19650-2:2018 | Contenu attendu des exigences | En vigueur, révision en cours |
| ISO/DIS 19650-1 | État « soumis » du CDE | Projet de norme, pour information |
| EIR du Department for Education (janvier 2026) | Exemple public réel | Relu le 01/01/2027 ; Open Government Licence v3.0 |
| Abanda et al., Buildings, 2025 | Trois volets de l'EIR, plan du BEP de réponse | Article, CC BY 4.0 |
| BS 1192-4:2014 | COBie dans les anciens EIR | Retirée en 2022 |
| ISO 19650-5:2020 | Évaluation de sensibilité | En vigueur, confirmée en 2025 |
| ISO 7817-1:2024, IFC 4.3, IDS 1.0 | Références des chapitres 8, 11 et 14 | En vigueur |
