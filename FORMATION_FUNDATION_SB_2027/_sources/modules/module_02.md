---
titre: L'écosystème ISO 19650
sous_titre: OIR, PIR, AIR, EIR, BEP, MIDP, TIDP, PIM, AIM et CDE — qui rédige quoi, quand et pourquoi
version: "1.0 — projet soumis à validation"
fichier: Module_02_ISO_19650.docx
---

#! Fiche du module

| Rubrique | Contenu |
| --- | --- |
| Bloc | A. Comprendre |
| Durée | 5 heures (2 h 30 de cours, 1 h 30 d'exercices, 1 h d'auto-évaluation et de synthèse) |
| Niveau | Débutant ; le module 1 est acquis |
| Pièce du dossier de l'apprenant | Une matrice « document, rédacteur, moment, destinataire » pour un projet de son organisation |
| Références principales | ISO 19650-1:2018, ISO 19650-2:2018, ISO 19650-3:2020, ISO 19650-4:2022, ISO 19650-5:2020, projets ISO/DIS 19650-1 et -2 |

Les encadrés suivent la convention du cours. « Norme » : contenu de l'ISO 19650 reformulé, jamais recopié, sans numéro d'article tant que le texte officiel n'a pas été relu. « Pratique » : usage professionnel, non obligatoire. « Exemple pédagogique » : situation fictive.

# Objectifs pédagogiques

À la fin de ce module, l'apprenant est capable de :

1. Nommer les cinq parties en vigueur de la série ISO 19650 et dire ce que chacune couvre.
2. Expliquer la cascade OIR, PIR, AIR, EIR, et dire pour chaque niveau qui l'écrit et à quoi il sert.
3. Distinguer la partie désignante, la partie désignée principale et la partie désignée, et les reconnaître sur un projet marocain réel.
4. Situer le BEP, le MIDP et le TIDP dans le temps et dire qui les produit en réponse à l'EIR.
5. Expliquer la différence entre PIM et AIM, et comment l'un alimente l'autre.
6. Décrire les quatre états d'un conteneur d'information dans un CDE et le rôle du maître d'ouvrage dans l'état « publié ».
7. Expliquer ce que la révision en cours de l'ISO 19650 pourrait changer, sans la confondre avec une exigence applicable.

# Prérequis

Module 1 : la distinction entre maquette, BIM et gestion de l'information, et le principe « décision d'abord ». Aucune lecture préalable de la norme n'est nécessaire : ce module en donne la structure.

> [Pratique] Gardez à portée de main la note « Nos décisions avant nos maquettes » produite au module 1. Les exercices de ce module la réutilisent.

# Explication théorique approfondie

## Pourquoi une famille de normes, et pas un seul texte

La série ISO 19650 organise la gestion de l'information sur toute la vie d'un actif bâti : de l'idée de projet jusqu'à l'exploitation, puis à la démolition. Une seule norme serait illisible ; la série découpe donc le sujet par question.

| Partie | Question à laquelle elle répond | Édition en vigueur au 13/12/2026 |
| --- | --- | --- |
| ISO 19650-1 | Quels concepts et quels principes ? | 2018, en révision (ISO/DIS 19650-1) |
| ISO 19650-2 | Comment gérer l'information pendant la réalisation d'un actif ? | 2018, en révision (ISO/DIS 19650-2) |
| ISO 19650-3 | Comment la gérer pendant l'exploitation ? | 2020 ; l'ISO annonce son remplacement par les nouvelles parties 2 et 3 |
| ISO 19650-4 | Comment organiser les échanges et leurs critères de revue ? | 2022 |
| ISO 19650-5 | Comment protéger les informations sensibles ? | 2020, confirmée en 2025 |
| ISO 19650-6 | Comment gérer les informations de santé et sécurité ? | 2025 (hors du cœur de ce cours) |

Pour un maître d'ouvrage, la partie 1 donne le vocabulaire, la partie 2 donne le mode opératoire de chaque marché d'études ou de travaux, et la partie 3 donne celui de l'exploitation. Les parties 4 et 5 précisent deux sujets transversaux : la qualité des échanges et la sécurité.

> [Norme] Une norme ISO n'est pas une loi. Elle ne s'impose à un titulaire que si le marché y fait référence. Le maître d'ouvrage qui veut appliquer l'ISO 19650 doit donc la citer dans ses pièces contractuelles et préciser comment il l'applique (module 13).

## La cascade des exigences : OIR, PIR, AIR, EIR

Le cœur de l'ISO 19650 est une idée simple : **les informations demandées à un titulaire doivent découler des besoins du maître d'ouvrage, et ces besoins découlent eux-mêmes de ses objectifs.** La norme organise ce raisonnement en quatre niveaux d'exigences.

**OIR — Organizational Information Requirements, exigences d'information de l'organisation.** Ce sont les besoins d'information de l'organisation du maître d'ouvrage, indépendamment de tout projet : piloter un patrimoine, respecter des obligations réglementaires, établir un budget pluriannuel d'entretien, rendre compte à une tutelle. Les OIR sont rédigés par la direction ou le service patrimoine. Ils changent rarement.

**PIR — Project Information Requirements, exigences d'information du projet.** Ce sont les informations dont le maître d'ouvrage a besoin pour prendre les décisions clés d'un projet donné : valider un programme, arrêter un budget, choisir une variante, autoriser le lancement des travaux. Les PIR naissent des jalons de décision du projet.

**AIR — Asset Information Requirements, exigences d'information de l'actif.** Ce sont les informations nécessaires pour exploiter et maintenir l'ouvrage livré : équipements, garanties, plans de maintenance, données de sécurité. Les AIR sont portés par l'exploitant et la maintenance. Ils sont le pont entre le projet et la vie de l'ouvrage.

**EIR — Exchange Information Requirements, exigences d'échange d'information.** Ce sont les exigences adressées à un titulaire précis, pour son marché. Elles traduisent la part des PIR et des AIR que ce titulaire doit satisfaire, avec les normes, méthodes, jalons et critères d'acceptation correspondants.

![La cascade des exigences d'information](schema:m02_cascade)

La logique se lit dans les deux sens. En descendant, chaque exigence d'un EIR doit pouvoir être rattachée à un besoin du projet (PIR) ou de l'exploitation (AIR), lui-même rattaché à un objectif de l'organisation (OIR). En remontant, une exigence de l'EIR que l'on ne peut rattacher à rien est probablement inutile.

> [Norme] L'ISO 19650-1:2018 décrit cette hiérarchie : les OIR alimentent les PIR et les AIR, qui alimentent à leur tour les EIR. Les EIR peuvent porter sur des informations de projet et sur des informations d'actif. Reformulation pédagogique ; la figure officielle sera citée après relecture du texte.

> [Pratique] Beaucoup de maîtres d'ouvrage n'ont jamais écrit leurs OIR. Ce n'est pas un obstacle pour démarrer : on peut rédiger un premier EIR à partir des PIR et des AIR du projet, puis remonter progressivement vers les OIR au fil des projets.

## Les acteurs : partie désignante, désignée principale, désignée

L'ISO 19650 ne parle ni de « maître d'ouvrage » ni d'« entreprise » : elle décrit des rôles dans la commande d'information. Cela lui permet de s'appliquer à tous les montages contractuels.

**La partie désignante** (appointing party) commande l'information et la reçoit. C'est en général le maître d'ouvrage, ou son représentant (assistant à maîtrise d'ouvrage, maître d'ouvrage délégué).

**La partie désignée principale** (lead appointed party) reçoit un marché directement de la partie désignante et coordonne les informations d'une équipe : un mandataire de maîtrise d'œuvre, une entreprise générale, un groupement conception-réalisation.

**La partie désignée** (appointed party) produit l'information dans une équipe : bureau d'études structure, bureau d'études fluides, économiste, entreprise de lot, fabricant.

L'ensemble des parties travaillant sous une même partie désignée principale forme une **équipe de réalisation** (delivery team). Chaque groupe qui produit une partie de l'information, par exemple le bureau d'études structure, forme une **équipe de tâche** (task team).

![Les rôles dans la commande d'information](schema:m02_parties)

> [Norme] Dans l'ISO 19650-2:2018, la partie désignante établit les exigences d'information de chaque désignation ; la partie désignée principale les transmet, adaptées, à chaque partie désignée de son équipe. L'EIR circule donc en cascade, du maître d'ouvrage jusqu'au fabricant. Reformulation pédagogique.

## Les documents de réponse : BEP, MIDP, TIDP

L'EIR dit **ce qui** est exigé. Trois documents produits par l'équipe de réalisation disent **comment** et **quand** elle livrera.

**Le BEP — BIM Execution Plan, plan d'exécution BIM.** C'est la réponse de l'équipe de réalisation à l'EIR. Un premier BEP est remis avec l'offre, pour montrer comment l'équipe compte répondre ; il est ensuite confirmé après l'attribution du marché. Il précise notamment l'organisation de l'équipe, la stratégie de fédération des modèles, les méthodes et outils de production, et les éventuels écarts proposés par rapport à l'EIR. Le maître d'ouvrage s'en sert pour juger la capacité des candidats et, après attribution, pour suivre l'exécution.

**Le TIDP — Task Information Delivery Plan, plan de livraison de l'information par tâche.** Chaque équipe de tâche liste les conteneurs d'information qu'elle livrera (modèles, plans, documents, fichiers de données), avec leur responsable, leur niveau de besoin d'information et leur date de livraison.

**Le MIDP — Master Information Delivery Plan, plan maître de livraison de l'information.** La partie désignée principale assemble les TIDP en un planning consolidé, aligné sur les jalons du projet. C'est l'outil que le maître d'ouvrage utilise pour savoir quelles informations arriveront à quel jalon.

> [Norme] L'ISO 19650-2:2018 prévoit un BEP établi avant la désignation puis confirmé après, ainsi que des TIDP par équipe de tâche agrégés en un MIDP par la partie désignée principale. Reformulation pédagogique.

> [Pratique] Un maître d'ouvrage n'écrit ni le BEP ni le MIDP, mais il doit les lire. Une bonne habitude consiste à vérifier, à la réception du MIDP, que chaque exigence de l'EIR y apparaît bien avec une date de livraison avant la décision qu'elle doit éclairer.

## Les modèles d'information : PIM et AIM

**Le PIM — Project Information Model, modèle d'information du projet.** C'est l'ensemble des informations produites pendant la réalisation : modèles, plans, rapports, notes de calcul, fiches techniques. Le mot « modèle » ne désigne pas seulement une maquette 3D, mais tout l'ensemble structuré d'informations.

**L'AIM — Asset Information Model, modèle d'information de l'actif.** C'est l'ensemble des informations nécessaires pour exploiter l'actif. À la livraison, une partie du PIM, vérifiée et structurée selon les AIR, est transférée dans l'AIM. L'AIM vit ensuite pendant toute l'exploitation, alimenté par les interventions, remplacements et travaux.

La conséquence pratique est importante : **ce qui n'est pas exigé dans les AIR et les EIR n'arrivera pas dans l'AIM.** La qualité de l'exploitation se décide donc dès la rédaction de l'EIR.

> [Norme] Le projet ISO/DIS 19650-1 réorganiserait les modèles d'information, et le PIM n'y serait plus un terme défini (source secondaire, statut : projet de norme). Ce cours utilise les termes PIM et AIM des éditions en vigueur.

## Le CDE : un environnement, pas un logiciel

**Le CDE — Common Data Environment, environnement commun de données** — est la source unique et contrôlée des informations du projet. On l'assimile souvent à une plateforme en ligne ; c'est une erreur. Le CDE est d'abord **un ensemble de règles** : qui dépose quoi, comment les fichiers sont nommés, quels états ils traversent, qui valide le passage d'un état à l'autre. La plateforme n'est que l'outil qui applique ces règles.

Chaque fichier, ou plus largement chaque **conteneur d'information**, passe par des états :

- **En cours (work in progress)** : l'information est en production dans l'équipe de tâche ; elle n'est pas visible des autres.
- **Partagé (shared)** : après vérification interne, l'information est mise à disposition des autres équipes pour coordination.
- **Publié (published)** : après autorisation, l'information est utilisable pour l'usage prévu (consultation, construction, exploitation). C'est à ce stade que le maître d'ouvrage accepte ou refuse les livraisons.
- **Archivé (archived)** : l'information est conservée pour l'historique et la traçabilité.

![Les états d'un conteneur d'information dans le CDE](schema:m02_cde)

> [Norme] Les quatre états ci-dessus sont ceux de l'ISO 19650-1:2018. Le projet ISO/DIS 19650-1 ajouterait un état « soumis » (submitted) entre partagé et publié (source secondaire, statut : projet de norme), ce qui rendrait plus visible l'étape d'acceptation par le maître d'ouvrage.

## Le processus de la partie 2 en huit étapes

La partie 2 décrit la gestion de l'information de chaque marché en huit étapes. Le maître d'ouvrage est directement actif dans les deux premières et dans la dernière, et il accepte les livraisons à l'étape 7.

1. **Évaluation et besoins** : le maître d'ouvrage désigne qui gère l'information pour lui, établit les PIR, les jalons de livraison, le standard d'information du projet, les méthodes et procédures de production, et met en place le CDE.
2. **Appel d'offres** : il établit l'EIR de chaque marché et rassemble les informations de référence et les ressources partagées à joindre au dossier de consultation.
3. **Réponse à l'offre** : chaque candidat propose un BEP préliminaire, évalue sa capacité et prépare son plan de mobilisation.
4. **Désignation** : le BEP est confirmé, les responsabilités détaillées sont fixées, les TIDP et le MIDP sont établis, et l'ensemble est intégré au marché.
5. **Mobilisation** : l'équipe met en place ses ressources, ses outils et teste ses processus d'échange.
6. **Production collaborative** : les informations sont produites, vérifiées et partagées dans le CDE.
7. **Livraison du modèle d'information** : l'équipe soumet les informations ; le maître d'ouvrage les revoit et les accepte, ou les refuse.
8. **Clôture du projet** : le PIM est archivé et les informations utiles transférées dans l'AIM ; les retours d'expérience sont capitalisés.

![Le processus de l'ISO 19650-2](schema:m02_processus)

> [Norme] Les huit étapes ci-dessus sont celles de l'ISO 19650-2:2018, résumées et reformulées. Leurs activités détaillées et leurs numéros seront cités dans le module 9 après relecture du texte officiel.

## Sécurité et échanges : les parties 4 et 5

**La partie 4** précise comment organiser chaque échange d'information et selon quels critères le revoir : conformité au standard d'information, complétude, cohérence. Elle donne au maître d'ouvrage un vocabulaire pour écrire ses critères d'acceptation (module 9).

**La partie 5** demande d'évaluer la sensibilité des informations avant de les partager. Pour un poste électrique, un bâtiment de sécurité ou une infrastructure critique, certaines informations (plans d'accès, réseaux, équipements vitaux) ne doivent pas circuler sans protection. Le cas B du cours y reviendra.

> [Pratique] Pour un maître d'ouvrage public marocain gérant des infrastructures sensibles, le volet sécurité doit être traité avec la direction des systèmes d'information et, le cas échéant, les règles nationales applicables en matière de sécurité des systèmes d'information. Ces règles n'ont pas été vérifiées dans ce cours et doivent être confirmées par les services compétents.

## La révision en cours : ce qui pourrait changer

Au 13 décembre 2026, l'ISO indique que les projets ISO/DIS 19650-1 et ISO/DIS 19650-2 sont au stade 40.93 (décision de nouveau vote sur le projet, 18 août 2026), et que la nouvelle partie 2 remplacerait l'actuelle partie 2 et la partie 3. D'après une source secondaire datée de mars 2026, le projet de partie 1 renommerait la norme « Information management », remplacerait « exchange information requirements » par « information production requirements », ne définirait plus le PIM et ajouterait l'état « soumis » au CDE.

Deux règles pour l'apprenant :

- **Un projet de norme ne s'applique pas.** Les contrats d'aujourd'hui citent les éditions en vigueur.
- **Le raisonnement ne change pas.** Partir des décisions, écrire des exigences vérifiables, contrôler les livraisons : ces principes restent valables quel que soit le vocabulaire retenu.

# Schémas explicatifs

Les quatre schémas de ce module sont placés au fil du chapitre 3, là où ils sont expliqués :

- la cascade des exigences OIR, PIR, AIR, EIR et le passage PIM vers AIM (figure 1) ;
- les rôles de partie désignante, désignée principale et désignée (figure 2) ;
- les états d'un conteneur dans le CDE (figure 3) ;
- les huit étapes du processus de la partie 2 (figure 4).

La matrice ci-dessous complète ces schémas : elle répond, pour chaque document, aux questions « qui le rédige, quand, pour quoi, et avec qui ? ».

| Document | Rédigé par | Moment | Objectif | Interactions |
| --- | --- | --- | --- | --- |
| OIR | Direction, service patrimoine du MOA | Hors projet, révisé périodiquement | Dire ce dont l'organisation a besoin pour piloter | Alimente PIR et AIR |
| PIR | MOA, avec son conseil BIM | Avant le premier marché | Lister les informations nécessaires aux décisions du projet | Alimente les EIR |
| AIR | Exploitant et maintenance du MOA | Avant le premier marché, affiné ensuite | Définir les informations nécessaires à l'exploitation | Alimente les EIR et structure l'AIM |
| EIR | MOA (partie désignante) | Dossier de consultation de chaque marché | Exiger des informations vérifiables pour un marché | Reçoit en réponse le BEP |
| BEP | Partie désignée principale | Avec l'offre, puis confirmé après attribution | Expliquer comment l'équipe répondra à l'EIR | Évalué et suivi par le MOA |
| TIDP | Chaque équipe de tâche | Après attribution, mis à jour | Planifier les livrables d'une équipe | Agrégé dans le MIDP |
| MIDP | Partie désignée principale | Après attribution, mis à jour | Planning consolidé de toutes les livraisons | Contrôlé par le MOA face aux jalons |
| PIM | Équipe de réalisation | Pendant la réalisation | Rassembler les informations produites | Alimente l'AIM à la livraison |
| AIM | MOA, exploitant | Après la livraison, pendant l'exploitation | Exploiter et maintenir l'actif | Mis à jour à chaque intervention |
| CDE | Mis en place par le MOA ou délégué | Dès l'évaluation des besoins | Source unique et contrôlée des informations | Utilisé par toutes les parties |

# Exemple simple

> [Exemple pédagogique] Situation fictive.

Une commune fait construire une petite salle de sport. Elle confie la conception à un architecte mandataire d'un groupement avec un bureau d'études structure et un bureau d'études fluides. Les travaux seront confiés à une entreprise générale.

- La **partie désignante** est la commune.
- Pour les études, la **partie désignée principale** est l'architecte mandataire ; les bureaux d'études sont des **parties désignées**.
- Pour les travaux, la partie désignée principale est l'entreprise générale ; ses sous-traitants et fabricants sont des parties désignées.
- La commune rédige **deux EIR** : un pour le marché d'études, un pour le marché de travaux. Le second contient beaucoup plus d'exigences d'exploitation (équipements, fiches techniques), car c'est l'entreprise qui connaît les produits réellement posés.
- Chaque groupement répond par un **BEP**, puis établit son **MIDP**. La commune vérifie que les données d'équipements sont bien prévues au jalon de réception.

# Exemple professionnel

> [Exemple pédagogique] Situation fictive inspirée de cas courants.

Une société foncière gère 40 immeubles de bureaux. Sa direction veut piloter la performance énergétique de son parc et réduire ses coûts de maintenance.

**OIR (extraits).** Connaître pour chaque immeuble les consommations, les équipements de production de chaleur et de froid, leur âge et leur état ; disposer des informations nécessaires aux audits réglementaires.

**PIR pour la construction d'un nouvel immeuble (extraits).** Comparer deux variantes de façade sur leur coût et leurs apports solaires en fin d'esquisse ; arrêter le coût d'objectif en fin d'avant-projet ; valider la conformité des surfaces au programme.

**AIR (extraits).** Pour chaque équipement CVC : identifiant, localisation, fabricant, référence, puissance, date de mise en service, durée de garantie, gamme de maintenance du fabricant.

**EIR du marché de travaux du lot CVC (extraits).** Livrer au jalon de réception, au format IFC et en fichier de données importable dans la GMAO, les informations des AIR pour 100 % des équipements CVC maintenables ; respecter la convention de nommage du standard d'information du projet ; livrer les fiches techniques dans le CDE, liées à chaque équipement.

On voit la logique de la cascade : l'EIR du lot CVC ne contient que la part des AIR et des PIR qui revient à ce titulaire, et chaque exigence se rattache à un objectif de la société foncière.

# Application sur un projet marocain

> [Exemple pédagogique] Cas A, fictif, fil rouge du cours.

Reprenons le siège administratif régional du cas A. Le maître d'ouvrage public lance trois marchés successifs : un marché d'études confié à un groupement de maîtrise d'œuvre (architecte mandataire, bureau d'études techniques), un marché de travaux en entreprise générale, et un marché de contrôle technique confié à un bureau de contrôle.

**Les rôles.**

- Partie désignante : l'établissement public, représenté par sa direction du patrimoine, éventuellement assistée d'un assistant à maîtrise d'ouvrage BIM.
- Parties désignées principales : le mandataire du groupement d'études, puis l'entreprise générale.
- Parties désignées : le bureau d'études techniques, les sous-traitants de lots, les fabricants d'équipements.
- Cas particulier : le bureau de contrôle produit des avis et rapports. Il est désigné par le maître d'ouvrage et reçoit son propre EIR, limité aux informations qu'il doit livrer (rapports, avis) et à celles auxquelles il doit accéder dans le CDE.

**La cascade.**

- OIR : la direction du patrimoine doit planifier la maintenance réglementaire de tout son parc et préparer son budget d'entretien annuel.
- PIR : arrêter le coût d'objectif en fin d'avant-projet ; contrôler les situations de travaux par rapport au BPU du marché.
- AIR : données des équipements soumis à maintenance, importables dans la GMAO existante.
- EIR : un EIR par marché, chacun ne reprenant que ce qui revient au titulaire concerné.

**Le CDE.** Le maître d'ouvrage n'a pas de plateforme. Il peut exiger que le titulaire du marché d'études mette à disposition un CDE respectant les états de l'ISO 19650-1, à condition que le marché prévoie la remise de l'ensemble des informations publiées au maître d'ouvrage en fin de marché et la continuité d'accès pour le marché de travaux.

> [Pratique] Lorsque le CDE est fourni par un titulaire, prévoyez dans le marché la propriété des informations, l'export complet en fin de marché dans des formats ouverts, et la transmission au titulaire suivant. Sans ces clauses, le maître d'ouvrage peut perdre l'historique de son projet.

# Procédure étape par étape

Voici comment l'apprenant cartographie l'écosystème ISO 19650 d'un projet réel. Cette procédure produit la pièce du dossier de l'apprenant pour ce module.

1. **Lister les marchés du projet.** Études, travaux, contrôle, assistance, exploitation : chaque marché qui produit de l'information recevra un EIR.
2. **Identifier les rôles.** Pour chaque marché, nommer la partie désignée principale et les parties désignées connues ou prévisibles.
3. **Rattacher les besoins.** Reprendre les décisions du module 1 et les classer en PIR (décisions du projet) ou AIR (besoins d'exploitation). Noter les objectifs d'organisation (OIR) qu'elles servent.
4. **Répartir les besoins entre marchés.** Pour chaque PIR et AIR, dire quel titulaire est le mieux placé pour livrer l'information.
5. **Situer les documents dans le temps.** Placer l'EIR, le BEP préliminaire, le BEP confirmé, le MIDP et les livraisons sur le calendrier du projet.
6. **Définir le CDE.** Dire qui le met en place, qui y accède et qui autorise le passage à l'état publié.
7. **Repérer les informations sensibles.** Lister ce qui relève de la partie 5 (sécurité) et doit être protégé.
8. **Vérifier la cohérence.** Chaque exigence d'EIR se rattache-t-elle à un PIR ou à un AIR ? Chaque PIR et chaque AIR est-il confié à un marché ?

# Tableau récapitulatif

| Sigle | Nom anglais | Nom français | Qui | Quand | Pour quoi |
| --- | --- | --- | --- | --- | --- |
| OIR | Organizational Information Requirements | Exigences d'information de l'organisation | MOA (direction) | Hors projet | Piloter l'organisation |
| PIR | Project Information Requirements | Exigences d'information du projet | MOA | Avant les marchés | Prendre les décisions du projet |
| AIR | Asset Information Requirements | Exigences d'information de l'actif | MOA (exploitation) | Avant les marchés | Exploiter et maintenir |
| EIR | Exchange Information Requirements | Exigences d'échange d'information | MOA (partie désignante) | Consultation de chaque marché | Exiger des livraisons vérifiables |
| BEP | BIM Execution Plan | Plan d'exécution BIM | Partie désignée principale | Offre, puis après attribution | Répondre à l'EIR |
| TIDP | Task Information Delivery Plan | Plan de livraison par tâche | Équipe de tâche | Après attribution | Planifier une équipe |
| MIDP | Master Information Delivery Plan | Plan maître de livraison | Partie désignée principale | Après attribution | Planning consolidé |
| PIM | Project Information Model | Modèle d'information du projet | Équipe de réalisation | Réalisation | Informations produites |
| AIM | Asset Information Model | Modèle d'information de l'actif | MOA, exploitant | Exploitation | Informations d'exploitation |
| CDE | Common Data Environment | Environnement commun de données | MOA ou délégué | Tout le cycle | Source unique et contrôlée |

# Erreurs fréquentes

1. **Confondre CDE et logiciel.** Acheter une plateforme ne crée pas de CDE ; il faut d'abord écrire les règles d'états, de nommage et de validation.
2. **Faire écrire l'EIR par le titulaire.** L'EIR exprime les besoins du maître d'ouvrage ; si le titulaire l'écrit, il exprimera ce qu'il sait produire.
3. **Confondre EIR et BEP.** L'EIR dit ce qui est exigé ; le BEP dit comment le titulaire y répond. Un BEP ne peut pas réduire l'EIR sans accord écrit.
4. **Un EIR unique pour tous les marchés.** Le bureau de contrôle, la maîtrise d'œuvre et l'entreprise n'ont ni les mêmes livrables ni les mêmes responsabilités.
5. **Oublier les AIR.** Sans AIR, les EIR ne contiennent que des besoins de conception, et l'exploitation reçoit un modèle inutilisable.
6. **Lire « modèle » comme « maquette 3D ».** Le PIM et l'AIM incluent documents, tableaux et fichiers de données.
7. **Appliquer un projet de norme.** Les évolutions de l'ISO/DIS 19650 ne sont pas opposables tant qu'elles ne sont pas publiées et citées au marché.
8. **Ignorer la sécurité.** Partager sans précaution les plans d'une infrastructure sensible peut créer un risque réel.

# Bonnes pratiques

1. Rédiger les PIR et les AIR avant le premier marché, même sous forme simple.
2. Tenir une matrice « document, rédacteur, moment, destinataire » à jour pendant tout le projet.
3. Exiger dans chaque marché le rattachement de chaque livrable du MIDP à une exigence de l'EIR.
4. Désigner nommément, côté maître d'ouvrage, la personne qui autorise le passage à l'état publié.
5. Prévoir la réversibilité du CDE : export complet en formats ouverts et transmission au titulaire suivant.
6. Faire une évaluation de sensibilité des informations dès l'étape d'évaluation des besoins.
7. Citer précisément les éditions de norme appliquées dans le marché (par exemple « ISO 19650-2:2018 »).
8. Suivre la révision de l'ISO 19650 et prévoir une mise à jour des modèles d'EIR à sa publication.

# Exercice d'application

**Exercice 1 — Classer des extraits (30 minutes).** Pour chacun des douze extraits suivants, dites s'il provient d'un OIR, d'un PIR, d'un AIR, d'un EIR, d'un BEP, d'un TIDP, d'un MIDP ou des règles du CDE.

1. « Le parc immobilier doit disposer, pour chaque bâtiment, d'un plan de maintenance pluriannuel chiffré. »
2. « En fin d'avant-projet, le maître d'ouvrage doit disposer des surfaces par usage pour valider la conformité au programme. »
3. « Pour chaque ascenseur : fabricant, numéro de série, date de mise en service, organisme de contrôle. »
4. « Le titulaire du lot électricité livre, au jalon de réception, au format IFC, les informations des tableaux électriques listées en annexe 3, contrôlées par IDS avec un taux de conformité exigé de 100 %. »
5. « Notre équipe utilisera un logiciel de modélisation et fédérera les modèles chaque semaine. »
6. « Le bureau d'études structure livrera le modèle structure au jalon APD le 15 mars, avec un niveau d'information conforme à la matrice LOIN. »
7. « Planning consolidé : 142 conteneurs d'information, 6 jalons, 4 équipes de tâche. »
8. « Un fichier ne peut passer à l'état publié qu'après autorisation du représentant du maître d'ouvrage. »
9. « Le maître d'ouvrage doit pouvoir rendre compte chaque année à sa tutelle de l'état de son patrimoine. »
10. « Pour décider du lancement des travaux, le maître d'ouvrage a besoin du coût prévisionnel détaillé par lot. »
11. « Nous proposons de livrer les fiches techniques en PDF liés aux objets, plutôt que dans un tableur séparé. »
12. « Les noms de fichiers respectent la convention du standard d'information du projet. »

**Exercice 2 — Cartographier un projet (45 minutes).** Pour un projet de votre organisation, ou à défaut le cas A, appliquez la procédure du chapitre 8 et produisez la matrice « document, rédacteur, moment, destinataire ».

# Corrigé détaillé

**Exercice 1.**

| Extrait | Réponse | Justification |
| --- | --- | --- |
| 1 | OIR | Besoin de l'organisation pour tout son parc, indépendant d'un projet. |
| 2 | PIR | Information nécessaire à une décision du projet (validation du programme). |
| 3 | AIR | Information d'exploitation et de maintenance d'un équipement. |
| 4 | EIR | Exigence adressée à un titulaire précis, avec format, jalon et critère. |
| 5 | BEP | Le titulaire explique sa méthode de production. |
| 6 | TIDP | Livrable d'une équipe de tâche, avec responsable et date. |
| 7 | MIDP | Planning consolidé de toutes les équipes. |
| 8 | Règles du CDE | Transition d'état et autorisation. |
| 9 | OIR | Obligation de l'organisation envers sa tutelle. |
| 10 | PIR | Décision clé du projet (lancement des travaux). |
| 11 | BEP | Proposition de méthode ; si elle s'écarte de l'EIR, elle doit être acceptée par écrit. |
| 12 | Règles du CDE | Règle de nommage du standard d'information, appliquée dans le CDE. |

Points d'attention : les extraits 4 et 6 se ressemblent ; la différence est que le 4 est une exigence du maître d'ouvrage (avec critère d'acceptation), tandis que le 6 est un engagement de planning d'une équipe. Une réponse « EIR » pour l'extrait 12 est acceptée si l'apprenant précise que l'EIR renvoie au standard d'information du projet.

**Exercice 2.** La correction vérifie que : chaque marché du projet a son EIR ; les rôles de partie désignée principale sont correctement attribués ; chaque besoin est classé en PIR ou AIR et attribué à un marché ; le BEP apparaît deux fois (offre, puis confirmé) ; une personne du maître d'ouvrage est nommée pour autoriser l'état publié ; au moins une information sensible est identifiée et protégée.

# Questions d'auto-évaluation

1. Quelle partie de l'ISO 19650 traite de la phase de réalisation ? a) Partie 1 ; b) Partie 2 ; c) Partie 5.
2. Les AIR sont principalement portées par : a) le titulaire du marché d'études ; b) l'exploitant et la maintenance du maître d'ouvrage ; c) le fournisseur du CDE.
3. Le BEP est rédigé par : a) la partie désignante ; b) la partie désignée principale ; c) l'organisme de normalisation.
4. Le MIDP est : a) l'agrégation des TIDP ; b) une annexe de l'OIR ; c) un état du CDE.
5. Dans quel état du CDE le maître d'ouvrage accepte-t-il les livraisons ? a) En cours ; b) Partagé ; c) Publié.
6. Le PIM contient : a) uniquement des maquettes 3D ; b) l'ensemble des informations produites pendant la réalisation ; c) uniquement les données d'exploitation.
7. Un bureau de contrôle désigné par le maître d'ouvrage : a) ne reçoit aucun EIR ; b) reçoit son propre EIR ; c) reçoit l'EIR de l'entreprise générale.
8. La partie 5 de l'ISO 19650 traite : a) de la sécurité de l'information ; b) de la santé et sécurité sur chantier ; c) des formats IFC.
9. Vrai ou faux : selon les éditions en vigueur, le PIM n'est plus un terme défini.
10. Vrai ou faux : un BEP peut réduire les exigences de l'EIR sans accord du maître d'ouvrage.

Questions ouvertes :

11. Expliquez la différence entre un PIR et un AIR avec un exemple pour chacun.
12. Pourquoi un CDE n'est-il pas un logiciel ?
13. Quelles clauses prévoir lorsque le CDE est fourni par un titulaire ?

**Réponses.** 1 b ; 2 b ; 3 b ; 4 a ; 5 c ; 6 b ; 7 b ; 8 a ; 9 faux (c'est le projet ISO/DIS 19650-1 qui ne le définirait plus) ; 10 faux. Questions ouvertes : 11, un PIR sert une décision du projet (coût d'objectif), un AIR sert l'exploitation (données d'un équipement) ; 12, le CDE est d'abord un ensemble de règles d'états, de nommage et de validation, que l'outil applique ; 13, propriété des informations, export complet en formats ouverts, transmission au titulaire suivant, continuité d'accès.

# Résumé du module

- La série ISO 19650 découpe la gestion de l'information par question : concepts (1), réalisation (2), exploitation (3), échanges (4), sécurité (5), santé et sécurité (6).
- Les exigences descendent en **cascade** : OIR (organisation), PIR (décisions du projet) et AIR (exploitation), puis **EIR** pour chaque marché.
- Trois rôles : **partie désignante** (maître d'ouvrage), **partie désignée principale** (qui coordonne une équipe), **partie désignée** (qui produit).
- L'équipe répond à l'EIR par un **BEP**, puis planifie avec des **TIDP** agrégés en **MIDP**.
- Le **PIM** rassemble les informations de la réalisation ; une partie vérifiée alimente l'**AIM**, qui sert l'exploitation.
- Le **CDE** est un ensemble de règles avant d'être un outil ; un conteneur passe par les états en cours, partagé, publié, archivé.
- La révision en cours (ISO/DIS) pourrait changer le vocabulaire ; elle ne s'applique pas tant qu'elle n'est pas publiée.

**Pièce à produire pour le dossier de l'apprenant :** la matrice « document, rédacteur, moment, destinataire » de l'exercice 2. Elle sera reprise au module 3 pour préparer les entretiens avec le maître d'ouvrage.

#! Références citées dans ce module

| Référence | Usage dans le module | Statut au 13/12/2026 |
| --- | --- | --- |
| ISO 19650-1:2018 | Concepts, cascade, CDE, PIM et AIM | En vigueur, révision en cours |
| ISO 19650-2:2018 | Rôles, processus en huit étapes, BEP, MIDP, TIDP | En vigueur, révision en cours |
| ISO 19650-3:2020 | Phase d'exploitation, AIR | En vigueur ; remplacement annoncé |
| ISO 19650-4:2022 | Échanges et critères de revue | En vigueur |
| ISO 19650-5:2020 | Sécurité de l'information | En vigueur, confirmée en 2025 |
| ISO 19650-6:2025 | Santé et sécurité (mention) | En vigueur |
| ISO/DIS 19650-1 et -2 | Évolutions possibles | Projets, non opposables |

Les éditions, statuts et liens sont détaillés dans 06_REFERENCES/Bibliographie_et_sources.docx. Aucun texte de norme n'est reproduit ; les numéros d'activités et d'articles seront cités au module 9 après lecture des textes officiels.
