---
titre: L'écosystème ISO 19650
sous_titre: OIR, PIR, AIR, EIR, BEP, MIDP, TIDP, PIM, AIM et CDE — qui rédige quoi, quand et pourquoi
version: "1.1 — équipes et échanges, règles du CDE, MIDP, RACI, sécurité"
fichier: Module_02_ISO_19650.docx
---

#! Fiche du module

| Rubrique | Contenu |
| --- | --- |
| Bloc | A. Comprendre |
| Durée | 5 heures (2 h 30 de cours, 1 h 30 d'exercices, 1 h d'auto-évaluation et de synthèse) ; prévoir 1 h de lecture personnelle pour les compléments de la version 1.1 |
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
8. Construire un MIDP en partant de la date de décision et en réservant les délais de contrôle.
9. Lire et corriger une matrice RACI.
10. Dire quelles règles écrire avant d'ouvrir un CDE, et comment protéger les informations sensibles.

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

> [Exemple pédagogique] **Quelle partie ouvrir ? Le cas du CHU.**

| Question posée pendant le projet | Partie à ouvrir |
| --- | --- |
| Que veut dire « partie désignée principale » ? | Partie 1 |
| Dans quel ordre lancer l'EIR, la consultation et le BEP ? | Partie 2 |
| Un groupe électrogène est remplacé huit ans après l'ouverture : qui met à jour les données ? | Partie 3 |
| Comment vérifier une livraison avant de l'accepter ? | Partie 4 |
| Les plans de la sécurité incendie et des accès peuvent-ils être vus par tous ? | Partie 5 |
| Comment transmettre un risque lié à l'entretien en toiture ? | Partie 6 |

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

> [Norme] Attention au sigle. Dans l'ancienne spécification britannique PAS 1192-2, EIR voulait dire « Employer's Information Requirements », les exigences de l'employeur. Dans l'ISO 19650, c'est « Exchange Information Requirements », les exigences d'échange. L'idée est plus large : chaque commande d'information a ses exigences, y compris celles qu'une partie désignée principale passe à son équipe. On trouve encore l'ancien sens dans des documents récents.

> [Pratique] Chaque pays complète l'ISO 19650 à sa manière. Un texte national, comme la série UNI 11337 en Italie ou l'annexe nationale britannique, ne s'applique ni au Maroc ni en France, sauf si un contrat le cite. Quand vous lisez un support étranger, demandez-vous toujours si la règle vient de la norme internationale ou de son complément national.

> [Exemple pédagogique] **La cascade descendue sur le poste source (cas B).**

| Niveau | Ce que l'on écrit | Qui l'écrit |
| --- | --- | --- |
| OIR | Connaître à tout moment l'état et la valeur des équipements du réseau | Direction de l'exploitant |
| AIR | Pour chaque transformateur : tensions, puissance, fabricant, numéro de série, identifiant d'actif | Service maintenance |
| PIR | À l'APD, disposer des volumes de béton des massifs pour arrêter le budget | Chef de projet |
| EIR du lot électricité | Livrer à la réception les données de l'AIR pour TR1 et TR2, en IFC, contrôlées par IDS-ELE-001 | Chef de projet et assistant |
| EIR du lot génie civil | Livrer les semelles avec leur type et leur rôle porteur | Chef de projet et assistant |

Remontez maintenant depuis le bas. « Numéro de série de TR1 » répond à un besoin de maintenance, qui répond à l'objectif de connaître le patrimoine. Essayez avec « couleur RAL de la cuve » : si personne ne trouve le besoin au-dessus, l'exigence sort.

## Les acteurs : partie désignante, désignée principale, désignée

L'ISO 19650 ne parle ni de « maître d'ouvrage » ni d'« entreprise » : elle décrit des rôles dans la commande d'information. Cela lui permet de s'appliquer à tous les montages contractuels.

**La partie désignante** (appointing party) commande l'information et la reçoit. C'est en général le maître d'ouvrage, ou son représentant (assistant à maîtrise d'ouvrage, maître d'ouvrage délégué).

**La partie désignée principale** (lead appointed party) reçoit un marché directement de la partie désignante et coordonne les informations d'une équipe : un mandataire de maîtrise d'œuvre, une entreprise générale, un groupement conception-réalisation.

**La partie désignée** (appointed party) produit l'information dans une équipe : bureau d'études structure, bureau d'études fluides, économiste, entreprise de lot, fabricant.

L'ensemble des parties travaillant sous une même partie désignée principale forme une **équipe de réalisation** (delivery team). Chaque groupe qui produit une partie de l'information, par exemple le bureau d'études structure, forme une **équipe de tâche** (task team).

![Les rôles dans la commande d'information](schema:m02_parties)

Ces équipes s'emboîtent. L'**équipe de projet** (project team) réunit tout le monde, partie désignante comprise. Elle contient une ou plusieurs équipes de réalisation, qui contiennent chacune plusieurs équipes de tâche. Une équipe de tâche peut se réduire à une seule personne.

![Trois équipes emboîtées](schema:m02_equipes)

Un rôle se reconnaît à la question « qui commande l'information, et à qui ? », jamais au métier. Un même bureau d'études peut être partie désignée principale sur un petit marché et partie désignée sur un grand.

**Cotraitant ou sous-traitant.** L'ISO 19650 range parmi les parties désignées tous ceux qui produisent de l'information sous la coordination d'une partie désignée principale. Le droit des marchés, lui, fait la différence : un cotraitant est membre du groupement et lié au maître d'ouvrage par le marché, alors qu'un sous-traitant est lié au titulaire. Le rôle dans la gestion de l'information est le même, la responsabilité juridique ne l'est pas (module 13).

> [Exemple pédagogique] **Qui est qui au CHU ?** La direction du CHU passe deux marchés. Marché d'études : elle est partie désignante, l'architecte mandataire est partie désignée principale, le BET fluides est partie désignée. Marché de travaux : l'entreprise générale est partie désignée principale, l'ascensoriste est partie désignée. L'ascensoriste commande à son fabricant la notice de la cabine : pour cette petite commande, c'est lui qui fixe les exigences. Le rôle dépend donc de la commande que l'on regarde, pas de l'entreprise.

## Échanger et coordonner : deux circuits à ne pas confondre

**L'échange suit la commande.** Les exigences descendent, du maître d'ouvrage vers la partie désignée principale, puis vers les parties désignées. Les informations remontent par le même chemin pour être contrôlées, puis acceptées.

**La coordination relie des équipes qui ne se commandent rien.** Le bureau d'études structure et le bureau d'études fluides n'ont pas de contrat entre eux, mais ils doivent vérifier ensemble leurs réservations avant de livrer.

| | Échange | Coordination |
| --- | --- | --- |
| Entre qui | Celui qui commande et celui qui produit | Équipes de même niveau |
| Ce qui circule | Exigences, livraisons, décisions | Informations partagées, conflits à résoudre |
| Résultat | Une livraison acceptée ou refusée | Des modèles compatibles entre eux |
| Où l'écrire | EIR, MIDP | BEP |

Si l'on oublie la coordination, chaque équipe peut livrer un travail juste mais incompatible avec celui des autres.

> [Norme] Dans l'ISO 19650-2:2018, la partie désignante établit les exigences d'information de chaque désignation ; la partie désignée principale les transmet, adaptées, à chaque partie désignée de son équipe. L'EIR circule donc en cascade, du maître d'ouvrage jusqu'au fabricant. Reformulation pédagogique.

> [Exemple pédagogique] **Une gaine qui traverse une poutre, au cas A.** Le lot CVC constate que sa gaine du 2e étage traverse une poutre. Il le signale au BET structure dans un fichier BCF, et les deux équipes décident d'abaisser la gaine : c'est la coordination. Le maître d'ouvrage n'intervient pas. Une semaine plus tard, l'entreprise générale lui soumet les deux modèles corrigés pour le jalon EXE : c'est l'échange. Si le conflit avait été découvert à ce moment-là, le maître d'ouvrage aurait dû refuser la livraison.

## Les documents de réponse : BEP, MIDP, TIDP

L'EIR dit **ce qui** est exigé. Trois documents produits par l'équipe de réalisation disent **comment** et **quand** elle livrera.

**Le BEP — BIM Execution Plan, plan d'exécution BIM.** C'est la réponse de l'équipe de réalisation à l'EIR. Un premier BEP est remis avec l'offre, pour montrer comment l'équipe compte répondre ; il est ensuite confirmé après l'attribution du marché. Il précise notamment l'organisation de l'équipe, la stratégie de fédération des modèles, les méthodes et outils de production, et les éventuels écarts proposés par rapport à l'EIR. Le maître d'ouvrage s'en sert pour juger la capacité des candidats et, après attribution, pour suivre l'exécution.

**Le TIDP — Task Information Delivery Plan, plan de livraison de l'information par tâche.** Chaque équipe de tâche liste les conteneurs d'information qu'elle livrera (modèles, plans, documents, fichiers de données), avec leur responsable, leur niveau de besoin d'information et leur date de livraison.

**Le MIDP — Master Information Delivery Plan, plan maître de livraison de l'information.** La partie désignée principale assemble les TIDP en un planning consolidé, aligné sur les jalons du projet. C'est l'outil que le maître d'ouvrage utilise pour savoir quelles informations arriveront à quel jalon.

> [Norme] L'ISO 19650-2:2018 prévoit un BEP établi avant la désignation puis confirmé après, ainsi que des TIDP par équipe de tâche agrégés en un MIDP par la partie désignée principale. Reformulation pédagogique.

> [Pratique] Un maître d'ouvrage n'écrit ni le BEP ni le MIDP, mais il doit les lire. Une bonne habitude consiste à vérifier, à la réception du MIDP, que chaque exigence de l'EIR y apparaît bien avec une date de livraison avant la décision qu'elle doit éclairer.

**Le BEP avant et après l'attribution.** Le BEP remis avec l'offre sert à comparer les candidats. Celui qui est confirmé après l'attribution engage l'équipe réelle : les personnes nommées, les outils retenus, les délais vérifiés. Passer de l'un à l'autre n'est pas une formalité, car l'équipe de l'offre a souvent changé. Tout écart par rapport à l'EIR doit être écrit, puis accepté par le maître d'ouvrage.

> [Exemple pédagogique] **Une exigence, suivie dans les quatre documents (cas A).**

| Document | Ce que l'on y lit sur les CTA |
| --- | --- |
| EIR | EX-CVC-001 : au DOE, fabricant, référence, numéro de série et date de mise en service de chaque CTA |
| BEP | Le lot CVC saisit ces données à la mise en service, à partir des plaques ; le responsable CVC les vérifie avec l'IDS fourni |
| TIDP du lot CVC | Maquette CVC tel que construit, IFC, responsable nommé, quatre semaines avant la réception |
| MIDP | La même ligne, placée à côté des livraisons des autres lots, avant la visite de réception |

Si la ligne existe dans l'EIR et pas dans le MIDP, personne n'a prévu de produire l'information. C'est le moment de poser la question, pas la veille de la réception.

## Construire un MIDP qui sera tenu

Un MIDP se construit de bas en haut : les TIDP d'abord, le MIDP ensuite. Un planning écrit par la partie désignée principale sans les équipes ne sera pas tenu. Chaque ligne de TIDP répond à quatre questions : quoi, avec quel niveau d'information nécessaire, quand, sous la responsabilité de qui.

> [Exemple pédagogique] Trois lignes du TIDP d'une équipe CVC. Situation et durées fictives.

| Conteneur d'information | Niveau d'information nécessaire | Dépend de | Durée de production | Jalon | Responsable |
| --- | --- | --- | --- | --- | --- |
| Modèle CVC, bâtiment A | LOIN-CVC-02 | Modèle structure partagé | 15 jours | APD | Ingénieur CVC |
| Bilan de puissance | Document seul | Modèle architecture partagé | 5 jours | APD | Ingénieur CVC |
| Tableau des équipements maintenables | LOIN-CVC-01 | Fiches des fabricants | 10 jours | DOE | Chargé d'affaires CVC |

Réunir les TIDP ne suffit pas. La partie désignée principale cherche les **trous** (une exigence de l'EIR que personne ne livre), les **doublons** et les **dépendances impossibles** (une équipe attend un modèle qui sera partagé après sa propre date). Elle renvoie les TIDP à corriger, puis valide le planning commun.

**Partir de la date de décision.** L'erreur la plus courante est de fixer la livraison le jour de la décision. Il faut d'abord laisser au maître d'ouvrage le temps d'examiner, et à la partie désignée principale le temps de coordonner et d'autoriser.

![Remonter le temps depuis la date de décision](schema:m02_recul)

> [Exemple pédagogique] Le comité de décision se réunit le mercredi 30 juin 2027. Le maître d'ouvrage demande 10 jours ouvrés d'examen : il doit donc recevoir la livraison le 15 juin au soir. La partie désignée principale prend 5 jours ouvrés pour autoriser, et l'équipe 5 jours ouvrés pour coordonner : les modèles doivent être partagés le 1er juin au soir. La vraie date de fin de production est donc un mois avant la décision. Calcul fait du lundi au vendredi, sans jour férié : il faut les ajouter dans un vrai planning.

**Le MIDP vit.** À chaque retard, nouvelle demande ou changement d'équipe, les TIDP concernés sont revus, le MIDP est mis à jour et le maître d'ouvrage est prévenu. Un retard annoncé se gère ; un retard découvert au jalon bloque la décision.

## Qui fait quoi : la matrice RACI

L'ISO 19650-2 demande que les responsabilités soient attribuées, activité par activité. La méthode la plus répandue est la matrice RACI :

- **R, réalise** : exécute la tâche. Plusieurs parties sont possibles.
- **A, approuve** : répond du résultat. Une seule partie par ligne.
- **C, est consulté** : donne un avis avant la décision.
- **I, est informé** : reçoit le résultat.

> [Exemple pédagogique] Matrice fictive pour un marché d'études. « A/R » veut dire que la même partie réalise et approuve.

| Activité | Maître d'ouvrage | Partie désignée principale | Équipe structure | Équipe CVC | Exploitant |
| --- | --- | --- | --- | --- | --- |
| Écrire l'EIR | A/R | I | I | I | C |
| Établir et confirmer le BEP | C | A/R | C | C | I |
| Écrire le TIDP CVC | I | C | C | A/R | I |
| Consolider le MIDP | I | A/R | C | C | I |
| Contrôler le modèle CVC avant partage | | I | | A/R | |
| Coordonner les modèles | I | A | R | R | |
| Autoriser la livraison | I | A/R | C | C | |
| Accepter la livraison | A/R | I | I | I | C |

Trois vérifications suffisent pour relire une matrice : chaque ligne a un seul A ; chaque ligne a au moins un R ; aucune partie n'a le A sur presque toutes les lignes.

## Les modèles d'information : PIM et AIM

**Le PIM — Project Information Model, modèle d'information du projet.** C'est l'ensemble des informations produites pendant la réalisation : modèles, plans, rapports, notes de calcul, fiches techniques. Le mot « modèle » ne désigne pas seulement une maquette 3D, mais tout l'ensemble structuré d'informations.

**L'AIM — Asset Information Model, modèle d'information de l'actif.** C'est l'ensemble des informations nécessaires pour exploiter l'actif. À la livraison, une partie du PIM, vérifiée et structurée selon les AIR, est transférée dans l'AIM. L'AIM vit ensuite pendant toute l'exploitation, alimenté par les interventions, remplacements et travaux.

La conséquence pratique est importante : **ce qui n'est pas exigé dans les AIR et les EIR n'arrivera pas dans l'AIM.** La qualité de l'exploitation se décide donc dès la rédaction de l'EIR.

> [Norme] Le projet ISO/DIS 19650-1 réorganiserait les modèles d'information, et le PIM n'y serait plus un terme défini (source secondaire, statut : projet de norme). Ce cours utilise les termes PIM et AIM des éditions en vigueur.

> [Exemple pédagogique] **Ce qui passe du PIM à l'AIM au CHU.**

| Information du projet | Passe dans l'AIM ? | Pourquoi |
| --- | --- | --- |
| Numéro de série et notice des groupes électrogènes | Oui | Utilisés à chaque entretien |
| Degré coupe-feu des portes et procès-verbaux | Oui | Contrôles périodiques |
| Plans du tel que construit | Oui | Travaux futurs |
| Trois variantes de façade abandonnées | Non, archive du projet | Plus aucune décision à prendre |
| Plan d'installation du chantier | Non, archive du projet | Le chantier est fini |
| Comptes rendus de coordination | Non, archive du projet | Utiles seulement en cas de désaccord |

Ensuite, l'AIM vit : si un groupe est remplacé huit ans plus tard, son ancien numéro de série est archivé et le nouveau prend sa place.

## Le CDE : un environnement, pas un logiciel

**Le CDE — Common Data Environment, environnement commun de données** — est la source unique et contrôlée des informations du projet. On l'assimile souvent à une plateforme en ligne ; c'est une erreur. Le CDE est d'abord **un ensemble de règles** : qui dépose quoi, comment les fichiers sont nommés, quels états ils traversent, qui valide le passage d'un état à l'autre. La plateforme n'est que l'outil qui applique ces règles.

Chaque fichier, ou plus largement chaque **conteneur d'information**, passe par des états :

- **En cours (work in progress)** : l'information est en production dans l'équipe de tâche ; elle n'est pas visible des autres.
- **Partagé (shared)** : après vérification interne, l'information est mise à disposition des autres équipes pour coordination.
- **Publié (published)** : l'information est utilisable pour l'usage prévu (consultation, construction, exploitation). Elle n'arrive dans cet état qu'après l'autorisation de la partie désignée principale et, pour une livraison au maître d'ouvrage, après l'acceptation de celui-ci.
- **Archivé (archived)** : l'archive garde la trace des conteneurs qui ont été partagés ou publiés, de leurs révisions et des décisions prises. Ce n'est pas une corbeille pour fichiers périmés, c'est un journal qui peut servir de preuve.

![Les états d'un conteneur d'information dans le CDE](schema:m02_cde)

> [Norme] Les quatre états ci-dessus sont ceux de l'ISO 19650-1:2018. Le projet ISO/DIS 19650-1 ajouterait un état « soumis » (submitted) entre partagé et publié (source secondaire, statut : projet de norme), ce qui rendrait plus visible l'étape d'acceptation par le maître d'ouvrage.

**Deux contrôles, deux responsables.** Le schéma montre deux passages, et chacun pose une question différente.

| Passage | Qui contrôle | Par rapport à quoi | Question posée |
| --- | --- | --- | --- |
| De « en cours » à « partagé » | L'équipe de tâche qui a produit l'information | Standard d'information, méthodes et procédures du projet | Est-ce fait selon les règles ? |
| De « partagé » à « publié » | La partie désignée principale autorise, puis le maître d'ouvrage examine et accepte | Exigences d'information et critères d'acceptation | Est-ce coordonné, complet et utilisable pour la décision ? |

En cas de refus, l'information ne se corrige pas sur place : elle repart de l'état « en cours », sous une nouvelle révision. Le motif du refus est enregistré, sinon la même erreur reviendra à la livraison suivante.

> [Norme] Correction apportée en version 1.1. La version précédente disait que le maître d'ouvrage acceptait les livraisons « dans l'état publié ». Le guide britannique sur le CDE (Guidance Part C) montre un examen mené pendant que l'information est encore partagée ; la publication vient après l'autorisation et l'acceptation.

**On ne modifie jamais un conteneur partagé ou publié.**

| État | Qui le voit | Qui le modifie | À quoi il sert |
| --- | --- | --- | --- |
| En cours | L'équipe de tâche | Cette équipe | Produire |
| Partagé | Les équipes autorisées, et le maître d'ouvrage si besoin | Personne : on crée une révision en cours | Coordonner, examiner |
| Publié | Les personnes autorisées | Personne : on crée une révision en cours | Décider, construire, exploiter |
| Archivé | Selon les droits | Personne | Retrouver l'historique, prouver |

**Trois étiquettes au minimum.** Chaque conteneur porte une **révision** (quelle version ?), un **code d'état** (pour quel usage ?) et un **code de classification** (quel sujet ?). Ces étiquettes sont des métadonnées : elles accompagnent le fichier sans qu'il faille l'ouvrir. L'auteur ne les modifie pas à la main pour gagner du temps ; elles changent quand une validation a eu lieu. Écrire « final » ou « V2 bon » dans un nom de fichier montre que ces métadonnées manquent.

> [Exemple pédagogique] Un jeu de codes inspiré de l'usage britannique : S0 « en cours », S1 « partagé pour coordination », S4 « partagé pour examen du maître d'ouvrage », puis un code A pour « autorisé et accepté ». Révisions P01, P02 avant publication, C01 ensuite. L'ISO 19650 n'impose pas ces codes : chaque projet fixe les siens dans son standard d'information.

**Le processus d'abord, la solution ensuite.** L'ISO 19650-1 distingue le **processus** du CDE (qui dépose, qui vérifie, qui autorise) et la **solution technique** qui l'applique (une plateforme, ou plusieurs outils reliés). Un test simple : si l'outil changeait demain, saurions-nous encore comment valider une livraison ?

![Mettre en place un CDE : quatre phases, huit étapes](schema:m02_mise_en_place_cde)

Ce déroulé vient d'une étude menée sur deux chantiers universitaires en Pologne. C'est une proposition de recherche, pas une exigence de la norme. Son intérêt est de montrer que six étapes sur huit se font **avant** de relier la moindre donnée de chantier.

> [Pratique] Source du schéma : adapté de la figure 4 de Radziejowska et Kwast-Kotlarek, « Common Data Environment for University Construction Projects », Sustainability, 2026, 18(15), 7586, licence CC BY 4.0. Modifications : redessiné, simplifié et traduit.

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

> [Exemple pédagogique] **Les huit étapes sur le marché de travaux du cas A (dates fictives).**

| Étape | Ce qui se passe concrètement | Quand |
| --- | --- | --- |
| 1. Évaluation et besoins | Entretien avec le service patrimoine ; 5 décisions au registre ; nommage et CDE choisis | Janvier |
| 2. Appel d'offres | EIR et quatre fichiers IDS joints au dossier | Mars |
| 3. Réponse | Trois entreprises remettent un BEP ; l'une signale qu'elle ne sait pas exporter en IFC 4.3 | Avril |
| 4. Désignation | BEP confirmé, TIDP de chaque lot, MIDP accepté | Juin |
| 5. Mobilisation | Essai : chaque lot dépose un petit modèle ; deux ont une mauvaise origine, corrigée en un jour | Juillet |
| 6. Production | Dépôts et coordination dans le CDE | Août à avril |
| 7. Livraison | Livraison DOE : 9 portes sur 312 refusées, puis corrigées | Mai |
| 8. Clôture | Données des équipements versées dans la GMAO ; les noms de fichiers trop longs sont notés au retour d'expérience | Juin |

L'essai de l'étape 5 coûte une journée. La même erreur d'origine découverte à l'étape 7 oblige à reprendre tous les modèles.

## Sécurité et échanges : les parties 4 et 5

**La partie 4** précise comment organiser chaque échange d'information et selon quels critères le revoir : conformité au standard d'information, complétude, cohérence. Elle donne au maître d'ouvrage un vocabulaire pour écrire ses critères d'acceptation (module 9).

**La partie 5** demande d'évaluer la sensibilité des informations avant de les partager, puis de protéger selon le risque. Pour un poste électrique, un bâtiment de sécurité ou une infrastructure critique, certaines informations (plans d'accès, réseaux, équipements vitaux) ne doivent pas circuler sans protection. Le cas B du cours y reviendra.

> [Pratique] Pour un maître d'ouvrage public marocain gérant des infrastructures sensibles, le volet sécurité doit être traité avec la direction des systèmes d'information et, le cas échéant, les règles nationales applicables en matière de sécurité des systèmes d'information. La loi n° 05-20 relative à la cybersécurité est présentée au module 13 ; son application à votre organisme doit être confirmée par les services compétents.

**Trois qualités à protéger.** Une information est bien protégée quand elle est **confidentielle** (seules les personnes autorisées y accèdent), **intègre** (personne ne la modifie sans contrôle) et **disponible** (on y accède au moment voulu). Une panne ou un incendie menacent la troisième qualité autant qu'un pirate menace la première.

**Une démarche en quatre temps.** Évaluer la sensibilité de l'ouvrage et de ses informations ; décider qui porte le risque et quelles mesures sont proportionnées ; écrire les règles d'accès, de partage et de conservation ; prévoir la réaction à un incident. Ces règles se transmettent à toute la chaîne, jusqu'aux sous-traitants.

**Quatre mesures de base dans un CDE.**

| Mesure | Ce qu'elle apporte | Piège |
| --- | --- | --- |
| Droits par rôle, au minimum nécessaire, avec un compte par personne | Chacun voit ce dont il a besoin, et les actions sont tracées | Les comptes partagés et les accès jamais fermés au départ d'une personne |
| Séparation des tâches | Celui qui produit ne valide pas seul | Donner les droits d'administrateur à toute l'équipe |
| Sauvegarde, dans un autre lieu, testée | On revient en arrière après une erreur ou une attaque | La confondre avec la redondance : un fichier supprimé par erreur disparaît aussi du disque redondant |
| Chiffrement des échanges et des fichiers sensibles | Le contenu est illisible sans la clé | Envoyer la clé avec le fichier ; croire que HTTPS protège aussi le fichier une fois téléchargé |

Le module 13 traite des conséquences contractuelles et des textes marocains applicables.

> [Exemple pédagogique] **Un vendredi soir au poste source (scénario fictif).** Un technicien du lot électricité quitte l'entreprise. Son compte reste ouvert (droits), et il l'avait partagé avec un collègue (traçabilité perdue). Lundi, un schéma unifilaire manque : on ne sait pas qui l'a supprimé. Le disque redondant a recopié la suppression ; seule la sauvegarde de jeudi permet de le retrouver. Trois règles simples auraient suffi : un compte par personne, fermé le jour du départ ; un accès aux schémas limité aux personnes nommées ; une restauration essayée au moins une fois.

## La révision en cours : ce qui pourrait changer

Au 1er janvier 2027 (pages de l'ISO relues à cette date), l'ISO indique que les projets ISO/DIS 19650-1 et ISO/DIS 19650-2 sont au stade 40.93 (décision de nouveau vote sur le projet, 18 août 2026), et que la nouvelle partie 2 remplacerait l'actuelle partie 2 et la partie 3. D'après une source secondaire datée de mars 2026, le projet de partie 1 renommerait la norme « Information management », remplacerait « exchange information requirements » par « information production requirements », ne définirait plus le PIM et ajouterait l'état « soumis » au CDE.

Deux règles pour l'apprenant :

- **Un projet de norme ne s'applique pas.** Les contrats d'aujourd'hui citent les éditions en vigueur.
- **Le raisonnement ne change pas.** Partir des décisions, écrire des exigences vérifiables, contrôler les livraisons : ces principes restent valables quel que soit le vocabulaire retenu.

> [Exemple pédagogique] **Que faire pour un marché signé en 2027 ?** Écrivez l'année des éditions appliquées : « ISO 19650-1:2018 et ISO 19650-2:2018 ». Si la révision paraît pendant les travaux, le marché ne change pas tout seul : il faut un avenant pour changer d'édition. Si vous écrivez seulement « ISO 19650 », le titulaire et vous pourrez lire deux textes différents.

# Schémas explicatifs

Les sept schémas de ce module sont placés au fil du chapitre 3, là où ils sont expliqués :

- la cascade des exigences OIR, PIR, AIR, EIR et le passage PIM vers AIM (figure 1) ;
- les rôles de partie désignante, désignée principale et désignée (figure 2) ;
- les trois équipes emboîtées (figure 3) ;
- le calcul à rebours depuis la date de décision (figure 4) ;
- les états d'un conteneur dans le CDE et ses deux contrôles (figure 5) ;
- la mise en place d'un CDE (figure 6) ;
- les huit étapes du processus de la partie 2 (figure 7).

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
6. **Définir le CDE.** Dire qui le met en place, qui y accède, qui contrôle avant le partage, qui autorise et qui accepte avant la publication.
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
9. **Corriger un fichier déjà partagé ou publié.** On crée une nouvelle révision à l'état en cours ; sinon plus personne ne sait sur quelle version la décision a été prise.
10. **Fixer la livraison le jour de la décision.** Il ne reste aucun temps pour examiner, refuser et corriger.
11. **Mettre deux A sur une ligne de RACI.** Quand deux parties approuvent, chacune attend l'autre.
12. **Appliquer le complément national d'un autre pays** en croyant appliquer l'ISO 19650.

# Bonnes pratiques

1. Rédiger les PIR et les AIR avant le premier marché, même sous forme simple.
2. Tenir une matrice « document, rédacteur, moment, destinataire » à jour pendant tout le projet.
3. Exiger dans chaque marché le rattachement de chaque livrable du MIDP à une exigence de l'EIR.
4. Désigner nommément, côté maître d'ouvrage, la personne qui accepte les livraisons avant leur publication.
5. Prévoir la réversibilité du CDE : export complet en formats ouverts et transmission au titulaire suivant.
6. Faire une évaluation de sensibilité des informations dès l'étape d'évaluation des besoins.
7. Citer précisément les éditions de norme appliquées dans le marché (par exemple « ISO 19650-2:2018 »).
8. Suivre la révision de l'ISO 19650 et prévoir une mise à jour des modèles d'EIR à sa publication.
9. Écrire les règles du CDE (nommage, états, droits, métadonnées) avant de choisir l'outil, puis faire tester l'outil sur ces règles.
10. Calculer chaque date de livraison à rebours depuis la décision.
11. Revoir les droits d'accès à chaque jalon et les fermer au départ d'une personne.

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

**Exercice 3 — Corriger une matrice RACI (20 minutes).** Situation fictive. Relevez les défauts de cette matrice et proposez une version corrigée.

| Activité | Maître d'ouvrage | Partie désignée principale | Équipe électricité |
| --- | --- | --- | --- |
| Écrire l'EIR | C | A/R | I |
| Écrire le TIDP électricité | A | A | R |
| Coordonner les modèles | I | I | R |
| Accepter la livraison | I | A/R | I |

**Exercice 4 — Remonter le temps (20 minutes).** Situation fictive. Une décision est prise le vendredi 26 mars 2027. Le maître d'ouvrage demande 8 jours ouvrés d'examen, la partie désignée principale 3 jours ouvrés pour autoriser, l'équipe 4 jours ouvrés pour coordonner. En comptant du lundi au vendredi, sans jour férié : à quelle date au plus tard la livraison est-elle soumise au maître d'ouvrage ? À quelle date au plus tard les modèles sont-ils partagés ?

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

**Exercice 2.** La correction vérifie que : chaque marché du projet a son EIR ; les rôles de partie désignée principale sont correctement attribués ; chaque besoin est classé en PIR ou AIR et attribué à un marché ; le BEP apparaît deux fois (offre, puis confirmé) ; une personne du maître d'ouvrage est nommée pour accepter les livraisons avant leur publication ; au moins une information sensible est identifiée et protégée.

**Exercice 3.** Quatre défauts :

- Ligne 1 : l'EIR exprime les besoins du maître d'ouvrage, c'est donc lui qui a A/R. La partie désignée principale est informée.
- Ligne 2 : deux A. Le TIDP appartient à l'équipe de tâche : A/R pour l'équipe électricité, C pour la partie désignée principale, I pour le maître d'ouvrage.
- Ligne 3 : aucun A. La partie désignée principale répond de la coordination : A.
- Ligne 4 : la partie désignée principale autorise, mais c'est le maître d'ouvrage qui accepte : A/R pour lui, I pour les autres.

**Exercice 4.** Les 8 jours d'examen vont du mardi 16 au jeudi 25 mars : la livraison est soumise au plus tard le lundi 15 mars au soir. Les 3 jours d'autorisation vont du jeudi 11 au lundi 15 mars. Les 4 jours de coordination vont du vendredi 5 au mercredi 10 mars : les modèles sont partagés au plus tard le jeudi 4 mars au soir, soit plus de trois semaines avant la décision.

# Questions d'auto-évaluation

1. Quelle partie de l'ISO 19650 traite de la phase de réalisation ? a) Partie 1 ; b) Partie 2 ; c) Partie 5.
2. Les AIR sont principalement portées par : a) le titulaire du marché d'études ; b) l'exploitant et la maintenance du maître d'ouvrage ; c) le fournisseur du CDE.
3. Le BEP est rédigé par : a) la partie désignante ; b) la partie désignée principale ; c) l'organisme de normalisation.
4. Le MIDP est : a) l'agrégation des TIDP ; b) une annexe de l'OIR ; c) un état du CDE.
5. À quel moment le maître d'ouvrage examine-t-il une livraison ? a) Pendant qu'elle est « en cours » ; b) Avant sa publication, quand elle est partagée et autorisée ; c) Une fois archivée.
6. Le PIM contient : a) uniquement des maquettes 3D ; b) l'ensemble des informations produites pendant la réalisation ; c) uniquement les données d'exploitation.
7. Un bureau de contrôle désigné par le maître d'ouvrage : a) ne reçoit aucun EIR ; b) reçoit son propre EIR ; c) reçoit l'EIR de l'entreprise générale.
8. La partie 5 de l'ISO 19650 traite : a) de la sécurité de l'information ; b) de la santé et sécurité sur chantier ; c) des formats IFC.
9. Vrai ou faux : selon les éditions en vigueur, le PIM n'est plus un terme défini.
10. Vrai ou faux : un BEP peut réduire les exigences de l'EIR sans accord du maître d'ouvrage.
11. Combien de A par ligne dans une matrice RACI ? a) Un seul ; b) Un par équipe ; c) Autant que de signataires.
12. Vrai ou faux : on peut corriger directement un fichier publié si l'erreur est petite.
13. Vrai ou faux : la redondance des serveurs remplace la sauvegarde.

Questions ouvertes :

14. Expliquez la différence entre un PIR et un AIR avec un exemple pour chacun.
15. Pourquoi un CDE n'est-il pas un logiciel ?
16. Quelles clauses prévoir lorsque le CDE est fourni par un titulaire ?

**Réponses.** 1 b ; 2 b ; 3 b ; 4 a ; 5 b ; 6 b ; 7 b ; 8 a ; 9 faux (c'est le projet ISO/DIS 19650-1 qui ne le définirait plus) ; 10 faux ; 11 a ; 12 faux, on crée une nouvelle révision ; 13 faux. Questions ouvertes : 14, un PIR sert une décision du projet (coût d'objectif), un AIR sert l'exploitation (données d'un équipement) ; 15, le CDE est d'abord un ensemble de règles d'états, de nommage et de validation, que l'outil applique ; 16, propriété des informations, export complet en formats ouverts, transmission au titulaire suivant, continuité d'accès.

# Résumé du module

- La série ISO 19650 découpe la gestion de l'information par question : concepts (1), réalisation (2), exploitation (3), échanges (4), sécurité (5), santé et sécurité (6).
- Les exigences descendent en **cascade** : OIR (organisation), PIR (décisions du projet) et AIR (exploitation), puis **EIR** pour chaque marché.
- Trois rôles : **partie désignante** (maître d'ouvrage), **partie désignée principale** (qui coordonne une équipe), **partie désignée** (qui produit).
- L'équipe répond à l'EIR par un **BEP**, puis planifie avec des **TIDP** agrégés en **MIDP**.
- Le **PIM** rassemble les informations de la réalisation ; une partie vérifiée alimente l'**AIM**, qui sert l'exploitation.
- Le **CDE** est un ensemble de règles avant d'être un outil ; un conteneur passe par les états en cours, partagé, publié, archivé. L'équipe contrôle avant le partage ; la partie désignée principale autorise et le maître d'ouvrage accepte avant la publication.
- Un **MIDP** se construit à partir des TIDP et se calcule **à rebours** depuis la date de décision ; une matrice **RACI** a un seul A par ligne.
- La **sécurité** protège la confidentialité, l'intégrité et la disponibilité, selon le risque et dès le début du projet.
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
| Guidance Part C (UK BIM Framework, 2021) | Passages d'état, métadonnées, rôle de l'archive | Guide britannique, lu le 01/01/2027 ; non repris |
| Radziejowska et Kwast-Kotlarek, 2026 | Mise en place d'un CDE (figure 6) | Article, CC BY 4.0 |
| PAS 1192-2, UNI 11337 | Exemples de textes nationaux | Cités pour information ; éditions non vérifiées |

Les éditions, statuts et liens sont détaillés dans 06_REFERENCES/Bibliographie_et_sources.docx. Aucun texte de norme n'est reproduit ; les numéros d'activités et d'articles seront cités au module 9 après lecture des textes officiels.
