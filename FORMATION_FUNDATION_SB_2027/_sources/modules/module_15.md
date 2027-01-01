---
titre: Projet final et évaluation
sous_titre: Produire seul les dix livrables d'un EIR et valider ses compétences
version: "1.1 — banque de questions corrigée et attendus mis à jour"
fichier: Module_15_Projet_final_Evaluation.docx
---

#! Fiche du module

| Rubrique | Contenu |
| --- | --- |
| Bloc | F. Contractualiser et appliquer |
| Durée | 6 heures en séance + projet personnel |
| Niveau | Avancé |
| Pièce du dossier de l'apprenant | Les dix livrables du projet final |
| Fichiers associés | 05_EVALUATION (sujets, grilles et corrigés, étape 8) |

# Objectifs pédagogiques

1. Mobiliser toute la méthode du cours sur un projet nouveau, sans guidage.
2. Produire les dix livrables d'un EIR cohérents entre eux.
3. Démontrer la maîtrise théorique (examen écrit) et pratique (IDS et contrôle).
4. S'auto-évaluer avec les grilles du cours.

# Prérequis

Modules 1 à 14.

# Explication théorique approfondie

## Le parcours d'évaluation

L'évaluation suit une progression en six temps :

1. **Exercice guidé** : reprise d'un cas du cours avec indications.
2. **Exercice intermédiaire** : adaptation d'un cas à un contexte nouveau, avec quelques indications.
3. **Exercice avancé** : un ouvrage nouveau, sans indication, sur un périmètre réduit.
4. **Projet final autonome** : un projet complet choisi par l'apprenant ou imposé.
5. **Examen théorique** : questions de connaissances et d'analyse.
6. **Examen pratique** : écrire, valider et tester des IDS ; lire un rapport et décider.

> [Exemple pédagogique] **Le même sujet, qui grandit : les ascenseurs.** Exercice guidé : ajouter au cas A l'exigence sur les ascenseurs, avec la classe IFC fournie. Exercice intermédiaire : l'adapter au CHU, où la profondeur utile de cabine compte pour le brancardage. Exercice avancé : trouver seul les équipements critiques d'une station de pompage. Examen pratique : on vous remet un IFC où un ascenseur n'a pas d'identifiant, et vous décidez d'accepter ou de refuser, par écrit.

## Les dix livrables du projet final

| N° | Livrable | Module source |
| --- | --- | --- |
| L1 | Registre des besoins du maître d'ouvrage, avec les besoins seulement représentés | 3 |
| L2 | Matrice des exigences | 4 |
| L3 | Matrice des usages BIM | 5 |
| L4 | Matrice LOIN | 6 |
| L5 | Table de classification (quatre champs séparés) | 7 |
| L6 | Dictionnaire des propriétés | 8 |
| L7 | EIR complet en dix-huit chapitres, avec repère commun, règles du CDE et évaluation de sensibilité | 9 |
| L8 | Fichiers IDS validés et testés, avec IFC conforme et fautif | 10 |
| L9 | Protocole de contrôle, rapport de conformité et registre des livraisons | 11 |
| L10 | Clauses contractuelles de renvoi (à valider juridiquement) | 13 |

> [Exemple pédagogique] **Un fil minimal à travers les dix livrables (ascenseurs du CHU).** L1 : décision D-05. L2 : EX-ASC-101. L3 : usages 11 et 12. L4 : volume simple, quatre données, notice. L5 : Ss_80_50_60_26 et format CHU-ASC-NNN. L6 : PR-ASC-101-01 à 04. L7 : chapitres 7, 8 et 13 à 15. L8 : la spécification, un IFC conforme et un IFC fautif. L9 : rapport et décision. L10 : clause de renvoi et de droits d'usage. Commencez votre projet par un fil complet comme celui-ci, avant d'élargir.

## Les règles du projet final

Les règles de fiabilité du cours s'appliquent à l'apprenant :

- aucune propriété IFC inventée : chacune est vérifiée dans le schéma IFC 4.3 ;
- aucun code de classification cité sans vérification datée sur la source officielle ;
- aucun code BPU inventé : « à renseigner depuis le BPU du marché » ;
- classification, code BPU et identifiant d'actif dans des champs distincts ;
- valeurs techniques marquées « exemple » si elles ne sont pas validées ;
- aucun IDS livré sans validation XSD ni test sur un IFC conforme et un IFC fautif ;
- aucune clause normative citée sans source.

# Schémas explicatifs

![Le parcours d'évaluation](schema:m15_parcours)

# Exemple simple

> [Exemple pédagogique] Exercice guidé (2 heures).

Reprendre le cas A et ajouter l'exigence « les ascenseurs portent fabricant, numéro de série et identifiant d'actif ». Produire : la ligne de la matrice des exigences, la ligne LOIN, trois lignes de dictionnaire, la spécification IDS, et un test sur un IFC fautif. Indications fournies : classe IFC IfcTransportElement, type prédéfini ELEVATOR (vérifiés dans le schéma IFC 4.3) ; propriétés à chercher dans les jeux Pset_ManufacturerTypeInformation, Pset_ManufacturerOccurrence et Pset_ConstructionOccurence.

# Exemple professionnel

> [Exemple pédagogique] Sujets des exercices et du projet final.

**Exercice intermédiaire (4 heures).** Adapter le cas B à un poste de distribution MT/BT en milieu urbain : revoir le registre (trois décisions), les usages, cinq exigences, et écrire deux IDS.

**Exercice avancé (6 heures).** Une station de pompage d'eau potable : registre, usages, dix exigences, LOIN, dictionnaire et trois IDS validés et testés.

**Projet final (environ 30 heures de travail personnel).** Au choix : un établissement scolaire, un centre de santé, un poste source, une station de traitement, ou un projet réel de l'apprenant (rendu anonyme). Les dix livrables sont exigés.

**Grille d'évaluation du projet final (sur 100 points).**

| Critère | Points | Ce qui est attendu |
| --- | --- | --- |
| Registre des besoins (L1) | 8 | Décisions réelles, utilisateurs, jalons ; validées |
| Matrice des exigences (L2) | 12 | Dix attributs par exigence ; traçabilité vers L1 |
| Usages (L3) | 6 | Usages justifiés par des décisions ; usages exclus expliqués |
| LOIN (L4) | 10 | Trois composantes ; objet, usage, jalon, acteur |
| Classification (L5) | 8 | Codes vérifiés et datés ; quatre champs séparés |
| Dictionnaire (L6) | 10 | Propriétés existantes ; types exacts ; valeurs admises |
| EIR (L7) | 16 | Dix-huit chapitres cohérents avec les matrices ; « doit » vérifiables ; grille d'audit du module 9 remplie, points 15 à 18 compris |
| IDS (L8) | 16 | Validés XSD ; testés conforme et fautif ; résultats joints |
| Contrôle (L9) | 8 | Protocole ; rapport opposable ; décision |
| Contrat (L10) | 6 | Renvoi versionné ; sujets couverts ; validation juridique signalée |
| **Total** | **100** | Seuil de réussite proposé : 60, avec au moins la moitié des points en L2, L7 et L8 |

**Pénalités (règles de fiabilité).** Propriété inventée : −5 par occurrence. Code de classification non vérifié : −3. Code BPU inventé : −5. IDS non validé présenté comme fonctionnel : −10. (Barème proposé, à ajuster par le formateur.)

**Examen théorique (1 h 30, sur 100).** Trente questions à choix multiples (30 points), cinq questions courtes (30 points), une étude de cas : auditer un extrait d'EIR avec la grille du module 9, ou le sujet proposé ci-dessous (40 points).

**Examen pratique (2 heures, sur 100).** À partir d'une exigence écrite : rédiger l'IDS (30), le valider contre le XSD (15), le tester sur deux IFC fournis (25), rédiger les anomalies et la décision (30).

## Banque de questions pour l'examen théorique

Seize questions d'entraînement, avec leur réponse. Elles portent sur les points ajoutés en version 1.1 des modules ; les questions d'auto-évaluation de chaque module complètent la banque.

| N° | Module | Question | Réponse attendue |
| --- | --- | --- | --- |
| 1 | 1 | Un promoteur construit pour vendre. Est-il partie désignante ? | Oui : il commande l'information et l'accepte, même s'il n'exploitera pas |
| 2 | 1 | Pourquoi relever un indicateur avant le premier projet ? | Sans valeur de départ, aucun gain ne peut être démontré |
| 3 | 2 | Qui autorise une livraison, et qui l'accepte ? | La partie désignée principale autorise, la partie désignante accepte |
| 4 | 2 | Une erreur mineure est trouvée dans un fichier publié. Que faire ? | Créer une nouvelle révision à l'état en cours et refaire le circuit |
| 5 | 2 | Comment calcule-t-on la date de livraison ? | À rebours depuis la décision, en réservant examen, autorisation et coordination |
| 6 | 2 | Redondance et sauvegarde : quelle différence ? | La redondance évite l'arrêt du service ; la sauvegarde permet de revenir en arrière |
| 7 | 3 | L'exploitant n'est pas encore choisi. Que fait-on ? | On interroge un exploitant comparable, on nomme un porte-parole, on exige un noyau commun |
| 8 | 3 | Capacité ou maturité : avoir livré une fois un IFC contrôlé ? | Capacité |
| 9 | 4 | Un procès-verbal signé doit-il passer par l'IFC ? | Non : PDF relié à l'objet |
| 10 | 6 | Un titulaire propose « LOD 300 ». Que répondre ? | Demander la traduction en géométrie, données et documents, par usage et jalon |
| 11 | 7 | Où mettre la révision d'un fichier ? | Dans la métadonnée du CDE, pas dans le nom |
| 12 | 9 | Quelles sont les six questions d'un EIR ? | Pourquoi, quoi, quelle précision, quelle forme, quand, comment accepter |
| 13 | 9 | Pourquoi deux points de contrôle pour superposer des modèles ? | Un seul point ne montre pas une erreur d'angle |
| 14 | 11 | Qui clôt une anomalie ? | Une autre personne que celle qui a corrigé |
| 15 | 13 | Pourquoi une clause de répercussion ? | Le sous-traitant n'a de contrat qu'avec le titulaire |
| 16 | 13 | Quelle question poser avant de choisir un CDE hébergé à l'étranger ? | Les données du projet sont-elles sensibles au sens de la loi n° 05-20 ? |

**Sujet d'étude de cas (40 points).** Le candidat reçoit une matrice RACI, un extrait de MIDP et un extrait d'EIR qui contiennent chacun deux défauts. Il les relève, les explique et propose une correction. Notation : six défauts relevés (12), explications (12), corrections applicables (16). Le formateur construit les extraits à partir des exercices des modules 2 et 9, en changeant les valeurs.

# Application sur un projet marocain

> [Exemple pédagogique]

Le projet final est de préférence situé au Maroc et place l'apprenant dans le rôle du maître d'ouvrage ou de son assistant. Il doit montrer qu'il sait :

- partir des décisions réelles du maître d'ouvrage public ou de l'exploitant ;
- rédiger en français, avec des noms IFC exacts ;
- prévoir le rapprochement avec le BPU sans inventer de code ;
- situer l'EIR dans le CPS et signaler les points à valider juridiquement (décret n° 2-22-431, CCAG-T, CPS) ;
- poser la question de la sensibilité des informations et de l'hébergement du CDE (loi n° 05-20), sans conclure à la place du service juridique.

# Procédure étape par étape

1. Choisir le projet et le faire valider par le formateur.
2. Réaliser L1 à L3 ; point d'étape avec le formateur.
3. Réaliser L4 à L6 ; vérifier propriétés et codes, dater les vérifications.
4. Rédiger L7.
5. Écrire L8 : IDS, IFC conforme et fautif, validation, tests.
6. Rédiger L9 et L10.
7. Relire avec la grille du module 9 et la grille ci-dessus.
8. Remettre le dossier ; soutenance de 20 minutes.

# Tableau récapitulatif

| Épreuve | Durée | Note | Poids proposé dans la note finale |
| --- | --- | --- | --- |
| Exercices guidé, intermédiaire, avancé | 12 h | Formative | 0 % (non noté) |
| Projet final | ≈ 30 h | /100 | 50 % |
| Examen théorique | 1 h 30 | /100 | 20 % |
| Examen pratique | 2 h | /100 | 30 % |

# Erreurs fréquentes

1. Commencer par l'EIR avant les matrices.
2. Recopier les cas du cours sans adaptation.
3. Présenter un IDS non testé comme fonctionnel.
4. Citer des codes ou des propriétés de mémoire.
5. Oublier le fil des identifiants entre livrables.
6. Négliger la soutenance : savoir justifier chaque choix compte autant que le document.
7. Affirmer une conformité juridique au lieu de la signaler « à valider ».
8. Rendre un planning de livraison qui ne porte pas toutes les exigences.

# Bonnes pratiques

1. Suivre l'ordre des livrables L1 à L10.
2. Dater chaque vérification de source.
3. Garder un journal des choix et de leurs raisons.
4. Tester tôt les IDS, pas la veille de la remise.
5. Se relire avec les grilles avant de remettre.

# Exercice d'application

Auto-évaluez votre exercice avancé (station de pompage) avec la grille sur 100 points, en justifiant chaque note par un élément de votre dossier.

# Corrigé détaillé

**Méthode de correction attendue (exemple pédagogique).**

1. Pour chaque critère, citer la pièce qui le justifie : « L2, exigence EX-PMP-001 : dix attributs renseignés ».
2. Vérifier les pénalités : relire le dictionnaire et cocher chaque propriété dans le schéma IFC 4.3 ; relire la table de classification et vérifier la date de chaque code.
3. Vérifier L8 : joindre la sortie de la validation XSD et les deux rapports de test.
4. Calculer le total et identifier les deux critères les plus faibles : ce sont les priorités de révision.

Exemple d'auto-évaluation commentée : « Dictionnaire 7/10 : propriétés existantes et typées, mais valeurs admises absentes pour trois propriétés. IDS 10/16 : validés et testés sur conforme, mais le fichier fautif ne teste pas la propriété de débit. »

# Questions d'auto-évaluation

1. Combien de livrables comporte le projet final ?
2. Quelle pénalité pour un IDS non validé présenté comme fonctionnel ?
3. Quelles trois pièces concentrent au moins la moitié des points exigés pour réussir ?
4. Que doit contenir le livrable L8 ?
5. Pourquoi une soutenance ?
6. Un candidat écrit « le CDE est conforme à la loi ». Que lui demander ?

**Réponses.** 1 dix ; 2 −10 points ; 3 L2, L7 et L8 ; 4 IDS validés, IFC conforme et fautif, résultats des tests ; 5 pour vérifier que l'apprenant sait justifier ses choix ; 6 qui l'a validé, et sur quel fondement : ce n'est pas à lui de conclure.

# Résumé du module

- L'évaluation suit un **parcours** : exercices guidé, intermédiaire, avancé, projet final, examens théorique et pratique.
- Le projet final exige **dix livrables** cohérents, du registre aux clauses contractuelles.
- Les **règles de fiabilité** du cours s'appliquent à l'apprenant et sont sanctionnées.
- Une **banque de seize questions corrigées** prépare l'examen théorique.
- Les grilles sur 100 points servent à la fois à l'évaluation et à l'auto-évaluation.

**Pièce à produire :** les dix livrables du projet final.

#! Références citées dans ce module

| Référence | Usage | Statut au 13/12/2026 |
| --- | --- | --- |
| Ensemble des références des modules 1 à 14 | Projet final | Voir Bibliographie_et_sources.docx |
| IDS 1.0 et IFC 4.3 | Examen pratique | En vigueur |
