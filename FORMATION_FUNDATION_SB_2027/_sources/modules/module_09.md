---
titre: Rédiger concrètement un EIR
sous_titre: Les dix-huit chapitres d'un EIR cohérent avec les matrices des modules 3 à 8
version: "1.0 — production d'ensemble des modules 2 à 15"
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

# Prérequis

Modules 3 à 8 : registre des besoins, matrice des exigences, matrice des usages, matrice LOIN, table de classification, dictionnaire des propriétés.

# Explication théorique approfondie

## Un plan type, pas un plan normatif

L'ISO 19650-2 dit ce que les exigences d'échange d'information doivent couvrir ; elle n'impose pas de plan de document. Les guides publiés (par exemple le modèle d'EIR du ministère britannique de l'Éducation, version CF25 de janvier 2026) proposent chacun leur plan. Le cours retient dix-huit chapitres, regroupés en six passes de rédaction.

> [Norme] Le plan ci-dessous est un choix pédagogique. Il couvre les contenus que l'ISO 19650-2 attend des exigences d'échange d'information, mais ni son découpage ni sa numérotation ne sont normatifs.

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

## Les six passes de rédaction

1. **Cadre et objectifs (ch. 1 à 6)** : on dit pourquoi l'information est demandée et par qui.
2. **Exigences et LOIN (ch. 7 et 8)** : le cœur du document.
3. **Données (ch. 9 et 10)** : comment l'information est nommée et rangée.
4. **Échanges et CDE (ch. 11 à 13)** : comment et quand elle circule.
5. **Vérification et réception (ch. 14 à 16)** : comment elle est acceptée ou refusée.
6. **Exploitation et annexes (ch. 17 et 18)** : ce qu'elle devient après la réception.

## Le vocabulaire de l'obligation

Le cours reprend la convention des documents normatifs :

- **doit** : exigence contractuelle, vérifiée ;
- **devrait** : recommandation, non sanctionnée ;
- **peut** : possibilité laissée au titulaire.

> [Pratique] Un EIR qui écrit « le titulaire veillera à » ou « dans la mesure du possible » n'exige rien. Chaque « doit » renvoie à une exigence EX-xxx et à un contrôle.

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
6. Passe 4 : chapitres 11 à 13 avec le calendrier du marché.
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

# Erreurs fréquentes

1. Rédiger l'EIR avant les matrices.
2. Copier un EIR étranger sans l'adapter au projet.
3. Écrire des intentions (« veillera à ») au lieu d'exigences.
4. Citer « ISO 19650 » sans partie ni édition.
5. Contredire une annexe dans le corps du texte.
6. Oublier les usages non retenus.
7. Ne pas prévoir qui contrôle, ni en combien de temps.

# Bonnes pratiques

1. L'EIR assemble les matrices ; il ne crée pas d'information.
2. Un « doit » = une exigence = un contrôle.
3. Annexes en tableur, versionnées, citées par identifiant.
4. Dater les références normatives.
5. Relire avec la grille d'audit.
6. Faire valider par le service des marchés avant publication.

# Exercice d'application

Voici un extrait d'EIR. Auditez-le avec la grille et proposez une réécriture.

« Le titulaire devra fournir une maquette BIM conforme à la norme ISO 19650, au niveau LOD 400, en format natif et IFC. Les équipements devront comporter toutes les informations utiles à la maintenance. La maquette sera vérifiée par le maître d'ouvrage. Les codes de classification Uniclass seront utilisés, par exemple EF_20_20 pour les poutres. »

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

Barème sur 20 : défauts relevés (8), corrections justes (8), réécriture vérifiable (4).

# Questions d'auto-évaluation

1. L'ISO 19650-2 impose-t-elle un plan d'EIR en dix-huit chapitres ? a) Oui ; b) Non.
2. Quelle est la source du chapitre 7 ?
3. Que signifie « doit » dans l'EIR ?
4. Pourquoi lister les usages non retenus ?
5. Quel document rend l'EIR contractuel dans un marché public ?

**Réponses.** 1 b ; 2 la matrice des exigences ; 3 une exigence contractuelle vérifiée ; 4 pour éviter malentendus et surcoûts ; 5 le CPS, par un renvoi explicite (module 13).

# Résumé du module

- Le plan en **dix-huit chapitres** est un choix du cours, rédigé en **six passes**.
- L'EIR **assemble les matrices** des modules 3 à 8 : il n'invente aucune information.
- Chaque « doit » correspond à une **exigence identifiée** et à un **contrôle**.
- La **grille d'audit** en quatorze points sert à relire tout EIR, le sien comme celui d'un autre.

**Pièce à produire :** l'EIR complet du projet de l'apprenant.

#! Références citées dans ce module

| Référence | Usage | Statut au 13/12/2026 |
| --- | --- | --- |
| ISO 19650-2:2018 | Contenu attendu des exigences | En vigueur, révision en cours |
| ISO/DIS 19650-1 | État « soumis » du CDE | Projet de norme, pour information |
| DfE EIR CF25 (janvier 2026) | Exemple de plan publié | Document public britannique |
| ISO 7817-1:2024, IFC 4.3, IDS 1.0 | Références des chapitres 8, 11 et 14 | En vigueur |
