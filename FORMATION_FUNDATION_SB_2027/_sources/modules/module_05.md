---
titre: Construire la matrice des usages BIM
sous_titre: Choisir les usages utiles et en déduire informations, livrables, formats, jalons et contrôles
version: "1.1 — priorités, ordre de travail et capacité à utiliser"
fichier: Module_05_Usages_BIM.docx
---

#! Fiche du module

| Rubrique | Contenu |
| --- | --- |
| Bloc | B. Définir les besoins |
| Durée | 4 heures |
| Niveau | Intermédiaire |
| Pièce du dossier de l'apprenant | Matrice des usages BIM du projet |
| Modèle associé | 02_TEMPLATES/Matrice_Usages_BIM.xlsx (étape 7) |

# Objectifs pédagogiques

1. Définir ce qu'est un usage BIM et le distinguer d'un livrable.
2. Décrire les treize usages du cours par sept questions : objectif, acteurs, informations, livrables, formats, jalons, contrôles.
3. Sélectionner les usages utiles à un projet à partir du registre des besoins.
4. Estimer ce qu'un usage coûte aux titulaires, et donc s'il vaut la peine d'être exigé.
5. Construire la matrice des usages et la relier à la matrice des exigences.
6. Classer les usages par priorité et vérifier que chacun a un utilisateur capable de s'en servir.

# Prérequis

Modules 3 et 4 : registre des besoins et matrice des exigences.

# Explication théorique approfondie

## Qu'est-ce qu'un usage BIM ?

Un usage BIM est **une manière d'utiliser l'information pour atteindre un objectif** : estimer un coût, coordonner des réseaux, planifier un chantier, exploiter un bâtiment. L'usage fait le lien entre la décision du maître d'ouvrage (module 3) et l'information exigée (module 4).

L'ISO 19650 ne fournit pas de liste d'usages. Les listes utilisées dans la profession proviennent de guides nationaux et de publications universitaires ; chacune a ses intitulés. Ce cours retient treize usages couramment rencontrés, définis pour les besoins de la formation.

> [Norme] L'ISO 19650 parle d'objectifs et de finalités de l'information, pas d'« usages BIM » énumérés. La liste ci-dessous est une liste de travail du cours, sans valeur normative.

> [Exemple pédagogique] **L'usage fait le pont (cas B).** Décision : vérifier les métrés de génie civil avant d'arrêter le budget (D-B02). Usage : quantification. Information : type et volume des massifs de fondation. Sans l'usage au milieu, on demande « une maquette des fondations » et l'on reçoit de belles semelles, sans règle de mesure.

## Pourquoi sélectionner, et non tout exiger

Chaque usage a un coût : compétences, temps de modélisation, contrôles. Exiger la planification 4D sur un petit bâtiment sans enjeu de phasage, c'est payer pour une information que personne n'utilisera. La sélection se fait en remontant au registre : un usage est retenu s'il sert au moins une décision du maître d'ouvrage.

> [Exemple pédagogique] **La 4D au cas A et au CHU.** Le siège administratif se construit sur un terrain libre, en une seule phase : la 4D n'éclaire aucune décision, elle sort. Le CHU agrandit un bâtiment qui continue à recevoir des patients : il faut choisir l'ordre des coupures de circulation, et la 4D peut aider. Le même usage est inutile dans un cas et utile dans l'autre. (Le phasage du CHU est imaginé pour cet exemple.)

## Les sept questions d'un usage

Chaque usage est décrit par les mêmes sept questions. Elles deviennent les colonnes de la matrice.

- **Objectif** : quelle décision ou quelle action l'usage permet-il ?
- **Acteurs** : qui produit, qui utilise ?
- **Informations nécessaires** : quelles données, sur quels objets ?
- **Livrables** : quels contenants (modèles, tableaux, rapports) ?
- **Formats** : IFC, BCF, tableur, PDF ?
- **Jalons** : à quelles phases ?
- **Contrôles** : comment vérifier que l'usage a bien été servi ?

> [Exemple pédagogique] **Les sept réponses pour la coordination du poste source (cas B, usage 4).**

| Question | Réponse |
| --- | --- |
| Objectif | Décider que les massifs peuvent être coulés (D-B01) |
| Acteurs | Produisent : génie civil, charpente, électricité. Utilise : maîtrise d'œuvre |
| Informations | Position et dimensions des massifs, des portiques et des équipements |
| Livrables | Trois modèles et un compte rendu de coordination |
| Formats | IFC et BCF |
| Jalons | APD, puis EXE avant le premier coulage |
| Contrôles | Superposition sur deux points connus ; aucun conflit ouvert entre ancrages et massifs |

## Les treize usages du cours

1. **Conception architecturale** : représenter et valider le parti, les surfaces et les fonctions.
2. **Études structurelles** : transmettre la géométrie et les caractéristiques des éléments porteurs ; le calcul se fait dans les logiciels de calcul, pas dans l'IFC.
3. **Études techniques MEP** : concevoir et dimensionner les réseaux électricité, CVC, plomberie.
4. **Coordination multidisciplinaire** : assembler les modèles de chaque discipline pour en vérifier la cohérence.
5. **Détection des conflits** : repérer automatiquement les interférences géométriques entre disciplines.
6. **Quantification et métrés** : extraire des quantités rattachées à des articles.
7. **Planification 4D** : relier les objets au planning pour simuler le phasage.
8. **Estimation des coûts 5D** : relier quantités et prix pour estimer et suivre les coûts.
9. **Construction et suivi de chantier** : suivre l'avancement et les réserves sur les objets.
10. **DOE numérique** : livrer l'ouvrage exécuté avec ses documents liés.
11. **Exploitation et maintenance** : alimenter les outils d'exploitation.
12. **Gestion patrimoniale et GMAO** : intégrer les actifs dans le système de gestion du patrimoine.
13. **Digital Twin (jumeau numérique)** : relier l'AIM à des données de fonctionnement en temps réel. Usage avancé, à n'exiger que si l'exploitant dispose des capteurs et de la plateforme.

> [Exemple pédagogique] **Une situation concrète par usage.**

| Usage | Exemple de question à laquelle il répond |
| --- | --- |
| 1. Conception architecturale | Les bureaux du cas A atteignent-ils la surface du programme ? |
| 2. Études structurelles | Quelle classe de béton le BET a-t-il prévue pour les poteaux ? |
| 3. Études techniques | Les gaines passent-elles dans le faux plafond du 2e étage ? |
| 4. Coordination | Les portiques du poste tombent-ils au droit des massifs ? |
| 5. Détection des conflits | Quelles gaines traversent une poutre ? |
| 6. Quantification | Combien de portes coupe-feu, par degré ? |
| 7. Planification 4D | Dans quel ordre fermer les circulations du CHU ? |
| 8. Estimation 5D | Que coûte le passage d'une charpente béton à une charpente métallique ? |
| 9. Suivi de chantier | Quels massifs sont coulés au 15 du mois ? |
| 10. DOE numérique | Où est le procès-verbal de la porte P02 ? |
| 11. Exploitation | Quelles CTA doivent recevoir des filtres ce trimestre ? |
| 12. Patrimoine et GMAO | La fiche du transformateur TR1 est-elle créée avec le bon code ? |
| 13. Jumeau numérique | La température de TR1 dépasse-t-elle le seuil fixé par l'exploitant ? |

## Donner une priorité à chaque usage

Retenir neuf usages sans les classer revient à demander le même effort partout. La priorité dit au titulaire où placer ses heures, et au maître d'ouvrage quoi contrôler en premier. Trois niveaux suffisent :

- **Haute** : la décision ne peut pas être prise sans cet usage. Contrôle systématique.
- **Moyenne** : l'usage améliore la décision. Contrôle par échantillon, s'il est annoncé dans l'EIR.
- **À l'essai** : usage nouveau pour l'organisation, sur un périmètre réduit et sans pénalité. Il sert à apprendre.

> [Exemple pédagogique] Priorités fictives pour le cas A.

| Objectif du maître d'ouvrage | Usage | Priorité | Pourquoi |
| --- | --- | --- | --- |
| Démarrer la maintenance à la réception | 11 et 12 | Haute | Sans données, l'import en GMAO est impossible |
| Éviter les reprises entre lots | 4 et 5 | Haute | Les conflits coûtent cher une fois sur le chantier |
| Rapprocher les métrés du BPU | 6 | Moyenne | Le métré contractuel reste la référence |
| Faire valider les espaces par les futurs occupants | 1 | Moyenne | Une revue par niveau suffit |

## Vérifier que l'usage est possible

Un usage suppose deux capacités : celle du titulaire à produire, et celle du maître d'ouvrage à utiliser. La seconde est souvent oubliée. Avant de retenir un usage, trois questions :

1. Qui, chez nous, ouvrira ce livrable ?
2. Avec quel outil, et cette personne sait-elle s'en servir aujourd'hui ?
3. Si la réponse est non, l'action prévue dans l'analyse d'écart (module 3) sera-t-elle terminée avant le jalon ?

Trois réponses négatives : l'usage passe en « à l'essai », ou il sort de la matrice.

> [Exemple pédagogique] **Un usage refusé au cas A.** Le service patrimoine souhaite l'usage 11. Qui ouvrira le livrable ? Le responsable technique. Avec quel outil ? La GMAO, qui importe des tableaux : oui. Le service des marchés souhaite l'usage 8. Qui ouvrira ? « Personne pour l'instant. » Avec quel outil ? Aucun logiciel prévu. Formation avant l'APD ? Non budgétée. L'usage 11 est retenu, l'usage 8 passe « à l'essai » sur un seul lot.

## Dans quel ordre travailler

Commencer par les logiciels est l'erreur la plus fréquente. L'ordre utile part du résultat : l'objectif, l'usage qui le sert, les informations que cet usage consomme, les échanges nécessaires, et en dernier les outils et les moyens. Un usage que l'on peut retirer sans qu'aucune décision n'en souffre doit être retiré.

> [Pratique] Deux ressources publiques pour aller plus loin, à consulter en ligne : le guide « BIM Project Execution Planning Guide » de l'université Penn State (licence CC BY-SA 4.0), qui détaille une méthode de choix des usages, et la table « 211in Model Uses » de la BIMe Initiative (licence CC BY 4.0), qui propose une liste d'usages plus longue que celle du cours. Leurs contenus ne sont pas repris ici.

> [Exemple pédagogique] **Le bon ordre pour les ascenseurs du CHU.** Objectif : le brancardage ne s'arrête pas. Usage : maintenance. Informations : fabricant, numéro de série, identifiant d'actif, profondeur utile de cabine. Échange : l'ascensoriste vers le maître d'ouvrage, à la réception. Outil : celui de l'ascensoriste, pourvu qu'il livre un IFC conforme. Dans l'ordre inverse, on achète d'abord une plateforme et l'on cherche ensuite à quoi elle pourrait servir.

# Schémas explicatifs

![Les sept questions qui décrivent un usage](schema:m05_usages)

# Exemple simple

> [Exemple pédagogique]

Une école de quatre classes. Le maître d'ouvrage veut maîtriser son budget et démarrer la maintenance sans ressaisie. Le registre fait apparaître deux décisions : arrêter le coût d'objectif et démarrer la maintenance. Les usages retenus sont donc la quantification (6), l'estimation des coûts (8) et le DOE numérique (10) avec l'exploitation (11). La planification 4D, la détection des conflits poussée et le jumeau numérique ne sont pas retenus : aucun besoin ne les justifie sur ce projet.

# Exemple professionnel

La matrice ci-dessous décrit les treize usages. Les contenus sont des exemples pédagogiques à adapter ; les formats IFC et BCF sont des standards buildingSMART, les autres formats dépendent des outils du maître d'ouvrage.

| Usage | Objectif | Acteurs | Informations | Livrables | Formats | Jalons | Contrôles |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1. Conception architecturale | Valider parti, surfaces, fonctions | Architecte ; MOA | Espaces, surfaces, usages, enveloppe | Modèle architecture, plans, tableau de surfaces | IFC, PDF, tableur | Esquisse à APD | Écart surfaces/programme ; IDS sur IfcSpace |
| 2. Études structurelles | Transmettre le système porteur | BET structure | Éléments porteurs, matériaux, classes | Modèle structure, notes de calcul | IFC, PDF | APS à EXE | IDS (fonction porteuse, classe béton) ; revue des notes |
| 3. Études MEP | Concevoir les réseaux | BET fluides | Équipements, réseaux, systèmes | Modèles MEP, schémas | IFC, PDF | APS à EXE | IDS sur équipements ; revue |
| 4. Coordination | Assurer la cohérence | Maîtrise d'œuvre | Modèles géoréférencés communs | Modèle fédéré, comptes rendus | IFC, BCF | APD à EXE | Origine commune vérifiée ; suivi BCF |
| 5. Détection des conflits | Éliminer les interférences | Maîtrise d'œuvre, entreprises | Géométrie des disciplines | Rapports de conflits | BCF | APD à EXE | Nombre de conflits ouverts par jalon |
| 6. Quantification | Métrés fiables | Économiste | Objets classés, quantités | Tableaux de quantités | Tableur, IFC | APD, DCE | Rattachement objet-article ; règle de mesure |
| 7. Planification 4D | Valider le phasage | Entreprise | Objets liés aux tâches | Simulation, planning | Format du planning, IFC | Préparation de chantier | Toutes les tâches liées à des objets |
| 8. Coûts 5D | Estimer et suivre les coûts | Économiste, MOA | Quantités, prix | Estimations, suivi | Tableur | APD à réception | Écart estimation/situations expliqué |
| 9. Suivi de chantier | Suivre avancement et réserves | Entreprise, MOE | Statut des objets | Rapports d'avancement | BCF, tableur | Travaux | Réserves rattachées aux objets |
| 10. DOE numérique | Livrer l'ouvrage exécuté | Entreprises | Ouvrage exécuté, documents liés | Modèle tel que construit, documents | IFC, PDF | Réception | IDS ; 100 % des documents liés |
| 11. Exploitation-maintenance | Démarrer l'exploitation | Entreprises ; exploitant | Équipements maintenables | Fichier de données, modèle | IFC, tableur | Réception | IDS sur données GMAO |
| 12. GMAO et patrimoine | Intégrer les actifs | MOA | Identifiants d'actifs, hiérarchie | Fichier d'import | Format d'import de la GMAO | Réception | Import test réussi |
| 13. Jumeau numérique | Relier l'AIM aux données réelles | MOA, intégrateur | Identifiants, points de mesure | AIM connecté | Selon plateforme | Exploitation | Correspondance capteurs/objets |

# Application sur un projet marocain

> [Exemple pédagogique] Cas A et cas B, fictifs.

**Cas A (siège administratif).** Usages retenus : 1, 2, 3, 4, 5, 6, 10, 11 et 12. Non retenus : 7 (pas d'enjeu de phasage particulier), 8 (le maître d'ouvrage contrôle les coûts à partir des quantités et du BPU, sans outil 5D), 9 (suivi traditionnel), 13 (pas de plateforme de capteurs).

**Cas B (poste source HT/MT générique).** Usages retenus : 2 (génie civil et charpente), 3 (réseaux et équipements), 4 et 5 (coordination génie civil, charpente et équipements), 10, 11, 12. L'usage 13 peut être envisagé si l'exploitant dispose déjà d'un système de supervision ; il n'est alors exigé que sous forme de préparation (identifiants d'actifs cohérents avec la supervision).

> [Pratique] Au Maroc comme ailleurs, l'usage « quantification » ne doit pas promettre que les quantités de la maquette remplacent les métrés contractuels. L'EIR doit dire si les quantités extraites sont contractuelles ou informatives. Cette décision relève du maître d'ouvrage et de son service des marchés.

# Procédure étape par étape

1. Lister les décisions du registre (module 3).
2. Pour chaque décision, identifier l'usage qui la sert.
3. Supprimer les usages qui ne servent aucune décision.
4. Pour chaque usage retenu, répondre aux sept questions.
5. Estimer, avec un ou deux titulaires potentiels, l'effort de production associé.
6. Arbitrer avec le maître d'ouvrage : garder, simplifier ou abandonner. Donner une priorité à chaque usage gardé et vérifier qui s'en servira.
7. Relier chaque usage aux exigences EX-xxx de la matrice des exigences.
8. Reporter les usages retenus dans le chapitre 4 de l'EIR (module 9).

# Tableau récapitulatif

| Question | Ce qu'elle fixe | Où elle se retrouve |
| --- | --- | --- |
| Objectif | La décision servie | Registre (module 3) |
| Acteurs | Producteurs et utilisateurs | Chapitre 5 de l'EIR |
| Informations | Données sur les objets | Matrice des exigences, LOIN, dictionnaire |
| Livrables | Contenants | MIDP |
| Formats | IFC, BCF, tableur | Chapitre 11 de l'EIR |
| Jalons | Moments de livraison | Chapitre 13 de l'EIR |
| Contrôles | Vérifications | Chapitres 14 et 15 de l'EIR, IDS |

# Erreurs fréquentes

1. Exiger tous les usages par principe.
2. Confondre usage et logiciel (« usage Navisworks »).
3. Croire que l'IFC transporte un calcul de structure : il transporte des données, pas le modèle de calcul.
4. Exiger un jumeau numérique sans plateforme ni capteurs.
5. Laisser ambigu le caractère contractuel des quantités extraites.
6. Oublier les contrôles : un usage non contrôlé n'est pas garanti.
7. Donner la même priorité à tous les usages.
8. Exiger un livrable que personne, chez le maître d'ouvrage, ne sait ouvrir.

# Bonnes pratiques

1. Retenir un usage seulement s'il sert une décision du registre.
2. Décrire chaque usage par les sept questions.
3. Préférer IFC et BCF pour les échanges contractuels.
4. Discuter l'effort de production avec les titulaires avant de figer.
5. Écrire si les quantités sont contractuelles ou informatives.
6. Relier chaque usage aux exigences qu'il génère.
7. Écrire la priorité dans la matrice et dans l'EIR.
8. Essayer un usage nouveau sur un périmètre réduit avant de l'exiger partout.

# Exercice d'application

Pour le cas B (poste source HT/MT), complétez la matrice des usages pour les usages 2, 10 et 12, en répondant aux sept questions. Indiquez pour chacun au moins une exigence EX-xxx qui en découle.

# Corrigé détaillé

| Usage | Objectif | Acteurs | Informations | Livrables | Formats | Jalons | Contrôles | Exigence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2. Études structurelles | Transmettre fondations et charpente pour coordination et exécution | BET génie civil, charpentier | Semelles typées, éléments de charpente avec matériau et portée | Modèles génie civil et charpente, notes | IFC, PDF | APD, EXE | IDS-STR-002 | EX-STR-010, EX-STR-011 |
| 10. DOE numérique | Réceptionner l'ouvrage exécuté | Entreprises | Équipements posés, documents | Modèle tel que construit, PV d'essais, fiches | IFC, PDF | Réception | IDS + revue des documents | EX-ELE-001 |
| 12. GMAO | Créer les actifs en GMAO | MOA, entreprises | Identifiant d'actif, fabricant, n° de série | Fichier d'import | IFC + format d'import | Réception | IDS-ELE-001 (format d'identifiant) + import test | EX-ELE-001 |

Points de notation : cohérence objectif-usage (5), informations précises (5), formats ouverts (3), contrôles (4), rattachement aux exigences (3).

# Questions d'auto-évaluation

1. L'ISO 19650 fournit-elle une liste normative d'usages BIM ? a) Oui ; b) Non.
2. Un usage est retenu si : a) il est à la mode ; b) il sert au moins une décision.
3. L'IFC transporte-t-il le modèle de calcul de structure ? a) Oui ; b) Non, il transporte des données sur les éléments.
4. Quel format standard sert à échanger des anomalies ? a) BCF ; b) PDF.
5. Le jumeau numérique doit être exigé : a) toujours ; b) si l'exploitant dispose des moyens de l'exploiter.
6. Un usage nouveau pour l'organisation se met : a) en priorité haute partout ; b) à l'essai, sur un périmètre réduit.
7. Par quoi commence-t-on ? a) Les logiciels ; b) Les objectifs.

**Réponses.** 1 b ; 2 b ; 3 b ; 4 a ; 5 b ; 6 b ; 7 b.

# Résumé du module

- Un usage BIM est une manière d'utiliser l'information pour atteindre un objectif ; la liste du cours n'est pas normative.
- Chaque usage se décrit par **sept questions** : objectif, acteurs, informations, livrables, formats, jalons, contrôles.
- On ne retient que les usages qui servent une **décision** du registre, qui ont une **priorité** et que quelqu'un saura **utiliser**.
- La matrice des usages relie le registre (module 3) à la matrice des exigences (module 4) et prépare la matrice LOIN (module 6).

**Pièce à produire :** la matrice des usages du projet de l'apprenant.

#! Références citées dans ce module

| Référence | Usage | Statut au 13/12/2026 |
| --- | --- | --- |
| ISO 19650-1:2018 | Finalités de l'information | En vigueur, révision en cours |
| IFC 4.3, BCF | Formats d'échange | En vigueur ; BCF : édition à vérifier |
| BIM Project Execution Planning Guide 3.0 (Penn State, 2021) | Méthode de choix des usages | Ressource en ligne, CC BY-SA 4.0 ; lien seulement |
| Table 211in Model Uses (BIMe Initiative) | Liste d'usages plus longue | Ressource en ligne, CC BY 4.0 ; lien seulement |
