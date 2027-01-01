---
titre: Philosophie de l'EIR
sous_titre: Pourquoi le maître d'ouvrage demande des informations, et non une maquette
version: "1.1 — rôles précisés, stratégie de l'organisation, bénéfices mesurés"
fichier: Module_01_Philosophie_EIR.docx
---

#! Fiche du module

| Rubrique | Contenu |
| --- | --- |
| Bloc | A. Comprendre |
| Durée | 3 heures (1 h 30 de cours, 1 h d'exercices, 30 min d'auto-évaluation) |
| Niveau | Débutant : aucune connaissance de l'ISO 19650 n'est supposée |
| Public | Maîtres d'ouvrage, ingénieurs, architectes, BIM managers, responsables patrimoine |
| Pièce du dossier de l'apprenant | Une note d'une page « nos décisions avant nos maquettes », réutilisée au module 3 |
| Références principales | ISO 19650-1:2018, ISO 19650-2:2018 (voir Bibliographie_et_sources.docx) |

Ce fascicule distingue trois niveaux d'affirmation. Un encadré « Norme » signale ce qui vient de l'ISO 19650, toujours reformulé et jamais recopié. Un encadré « Pratique » signale une bonne pratique professionnelle, qui n'est pas une exigence. Un encadré « Exemple pédagogique » signale une situation, une valeur ou un nom fictifs.

# Objectifs pédagogiques

À la fin de ce module, l'apprenant est capable de :

1. Expliquer, en deux minutes et sans jargon, pourquoi un maître d'ouvrage a besoin d'exigences d'échange d'information (EIR).
2. Décrire au moins cinq conséquences concrètes de l'absence d'exigences d'information sur un projet et sur l'exploitation.
3. Distinguer BIM, maquette numérique et gestion de l'information, et dire laquelle de ces notions un contrat doit encadrer.
4. Reformuler une demande de maquette (« maquette Revit LOD 400 ») en besoins d'information liés à des décisions.
5. Situer l'EIR entre le contrat, les livrables et la réception, et expliquer pourquoi un EIR sans critère d'acceptation ne protège pas le maître d'ouvrage.
6. Reconnaître les projets où celui qui commande n'est pas celui qui exploitera, et en tirer les conséquences.
7. Replacer l'EIR dans la stratégie de l'organisation et choisir deux ou trois indicateurs pour vérifier ce que la démarche apporte.

# Prérequis

Aucun module préalable. L'apprenant doit seulement connaître le déroulement classique d'un projet de construction (programme, études, appel d'offres, travaux, réception, exploitation) et avoir déjà vu, même de loin, une maquette numérique.

Trois termes sont utilisés dans ce module avant d'être approfondis au module 2 :

- **Maître d'ouvrage (MOA)** : l'organisation qui commande l'ouvrage. Elle en sera souvent propriétaire ou exploitante, mais pas toujours (voir le chapitre 3). L'ISO 19650 l'appelle « partie désignante » (appointing party) lorsqu'elle commande des informations.
- **Titulaire** : l'entreprise ou le bureau d'études qui reçoit le marché et doit livrer. L'ISO 19650 parle de « partie désignée principale » (lead appointed party) pour celui qui reçoit directement la commande et coordonne une équipe, et de « partie désignée » (appointed party) pour ceux qui produisent l'information dans cette équipe.
- **Livrable d'information** : tout ce qui est remis au maître d'ouvrage et contient de l'information : maquette, plan, tableau, rapport, fiche technique, fichier de données.

# Explication théorique approfondie

## Le point de départ : une décision, pas une maquette

Un maître d'ouvrage ne paie pas des études pour posséder des fichiers. Il les paie pour prendre des décisions avec un risque maîtrisé : valider un parti architectural, arrêter un budget, choisir une entreprise, accepter un ouvrage, planifier une maintenance, assurer un bâtiment. Chaque décision a besoin d'informations précises, au bon moment, sous une forme qu'il sait utiliser.

La maquette numérique est un moyen très puissant de produire et de transporter ces informations. Mais elle reste un moyen. Lorsqu'un maître d'ouvrage commence par « je veux une maquette Revit », il décrit un outil de production au lieu de décrire son besoin. Il laisse alors au titulaire le soin de deviner ce qui lui sera utile, et il découvre à la livraison ce qui manque.

Le principe directeur de tout ce cours tient en une phrase : **le maître d'ouvrage commence par définir les décisions qu'il veut prendre, puis les informations dont il a besoin, puis les livrables qui les porteront. L'EIR traduit ce raisonnement en obligations contractuelles.**

> [Pratique] Lors du premier entretien avec un maître d'ouvrage, ne prononcez pas le mot « maquette » pendant les vingt premières minutes. Demandez-lui quelles décisions il a dû prendre sur son dernier projet, et avec quelles informations il aurait aimé les prendre.

> [Exemple pédagogique] **Trois ouvrages, trois décisions.** Le cours suit les mêmes cas fictifs d'un module à l'autre. Le tableau montre, pour chacun, une décision, l'information qu'elle demande et ce qu'une « maquette Revit » seule ne dirait pas.

| Cas | Décision à prendre | Information nécessaire | Ce que la maquette seule ne dit pas |
| --- | --- | --- | --- |
| Cas A, siège administratif de 8 000 m² | Programmer les contrôles des portes coupe-feu | Local, degré coupe-feu, procès-verbal de classement | La porte est dessinée, mais son degré n'est pas renseigné |
| Cas B, poste source HT/MT | Créer les deux transformateurs dans la GMAO | Numéro de série, tensions, identifiant d'actif | Le transformateur est un volume sans numéro de série |
| CHU d'environ 500 lits | Organiser la maintenance des groupes électrogènes | Puissance, fabricant, numéro de série, identifiant d'actif | Rien ne distingue deux groupes identiques |

## Ce qui se passe sans exigences d'information

L'absence d'exigences d'information ne se voit pas au début d'un projet. Elle se paie plus tard, souvent après la réception, quand l'équipe de conception est partie. Cinq symptômes reviennent sur presque tous les projets.

**1. Le DOE inexploitable.** Le dossier des ouvrages exécutés arrive sous forme de milliers de pages PDF, de plans scannés et de fiches techniques non reliées aux équipements. L'exploitant ne retrouve pas la référence d'une pompe sans fouiller des classeurs.

**2. La double saisie dans la GMAO.** Les équipements existent dans la maquette, mais sans identifiant, sans fabricant ni date de mise en service, ou avec des noms incohérents. Une équipe ressaisit tout à la main dans le logiciel de maintenance, avec ses propres erreurs.

**3. Les métrés impossibles à rapprocher.** Les quantités extraites de la maquette ne correspondent pas aux articles du bordereau des prix, parce que personne n'a demandé de lier les objets aux articles. La maquette n'aide pas à contrôler les situations de travaux.

**4. Le litige à la réception.** Le maître d'ouvrage refuse une maquette « incomplète ». Le titulaire répond que le contrat ne précisait rien. Sans critère d'acceptation écrit, le maître d'ouvrage n'a pas d'argument opposable.

**5. La surcharge inutile.** À l'inverse, faute de savoir ce qui sert, on exige « tout » : un niveau de détail maximal partout, des centaines de paramètres. Le coût des études augmente, les modèles deviennent lourds, et les informations vraiment utiles se perdent dans la masse.

Ces cinq symptômes ont une cause commune : personne n'a écrit, avant le marché, quelle information était attendue, pour quel usage, à quel moment et selon quel critère elle serait acceptée.

> [Exemple pédagogique] **Les cinq symptômes sur le cas A, un an après la réception.** Le moteur de la CTA du 3e étage tombe en panne. Le technicien cherche la référence dans 40 classeurs (symptôme 1). Il ne la trouve pas dans la GMAO, où la CTA a été ressaisie sous le nom « clim 3 » (symptôme 2). Le service des marchés, lui, n'a jamais pu rapprocher les 312 portes de la maquette des 298 portes payées (symptôme 3). Le titulaire répond que le marché ne demandait pas ces données (symptôme 4). Pourtant, la maquette décrit chaque vis des garde-corps (symptôme 5). Une seule exigence, écrite avant le marché, aurait traité la panne : fabricant, référence et numéro de série de chaque CTA au DOE.

## BIM, maquette numérique et gestion de l'information

Ces trois expressions sont souvent employées comme synonymes. Les distinguer est la première compétence d'un maître d'ouvrage qui veut rédiger un EIR.

**La maquette numérique** est un fichier, ou un ensemble de fichiers, qui représente l'ouvrage en trois dimensions avec des objets porteurs de données : un mur, une porte, une centrale de traitement d'air. C'est un **contenant** d'information parmi d'autres.

**Le BIM** (Building Information Modelling) désigne l'usage de cette représentation numérique partagée pour concevoir, construire et exploiter. Le mot décrit une **méthode de travail** des équipes de production, avec leurs logiciels.

**La gestion de l'information** est l'organisation qui décide quelles informations produire, qui les produit, quand elles sont échangées, où elles sont stockées, comment elles sont vérifiées et qui les accepte. C'est le sujet de la série ISO 19650.

Le maître d'ouvrage n'a pas à imposer une méthode de production : c'est le métier du titulaire. Il doit en revanche organiser la gestion de l'information, parce que c'est lui qui reçoit, accepte et réutilise les informations pendant des décennies.

> [Norme] La série ISO 19650 traite de la gestion de l'information sur l'ensemble du cycle de vie d'un actif bâti, en utilisant le BIM. Son titre officiel met en avant la gestion de l'information, et le projet de révision ISO/DIS 19650-1 va plus loin en réduisant son titre à « Information management » (voir Bibliographie, référence ISO-DIS-19650-1, statut : projet).

> [Exemple pédagogique] **La même CTA, vue trois fois.** Maquette numérique : l'objet « CTA-03 » dans le fichier du lot CVC. BIM : le BET et l'entreprise utilisent cet objet pour placer les gaines et éviter un poteau. Gestion de l'information : le marché dit que l'entreprise CVC renseigne le numéro de série au DOE, que le maître d'ouvrage le contrôle en cinq jours et que le service patrimoine le reçoit. Si l'on supprime la troisième ligne, les deux premières fonctionnent encore, mais le numéro de série n'arrive jamais.

## Demander une maquette ou demander une information exploitable

Comparons deux manières d'écrire la même attente dans un cahier des charges.

**Demande orientée maquette :** « Le titulaire remettra une maquette numérique Revit de niveau LOD 400 de l'ensemble des lots. »

Cette phrase a l'air précise, mais elle ne permet de rien vérifier. Elle impose un logiciel au lieu d'un format ouvert. Elle utilise une échelle de « LOD » dont la signification varie selon les pays et les référentiels, et qui décrit surtout la géométrie. Elle ne dit pas quelles données doivent figurer dans les objets, ni à quoi elles serviront, ni quand elles seront livrées, ni comment elles seront contrôlées.

**Demande orientée information :** « Au jalon "DOE", le titulaire du lot CVC livre, au format IFC, pour chaque équipement soumis à maintenance, le fabricant, la référence, le numéro de série, la date de mise en service et la fiche technique associée. Ces données permettent l'import des équipements dans la GMAO du maître d'ouvrage. Une livraison est acceptée si 100 % des équipements concernés portent ces cinq informations, contrôle effectué par fichier IDS. »

Cette seconde écriture contient tout ce qui manque à la première : un usage (alimenter la GMAO), un périmètre (les équipements soumis à maintenance), des informations nommées, un format ouvert, un jalon, un responsable, un moyen de contrôle et un critère d'acceptation mesurable. Le module 4 apprendra à écrire systématiquement les exigences de cette façon.

> [Pratique] Un bon test consiste à se demander : « Si je reçois ce livrable demain, puis-je dire en moins d'une heure, et sans débat, s'il est conforme ? » Si la réponse est non, l'exigence n'est pas encore écrite.

> [Exemple pédagogique] **Quatre réécritures.** À chaque fois, la phrase de droite peut être contrôlée par quelqu'un qui n'a pas participé au projet.

| Phrase trouvée dans un cahier des charges | Réécriture |
| --- | --- |
| « Les portes seront renseignées. » | Au DOE, 100 % des portes portent leur degré coupe-feu, choisi dans la liste SANS, EI 30, EI 60, EI 120 |
| « La maquette comprendra tous les transformateurs. » | À la réception, chaque transformateur porte ses tensions, son fabricant, son numéro de série et son identifiant d'actif |
| « Les locaux seront modélisés avec précision. » | À l'APD, chaque local porte son nom et sa surface nette prévue, et le total est comparé au programme |
| « Le titulaire fournira les documents utiles. » | Au DOE, chaque CTA est liée à sa notice et à son procès-verbal d'essais, en PDF |

## Le rôle de l'EIR dans un projet

L'EIR (Exchange Information Requirements, exigences d'échange d'information) est le document par lequel le maître d'ouvrage dit à un titulaire précis ce qu'il attend comme informations dans le cadre de son marché.

> [Norme] Dans l'ISO 19650-1:2018 et l'ISO 19650-2:2018, l'EIR est établi par la partie désignante pour chaque désignation (chaque marché). Il précise les informations à produire et les éléments nécessaires pour les produire et les livrer : exigences d'information, normes et méthodes applicables, critères d'acceptation et informations de référence. Cette description est une reformulation pédagogique ; les définitions exactes seront citées au module 2 après lecture du texte.

Trois caractéristiques font la force d'un EIR :

- **Il est propre à chaque marché.** Le bureau d'études structure et l'entreprise de CVC ne reçoivent pas les mêmes exigences. Un EIR générique, copié d'un projet à l'autre, perd une grande partie de sa valeur.
- **Il découle des besoins du maître d'ouvrage.** L'ISO 19650 organise les exigences en cascade : les besoins de l'organisation (OIR), ceux du projet (PIR) et ceux de l'actif exploité (AIR) alimentent les EIR de chaque marché. Le module 2 détaille cette cascade.
- **Il appelle une réponse.** Le titulaire répond à l'EIR par un plan d'exécution BIM (BEP) qui explique comment il livrera. L'EIR fixe le « quoi » et le « critère » ; le BEP propose le « comment ».

> [Norme] Le projet de révision ISO/DIS 19650-1 remplacerait l'expression « exchange information requirements » par « information production requirements » (source secondaire, statut : projet de norme). Le concept décrit dans ce module reste valable ; seul le vocabulaire pourrait évoluer. Ce cours utilise le terme EIR des éditions en vigueur.

> [Exemple pédagogique] **Un même siège, deux EIR.** Pour le cas A, le maître d'ouvrage passe un marché d'études et un marché de travaux. À l'architecte, il demande à l'APD le nom et la surface de chaque local : l'architecte les connaît déjà. À l'entreprise générale, il demande au DOE le fabricant et le numéro de série des CTA : elle seule sait ce qui a été posé. Demander le numéro de série à l'architecte serait absurde, et demander la surface programmée à l'entreprise arriverait trop tard. C'est pour cela qu'un EIR se rédige marché par marché.

## EIR, contrat, livrables et réception

Un EIR n'a de force que s'il est **contractuel**. Placé en simple annexe « pour information », il devient une liste de souhaits. Intégré aux pièces du marché, il crée des obligations de livraison que le maître d'ouvrage peut faire respecter.

Le lien avec la réception est décisif. Chaque exigence de l'EIR porte un critère d'acceptation. À chaque jalon, la livraison est contrôlée par rapport à ces critères : si elle est conforme, elle est acceptée ; sinon, elle est renvoyée avec la liste des écarts, et le titulaire corrige. Ce mécanisme transforme une discussion subjective (« la maquette n'est pas bonne ») en constat objectif (« 37 équipements sur 412 n'ont pas de numéro de série »).

> [Norme] L'ISO 19650-2:2018 prévoit que la partie désignante revoie et accepte les informations livrées au regard des exigences et critères qu'elle a fixés, et l'ISO 19650-4:2022 traite des critères de revue des échanges d'information. Les articles précis seront cités aux modules 9 et 13.

> [Pratique] Au Maroc comme ailleurs, l'insertion de l'EIR dans les pièces du marché (cahier des prescriptions spéciales et ses annexes) doit être validée par le service juridique ou le service des marchés du maître d'ouvrage. Le module 13 propose des modèles de clauses à faire valider.

> [Exemple pédagogique] **Une réception avec et sans critère.** Au cas B, l'entreprise livre les données des deux transformateurs. Sans critère, l'exploitant dit « c'est incomplet » et la réunion dure deux heures. Avec l'exigence EX-ELE-001, le rapport dit : TR1 conforme ; TR2 refusé pour deux motifs, un couplage hors de la liste admise et un identifiant « TR2 » qui ne suit pas le format PS-XXX-TR-NNN. Le titulaire sait exactement quoi corriger, et personne ne discute.

## Celui qui commande n'est pas toujours celui qui exploite

On imagine souvent le maître d'ouvrage comme une seule organisation qui commande, possède et utilise le bâtiment. Ce n'est pas toujours vrai. Le rôle de partie désignante se reconnaît à trois gestes : elle passe la commande, elle fixe les exigences d'information, elle accepte ou refuse ce qui est livré. Être propriétaire à la fin, ou occuper les locaux, ne fait pas partie de la définition.

| Situation | Qui commande l'information | Qui s'en servira ensuite | Risque si personne n'y pense |
| --- | --- | --- | --- |
| Une administration construit son propre siège | L'administration | Son service patrimoine | Le service patrimoine n'est pas consulté avant l'appel d'offres |
| Un promoteur construit pour vendre | Le promoteur | L'acquéreur, puis un gestionnaire | Les données de maintenance ne sont demandées par personne |
| Un maître d'ouvrage délégué construit pour une collectivité | Le délégué, pour le compte de la collectivité | La collectivité ou son exploitant | Le délégué livre ce que demande sa convention, pas ce que demande l'exploitation |
| Un investisseur loue à un occupant unique | L'investisseur | L'occupant, selon le bail | Personne ne sait qui doit tenir les données à jour |

La conséquence est concrète : quand l'exploitant n'est pas encore connu, ses besoins doivent être **représentés** par quelqu'un pendant la rédaction de l'EIR. Le module 3 explique comment.

> [Pratique] Posez la question dès la première réunion : « Dans cinq ans, qui ouvrira ces données, et pour quoi faire ? » Si personne autour de la table ne peut répondre, il manque un participant.

> [Exemple pédagogique] **Le CHU.** La direction des projets commande et accepte. Mais les groupes électrogènes seront entretenus par les services techniques, et les équipements des blocs opératoires par le service biomédical. Si la direction des projets rédige seule l'EIR, elle demandera des surfaces et des plans. En invitant les deux autres services à la première réunion, elle découvre deux exigences de plus : l'identifiant d'actif de chaque groupe, et la liste des équipements biomédicaux fixes par local.

## L'EIR s'inscrit dans une stratégie

Un EIR isolé, écrit par une personne motivée sur un seul projet, disparaît souvent avec elle. Trois documents de portée différente évitent cela.

| Document | Portée | Question à laquelle il répond | Durée de vie |
| --- | --- | --- | --- |
| Stratégie de gestion de l'information | Toute l'organisation | Pourquoi changeons-nous nos pratiques, et dans quel ordre ? | Plusieurs années |
| Guide interne | Toute l'organisation, adapté par projet | Comment travaillons-nous, avec quelles règles communes ? | Mis à jour chaque année |
| EIR | Un marché | Que doit livrer ce titulaire, quand, et selon quels critères ? | La durée du marché |

Le guide évite de réécrire les mêmes règles de nommage ou de contrôle dans chaque EIR. La stratégie évite d'acheter une plateforme avant de savoir à quoi elle servira.

> [Pratique] Il n'est pas nécessaire d'avoir écrit la stratégie pour lancer un premier EIR. Un projet pilote de taille raisonnable fournit la matière du guide. L'erreur est de s'arrêter au pilote et de ne rien formaliser ensuite.

> [Exemple pédagogique] **Le même sujet, dans les trois documents.** L'organisation du cas A en a assez de ressaisir ses équipements. Stratégie : « D'ici trois ans, aucune réception ne donnera lieu à une ressaisie dans la GMAO. » Guide : « Tout équipement maintenu porte un identifiant d'actif au format de l'organisation. » EIR du marché de travaux : « Au DOE, 100 % des CTA portent fabricant, référence, numéro de série et date de mise en service (EX-CVC-001). » La stratégie donne la direction, le guide la règle, l'EIR l'obligation.

## Ce que l'on peut espérer, et à quel moment

Les bénéfices attendus d'une gestion organisée de l'information sont connus : moins de ressaisie, moins de conflits découverts sur le chantier, une réception plus rapide, une maintenance qui démarre avec des données justes. Deux précautions évitent les déceptions.

**Les gains arrivent après l'apprentissage.** Le premier projet coûte souvent plus d'efforts que d'habitude : les équipes apprennent en produisant et les règles ne sont pas encore stables. L'annoncer à la direction avant de commencer évite que la démarche soit jugée au pire moment.

**Un bénéfice non mesuré reste une opinion.** Choisissez deux ou trois indicateurs avant le projet, relevez leur valeur de départ, puis comparez.

| Indicateur | Comment le relever | Ce qu'il montre |
| --- | --- | --- |
| Part des livraisons acceptées au premier contrôle | Rapports de contrôle (module 11) | La clarté des exigences et la qualité de l'autocontrôle |
| Délai entre la réception et la mise à disposition des données en GMAO | Date du procès-verbal et date d'import | Le bénéfice réel pour l'exploitation |
| Nombre d'équipements ressaisis à la main | Comptage par le service patrimoine | Le coût évité de la double saisie |
| Nombre de réserves documentaires | Liste des réserves à la réception | L'effet sur la réception et le solde |

> [Attention] Ce cours ne donne aucun pourcentage de gain : ceux qui circulent dans la profession dépendent du contexte et n'ont pas été vérifiés ici. Vos propres mesures valent mieux.

> [Exemple pédagogique] **Un indicateur suivi sur deux projets (chiffres fictifs).** Avant la démarche, le service patrimoine relève 11 semaines entre la réception et la disponibilité des données en GMAO. Premier projet avec EIR : 9 semaines, car 40 % des équipements ont été refusés au premier contrôle. Deuxième projet, avec un IDS fourni dès la consultation : 3 semaines. Si l'on s'était arrêté au premier projet, on aurait conclu que « cela ne sert à rien ». Sans la valeur de départ, on n'aurait rien pu conclure.

## Ce que la norme dit, et ce qu'elle ne dit pas

L'ISO 19650 donne un cadre de processus et de vocabulaire. Elle ne fournit ni la liste des propriétés à demander, ni les formats à imposer, ni les jalons d'un projet marocain. C'est volontaire : ces choix dépendent des décisions de chaque maître d'ouvrage. La norme dit **qu'il faut** définir des exigences, des critères d'acceptation et des responsabilités ; ce cours apprend **comment** le faire.

Deux confusions sont à éviter. D'abord, être « conforme ISO 19650 » ne signifie pas utiliser un logiciel particulier. Ensuite, la norme ne remplace pas le contrat : elle ne crée d'obligations entre les parties que si le marché y fait référence.

> [Exemple pédagogique] **Une question, deux réponses.** « Faut-il demander le numéro de série des pompes ? » La norme répond : définissez vos exigences et vos critères d'acceptation. Le maître d'ouvrage répond : oui pour les pompes du chauffage, suivies en GMAO ; non pour une petite pompe de relevage remplacée sans réparation. La première réponse donne la méthode, la seconde la décision.

# Schémas explicatifs

Les trois schémas ci-dessous résument le module. Le premier oppose les deux manières de commencer un projet. Le second montre la chaîne qui relie une décision à une réception. Le troisième situe l'EIR dans la relation contractuelle.

![Deux façons de commencer un projet BIM](schema:m01_deux_approches)

![La chaîne de l'information, de la décision à la réception](schema:m01_chaine)

![Place de l'EIR dans la relation entre maître d'ouvrage et titulaire](schema:m01_place_contrat)

# Exemple simple

> [Exemple pédagogique] Situation fictive, à but d'illustration.

Un maître d'ouvrage gère une école. Chaque année, il doit faire vérifier ses portes coupe-feu et décider lesquelles remplacer. Sa décision est : « quelles portes contrôler, et lesquelles programmer en remplacement ? ».

Pour prendre cette décision, il a besoin de savoir, pour chaque porte coupe-feu : où elle se trouve (bâtiment, niveau, local), son degré de résistance au feu, son fabricant et sa référence, sa date de pose, et le procès-verbal de classement associé.

Sans EIR, il recevra probablement une maquette où les portes existent, mais où le degré coupe-feu est écrit de trois façons différentes, où la date de pose manque et où le procès-verbal est un PDF perdu dans le DOE. Avec un EIR, il exige ces cinq informations pour toutes les portes dont la fonction est coupe-feu, au jalon DOE, et il peut contrôler leur présence automatiquement.

La leçon est simple : **ce n'est pas la porte qui est exigée, c'est l'information sur la porte nécessaire à une décision.**

# Exemple professionnel

> [Exemple pédagogique] Situation fictive inspirée de cas courants ; les chiffres sont illustratifs.

Un maître d'ouvrage privé fait construire un immeuble de bureaux de 12 000 m². Son directeur technique a trois préoccupations : tenir le budget pendant les études, réceptionner sans réserves documentaires, et lancer la maintenance dès la livraison avec son prestataire de facility management.

Lors d'un premier atelier, le BIM manager du maître d'ouvrage transforme ces préoccupations en décisions, puis en besoins d'information :

| Décision du maître d'ouvrage | Moment | Information nécessaire | Livrable qui la porte |
| --- | --- | --- | --- |
| Valider l'enveloppe financière de l'avant-projet | Fin d'APD | Surfaces par usage, quantités des ouvrages principaux | Maquette IFC + tableau de surfaces et de quantités |
| Choisir les entreprises sur des offres comparables | Consultation | Quantités par article du bordereau | Extraction de quantités rattachées aux articles |
| Accepter l'ouvrage | Réception | Équipements installés et conformes au marché | Maquette tel que construit + fiches techniques liées |
| Démarrer la maintenance | Mise en exploitation | Liste des équipements maintenables avec identifiant, fabricant, référence, date de mise en service | Fichier de données d'exploitation importable en GMAO |

Ce tableau ne mentionne ni logiciel ni niveau de détail. Il établit pourtant l'essentiel de l'EIR : des usages, des informations, des jalons, des livrables. Les modules 4 à 8 apprendront à préciser chaque ligne (propriétés, formats, niveaux d'information, critères), et le module 9 à rédiger l'EIR complet.

# Application sur un projet marocain

> [Exemple pédagogique] Le cas A est fictif ; il sert de fil rouge à tout le cours.

**Le cas A.** Un établissement public marocain lance la construction de son siège administratif régional : un bâtiment tertiaire d'environ 8 000 m² en béton armé, avec des lots architecture, structure, électricité, CVC, plomberie et sécurité incendie. Le maître d'ouvrage dispose d'un service patrimoine de quatre personnes, sans logiciel BIM, et d'une GMAO déjà utilisée pour ses autres bâtiments.

**Ce que le maître d'ouvrage voulait écrire au départ :** « Les études seront réalisées en BIM et une maquette sera remise à la fin du marché. »

**Ce que le premier entretien fait apparaître :**

- La direction doit arrêter le coût d'objectif à la fin de l'avant-projet et veut comparer les variantes de façade.
- Le service des marchés doit contrôler les situations de travaux de l'entreprise générale par rapport au bordereau des prix unitaires (BPU) du marché.
- Le service patrimoine doit, dès la réception, intégrer les équipements dans sa GMAO existante et planifier la maintenance réglementaire (sécurité incendie, ascenseurs, installations électriques).
- La direction veut réduire les réserves documentaires à la réception, qui retardaient le paiement du solde sur ses projets précédents.

**Conséquence pour l'EIR.** Le maître d'ouvrage n'a pas besoin d'imposer un logiciel. Il a besoin d'exiger : des quantités rattachables aux articles du BPU du marché (le rattachement exact sera défini au module 7, sans inventer de code) ; des données d'équipements importables dans sa GMAO ; et des critères d'acceptation contrôlables à chaque jalon, pour que la réception documentaire repose sur des constats objectifs.

> [Pratique] Dans un établissement public, impliquer le service des marchés dès la rédaction de l'EIR évite de découvrir, au moment du lancement de la consultation, que les exigences ne peuvent pas être intégrées au cahier des prescriptions spéciales sous leur forme.

# Procédure étape par étape

Voici la démarche que l'apprenant applique, dès ce module, pour passer d'une demande de maquette à un premier raisonnement d'EIR. Les modules suivants approfondissent chaque étape.

1. **Lister les décisions.** Avec le maître d'ouvrage, lister les décisions qu'il devra prendre sur le projet et pendant l'exploitation : qui décide, quoi, et à quel moment.
2. **Associer à chaque décision les informations nécessaires.** Pour chacune, demander : « De quoi avez-vous besoin pour décider sans risque ? ». Écrire des informations, pas des fichiers.
3. **Identifier les utilisateurs de l'information.** Direction, service des marchés, exploitation, maintenance, sécurité : chacun a ses besoins et ses outils (tableur, GMAO, système d'information géographique).
4. **Choisir les livrables.** Déterminer quel contenant portera l'information : maquette IFC, tableau, document, fichier de données.
5. **Fixer les jalons.** Placer chaque livraison au moment où la décision doit être prise, pas « à la fin du marché ».
6. **Définir le critère d'acceptation.** Écrire comment on saura, objectivement, que la livraison est conforme.
7. **Supprimer l'inutile.** Pour chaque information, poser la question « qui l'utilise, pour quelle décision ? ». Sans réponse, l'information sort de l'EIR.

# Tableau récapitulatif

| Notion | Ce que c'est | Ce que ce n'est pas | Qui en est responsable |
| --- | --- | --- | --- |
| Maquette numérique | Un contenant d'information en 3D avec des objets porteurs de données | Une fin en soi, ni une garantie de qualité des données | Le titulaire qui la produit |
| BIM | Une méthode de production collaborative fondée sur des modèles | Un logiciel, ni une exigence contractuelle suffisante | Les équipes de production |
| Gestion de l'information | L'organisation de qui produit quoi, quand, où, et comment c'est accepté | Un sujet purement informatique | Le maître d'ouvrage la pilote ; chaque partie l'applique |
| EIR | Les exigences d'information du maître d'ouvrage pour un marché donné, avec critères d'acceptation | Un cahier des charges logiciel, ni une liste de paramètres sans usage | Le maître d'ouvrage (partie désignante) |
| BEP | La réponse du titulaire, qui explique comment il livrera | Un document du maître d'ouvrage | Le titulaire (partie désignée principale) |
| Critère d'acceptation | La règle mesurable qui dit si une livraison est conforme | Une appréciation subjective | Fixé par le maître d'ouvrage dans l'EIR |

# Erreurs fréquentes

1. **Imposer un logiciel au lieu d'un résultat.** Exiger « Revit » enferme le projet chez un éditeur et ne garantit rien sur le contenu. On exige un format d'échange (par exemple IFC) et un contenu.
2. **Utiliser le LOD comme exigence unique.** Une échelle de LOD décrit surtout un degré de développement géométrique et n'a pas de signification universelle. Le besoin d'information se définit par usage et par jalon (module 6, LOIN).
3. **Copier l'EIR d'un autre maître d'ouvrage.** Ses décisions, ses outils d'exploitation et son organisation ne sont pas les vôtres.
4. **Tout demander « au cas où ».** Chaque information exigée a un coût de production et de contrôle. Une information sans usage pollue les livrables.
5. **Oublier l'exploitation.** Rédiger l'EIR uniquement pour les études et oublier les données dont l'exploitant aura besoin pendant des décennies.
6. **Écrire des exigences invérifiables.** « Maquette complète et cohérente » ne peut ni être contrôlé ni être opposé au titulaire.
7. **Placer l'EIR hors du contrat.** Un document joint « pour information » ne crée aucune obligation.
8. **Tout livrer « à la fin ».** Une information livrée après la décision qu'elle devait éclairer n'a plus de valeur.
9. **Croire que le maître d'ouvrage est toujours le futur exploitant.** Quand ce n'est pas le cas, les besoins d'exploitation doivent être portés par quelqu'un dès la rédaction de l'EIR.
10. **Acheter l'outil avant d'avoir fixé la règle.** Une plateforme sans règles de dépôt et de validation accélère surtout le désordre.

# Bonnes pratiques

1. Commencer chaque démarche par un entretien sur les décisions, pas sur les outils (module 3).
2. Écrire chaque exigence avec son usage, son responsable, son jalon et son critère d'acceptation (module 4).
3. Associer dès le début l'exploitation et la maintenance : ce sont les premiers utilisateurs de l'information livrée.
4. Préférer les formats ouverts pour les livraisons contractuelles, et laisser le titulaire libre de ses outils de production.
5. Limiter l'EIR à ce qui sert, et le dire explicitement : « toute information non exigée est facultative ».
6. Prévoir des livraisons intermédiaires contrôlées, pour corriger tôt plutôt que découvrir les écarts à la réception.
7. Rendre les critères d'acceptation contrôlables automatiquement chaque fois que possible (modules 10 et 11).
8. Faire valider la place de l'EIR dans le marché par le service juridique ou des marchés (module 13).
9. Identifier dès le départ qui utilisera les données après la réception, et l'associer ou le représenter.
10. Relever la valeur de départ de deux ou trois indicateurs avant le premier projet.

# Exercice d'application

**Exercice 1 — Réécrire une demande de maquette (30 minutes).**

Un maître d'ouvrage public marocain a écrit dans le cahier des charges d'un marché d'études : « Le bureau d'études remettra en fin de mission une maquette numérique Revit LOD 400 tous corps d'état. »

Le maître d'ouvrage exploite déjà plusieurs bâtiments avec une GMAO. Il se plaint de dépassements de budget en phase travaux et de réserves documentaires qui retardent chaque réception.

Travail demandé :

1. Relevez au moins quatre faiblesses de la phrase du cahier des charges.
2. Identifiez trois décisions du maître d'ouvrage que les informations livrées devraient éclairer.
3. Pour chaque décision, écrivez un besoin d'information formulé comme dans l'exemple « orienté information » du chapitre 3 : usage, périmètre, informations, format, jalon, critère d'acceptation.

**Exercice 2 — Trier l'utile et l'inutile (15 minutes).**

Pour le siège administratif du cas A, le maître d'ouvrage propose d'exiger les informations suivantes sur les portes : (a) la couleur RAL du vantail ; (b) le degré coupe-feu ; (c) le nom du dessinateur qui a modélisé la porte ; (d) le fabricant et la référence ; (e) la masse de la quincaillerie au gramme près ; (f) le local desservi.

Pour chaque information, dites si vous la gardez dans l'EIR, et pour quelle décision. Si vous la retirez, dites pourquoi.

**Exercice 3 — Trouver l'exploitant absent (15 minutes).**

> [Exemple pédagogique] Situation fictive. Un promoteur construit une résidence de services de 90 logements. Il la vendra à un investisseur, qui en confiera la gestion à une société spécialisée, non encore choisie. Le promoteur estime que « les données de maintenance ne le concernent pas ».

1. Qui est la partie désignante ? Qui utilisera les données d'exploitation ?
2. Donnez deux arguments qui peuvent convaincre le promoteur de les demander quand même.
3. Proposez une solution pour connaître les besoins d'un gestionnaire qui n'est pas encore choisi.

# Corrigé détaillé

**Exercice 1, question 1 — Faiblesses de la phrase.**

- Elle impose un logiciel (« Revit ») au lieu d'un format d'échange et d'un contenu ; le maître d'ouvrage devient dépendant d'un éditeur et le contenu n'est pas défini.
- Le « LOD 400 » n'a pas de définition contractuelle partagée ; il décrit surtout la géométrie et ne dit rien des données nécessaires à la GMAO ou au contrôle des coûts.
- « Tous corps d'état » et « en fin de mission » ne fixent ni périmètre utile ni jalon : les informations arrivent après les décisions de budget.
- Aucun critère d'acceptation : le maître d'ouvrage ne pourra pas refuser objectivement une maquette incomplète, ce qui reproduit les réserves documentaires dont il se plaint.
- Aucun usage n'est cité : le bureau d'études ne sait pas à quoi serviront les informations, donc ce qu'il doit privilégier.

**Exercice 1, question 2 — Décisions possibles.** Arrêter le coût d'objectif en fin d'avant-projet ; contrôler les quantités lors de la consultation des entreprises ; démarrer la maintenance dès la réception. D'autres réponses sont acceptées si elles relient une décision identifiable à un moment du projet.

**Exercice 1, question 3 — Exemple de réponse pour la troisième décision.**

« Usage : alimenter la GMAO du maître d'ouvrage. Périmètre : équipements techniques soumis à maintenance des lots électricité, CVC, plomberie et sécurité incendie. Informations : identifiant unique, local, fabricant, référence, date de mise en service, fiche technique liée. Format : IFC pour la maquette et fichier tabulaire pour l'import GMAO. Jalon : dossier des ouvrages exécutés. Critère d'acceptation : 100 % des équipements du périmètre portent les six informations ; contrôle automatique par fichier IDS. »

Points d'évaluation : la réponse cite un usage, un périmètre limité, des informations nommées, un format ouvert, un jalon et un critère mesurable. Une réponse qui exige « tous les paramètres » ou « une maquette complète » est incorrecte.

**Exercice 2 — Tri.**

| Information | Décision | Garder ? | Justification |
| --- | --- | --- | --- |
| (a) Couleur RAL | Commande de remplacement à l'identique | Selon le cas | Utile seulement si le maître d'ouvrage commande lui-même les remplacements ; sinon facultative. |
| (b) Degré coupe-feu | Planifier les contrôles réglementaires | Oui | Indispensable à la sécurité et à la maintenance. |
| (c) Nom du dessinateur | Aucune | Non | Aucune décision du maître d'ouvrage ne l'utilise ; la traçabilité des versions relève du CDE. |
| (d) Fabricant et référence | Maintenance, remplacement | Oui | Nécessaire pour commander une pièce ou un remplacement. |
| (e) Masse de quincaillerie au gramme | Aucune | Non | Précision sans usage ; coût de production inutile. |
| (f) Local desservi | Localiser la porte pour l'intervention | Oui | Sans localisation, l'information est inutilisable sur le terrain. |

Le point clé de l'exercice est la justification : une information est gardée parce qu'une décision l'utilise, pas parce qu'elle est disponible dans le logiciel.

**Exercice 3.**

1. La partie désignante est le promoteur : il commande l'information et l'accepte. L'investisseur sera propriétaire, et la société de gestion utilisera les données.
2. Deux arguments possibles : un dossier de données complet est un élément de valeur au moment de la vente ; les entreprises ne fourniront les numéros de série et les dates de mise en service qu'au moment de la pose, et il sera très coûteux de les reconstituer ensuite. Tout argument qui relie la donnée à un intérêt du promoteur est accepté.
3. Interroger une ou deux sociétés de gestion comparables, ou l'investisseur, et retenir un noyau commun : identification, localisation, fabricant, référence, numéro de série, date de mise en service, garantie, notice. L'EIR précise que le format d'import sera confirmé quand le gestionnaire sera connu.

# Questions d'auto-évaluation

1. Par quoi un maître d'ouvrage doit-il commencer avant d'exiger une maquette ? a) Le choix du logiciel ; b) Les décisions qu'il doit prendre ; c) Le niveau de LOD.
2. La maquette numérique est : a) un contenant d'information ; b) une méthode de gestion ; c) une exigence contractuelle.
3. Qui établit l'EIR selon l'ISO 19650 ? a) Le titulaire ; b) La partie désignante ; c) Le fournisseur du logiciel.
4. Quel document répond à l'EIR ? a) Le BEP ; b) Le DOE ; c) Le BPU.
5. Pourquoi « maquette complète et cohérente » n'est-il pas une bonne exigence ? a) Il est trop court ; b) Il n'est pas vérifiable objectivement ; c) Il ne cite pas Revit.
6. Un EIR joint au marché « pour information » : a) crée des obligations ; b) n'en crée pas ; c) remplace le CPS.
7. Laquelle de ces informations a le moins de chances d'être utile au maître d'ouvrage ? a) La date de mise en service d'une pompe ; b) Le nom du dessinateur ; c) Le degré coupe-feu d'une porte.
8. Le critère d'acceptation sert à : a) décrire le logiciel ; b) dire objectivement si une livraison est conforme ; c) fixer le prix.
9. Vrai ou faux : être conforme à l'ISO 19650 impose un logiciel donné.
10. Vrai ou faux : le projet ISO/DIS 19650-1 est une norme publiée qui s'impose aux contrats.
11. Vrai ou faux : la partie désignante est toujours le futur propriétaire de l'ouvrage.
12. Quel document fixe les règles communes à tous les projets de l'organisation ? a) L'EIR ; b) Le guide interne ; c) Le BEP.

Questions ouvertes :

13. Expliquez en cinq lignes à un directeur général pourquoi « faire du BIM » ne suffit pas à obtenir un DOE exploitable.
14. Donnez deux exemples de décisions d'exploitation qui nécessitent des informations livrées par les entreprises de travaux.
15. Pourquoi un EIR doit-il être propre à chaque marché ?
16. Pourquoi prévenir la direction que le premier projet demandera plus d'efforts ?

**Réponses.** 1 b ; 2 a ; 3 b ; 4 a ; 5 b ; 6 b ; 7 b ; 8 b ; 9 faux ; 10 faux (c'est un projet, stade 40.93 au 18 août 2026, statut relu le 1er janvier 2027) ; 11 faux ; 12 b. Pour les questions ouvertes, l'apprenant doit relier une décision à une information, à un jalon et à un critère ; pour la question 15, il doit citer la différence de missions, de livrables et de responsabilités entre titulaires ; pour la question 16, il doit dire que les gains viennent après l'apprentissage et que la démarche risque sinon d'être jugée trop tôt.

# Résumé du module

- Le maître d'ouvrage commence par ses **décisions**, puis les **informations** nécessaires, puis les **livrables** qui les portent. La maquette n'est qu'un contenant.
- L'absence d'exigences produit toujours les mêmes effets : DOE inexploitable, double saisie en GMAO, métrés non rapprochables, litiges à la réception, surcharge inutile.
- **BIM**, **maquette** et **gestion de l'information** sont trois notions distinctes ; le contrat doit encadrer la gestion de l'information et le contenu livré, pas la méthode de production.
- L'**EIR**, établi par la partie désignante pour chaque marché, fixe les informations attendues, les normes et méthodes, les jalons et les **critères d'acceptation**. Le titulaire y répond par un **BEP**.
- Un EIR n'a de force que **contractuel**, et une exigence n'a de valeur que **vérifiable**.
- Celui qui commande n'est pas toujours celui qui exploite : les besoins d'exploitation doivent être **représentés** dès l'EIR.
- L'EIR s'appuie sur une **stratégie** et un **guide** communs ; les bénéfices se mesurent avec deux ou trois **indicateurs** relevés avant le premier projet.
- Le terme EIR pourrait évoluer dans la révision en cours de l'ISO 19650 ; le raisonnement enseigné reste le même.

**Pièce à produire pour le dossier de l'apprenant :** une note d'une page intitulée « Nos décisions avant nos maquettes », listant cinq décisions de votre organisation et l'information nécessaire à chacune. Elle sera reprise au module 3.

#! Références citées dans ce module

| Référence | Usage dans le module | Statut au 13/12/2026 |
| --- | --- | --- |
| ISO 19650-1:2018 | Concepts : EIR, cascade des exigences | En vigueur, révision en cours |
| ISO 19650-2:2018 | Rôle de la partie désignante, revue et acceptation | En vigueur, révision en cours |
| ISO 19650-4:2022 | Critères de revue des échanges | En vigueur |
| ISO/DIS 19650-1 | Évolution possible du vocabulaire | Projet, non opposable |

Les éditions, statuts et liens sont détaillés dans 06_REFERENCES/Bibliographie_et_sources.docx. Aucun texte de norme n'est reproduit dans ce fascicule ; les numéros d'articles seront cités dans les modules 2, 9 et 13 après lecture des textes officiels.
