---
titre: Intégrer l'EIR au contrat
sous_titre: Placer l'EIR dans les pièces du marché et organiser réception, non-conformités et modifications
version: "1.1 — cotraitance et sous-traitance, CDE, données personnelles et cybersécurité"
fichier: Module_13_EIR_et_contrat.docx
---

#! Fiche du module

| Rubrique | Contenu |
| --- | --- |
| Bloc | F. Contractualiser et appliquer |
| Durée | 4 heures |
| Niveau | Intermédiaire |
| Pièce du dossier de l'apprenant | Clauses types de renvoi à l'EIR, à faire valider juridiquement |
| Avertissement | Ce module n'est pas un avis juridique. Toute clause doit être validée par le service juridique ou des marchés du maître d'ouvrage. |

# Objectifs pédagogiques

1. Expliquer pourquoi un EIR sans ancrage contractuel n'a pas d'effet.
2. Situer l'EIR dans la hiérarchie des pièces d'un marché.
3. Identifier les sujets contractuels que l'EIR soulève : réception, non-conformités, modifications, droits d'usage, responsabilités.
4. Rédiger des clauses types de renvoi, présentées comme exemples à valider.
5. Repérer les textes marocains à consulter et ce qui reste à vérifier.
6. Traduire les rôles de l'ISO 19650 dans le vocabulaire des marchés, sans confondre cotraitant et sous-traitant.
7. Prévoir les clauses sur le CDE, l'archive, les données personnelles et la cybersécurité.

# Prérequis

Module 9 : EIR rédigé. Connaissance générale des marchés publics.

# Explication théorique approfondie

## Un EIR n'oblige que s'il est contractuel

L'ISO 19650-2 prévoit que les exigences d'information du maître d'ouvrage soient transmises aux titulaires et que leur réponse (le BEP) soit intégrée à leur engagement. Elle ne dit pas **comment** le faire dans un marché : cela relève du droit applicable et des pièces du marché.

> [Norme] L'ISO 19650-2:2018 traite la commande d'information comme partie du processus de passation. Le texte exact des exigences est à lire dans la norme ; ce cours n'en cite pas les articles.

Au Royaume-Uni, le UK BIM Framework a publié un **modèle de protocole d'information** destiné à être annexé aux contrats. Ce document est cité pour information ; il n'a pas été ouvert pour ce cours et sa transposition hors du droit anglais n'est pas automatique.

> [Exemple pédagogique] **Deux dossiers presque identiques (cas A).** Dossier 1 : l'EIR est joint au CD de la consultation, mais le CPS n'en parle pas. L'entreprise livre des plans PDF et s'arrête là ; le maître d'ouvrage n'a guère d'appui pour réclamer l'IFC. Dossier 2 : l'article X du CPS cite « EIR, version 1.1 du [date], et ses annexes ». L'IFC manquant devient une livraison non faite. La différence tient en une phrase.

## La hiérarchie des pièces

Un marché comprend plusieurs pièces, classées par ordre de priorité en cas de contradiction. L'EIR doit y trouver une place explicite. Schéma type proposé par le cours (à adapter au marché réel) :

1. **Acte d'engagement** : engagement du titulaire.
2. **Cahier des prescriptions spéciales (CPS)** : clauses particulières ; il contient le **renvoi explicite à l'EIR**.
3. **Annexe EIR** : exigences, LOIN, critères d'acceptation.
4. **Annexes techniques** : dictionnaire, table de classification, fichiers IDS, gabarits.
5. **BEP du titulaire** : sa réponse, intégrée après acceptation.

> [Pratique] L'ordre de priorité réel est fixé par le marché et par la réglementation applicable. Le point essentiel : le CPS doit nommer l'EIR et ses annexes, avec leur version, et dire leur rang.

> [Exemple pédagogique] **Une contradiction à départager (cas B).** Le CPS donne dix jours pour corriger une livraison refusée, l'EIR cinq. Si le marché place le CPS avant l'EIR, c'est dix jours, et il faut corriger l'EIR. Si le marché ne dit rien du rang, chacun défend la pièce qui l'arrange. Avant de publier, cherchez donc chaque durée, format et date dans toutes les pièces, et vérifiez qu'ils sont identiques.

## Des rôles de la norme aux parties du marché

L'ISO 19650 décrit qui commande et qui produit l'information. Le marché décrit qui s'engage envers qui. Les deux ne se superposent pas exactement.

![Cotraitant et sous-traitant : même rôle, liens différents](schema:m13_liens)

| Rôle dans l'ISO 19650 | Terme courant des marchés | Lien avec le maître d'ouvrage | Conséquence pour l'EIR |
| --- | --- | --- | --- |
| Partie désignante | Maître d'ouvrage, maître d'ouvrage délégué | | Écrit l'EIR et accepte |
| Partie désignée principale | Titulaire, ou mandataire d'un groupement | Direct, par le marché | Répond de l'ensemble des livraisons |
| Partie désignée, cotraitante | Membre du groupement | Direct, par le marché | L'EIR lui est opposable selon les termes du groupement |
| Partie désignée, sous-traitante | Sous-traitant | Par l'intermédiaire du titulaire | Le titulaire doit lui transmettre les exigences dans son contrat |

Le cas du sous-traitant est le plus délicat : c'est souvent lui qui détient le numéro de série ou la notice, mais le maître d'ouvrage ne peut pas lui réclamer directement. La clause utile oblige donc le titulaire à **répercuter** les exigences à toute sa chaîne. Ces correspondances sont indicatives ; la qualification exacte relève du droit applicable au marché.

> [Exemple pédagogique] **À qui réclamer le numéro de série ? (cas A)** La CTA a été posée par une société sous-traitante du lot CVC. Le numéro manque. Le maître d'ouvrage n'appelle pas cette société : il refuse la livraison de l'entreprise générale, son titulaire. Celle-ci se retourne vers son sous-traitant, et elle peut le faire parce que leur contrat reprend l'exigence EX-CVC-001. Si le lot CVC était cotraitant dans un groupement, le maître d'ouvrage pourrait s'adresser à lui selon les termes du groupement.

## Du BEP de l'offre au BEP contractuel

Le BEP remis avec l'offre est une promesse faite avant de connaître toute l'équipe. Le BEP confirmé après l'attribution est un engagement. Entre les deux, trois vérifications : l'équipe annoncée est-elle toujours là ? Les écarts par rapport à l'EIR sont-ils listés ? Chacun d'eux a-t-il été accepté ou refusé par écrit ? Un écart passé inaperçu dans le BEP peut être présenté plus tard comme accepté. D'où la règle : **le silence du maître d'ouvrage ne vaut pas acceptation d'un écart**, et cela s'écrit dans le CPS.

> [Exemple pédagogique] **Un registre des écarts (cas B).**

| Écart annoncé par le titulaire | Réponse du maître d'ouvrage | Trace |
| --- | --- | --- |
| Livrer en IFC2x3 au lieu d'IFC 4.3 | Accepté, avec le jeu d'IDS IFC2x3 | Courrier du [date], BEP révisé |
| Livrer les numéros de série un mois après la réception | Refusé : la GMAO démarre à la réception | Courrier du [date] |
| Remplacer le responsable de l'information | Accepté après lecture du CV | Courrier du [date] |

Chaque écart a une réponse et une trace. Le deuxième aurait pu passer inaperçu à la page 34 du BEP.

## Les sujets contractuels soulevés par l'EIR

**Les obligations.** Quelles exigences sont contractuelles (« doit ») ? Lesquelles sont des recommandations ? Le CPS renvoie à l'EIR pour le détail, sans le recopier.

**La réception de l'information.** À quelles conditions une livraison est-elle acceptée ? L'EIR fixe les critères techniques (chapitre 15) ; le CPS dit comment la réception de l'information s'articule avec la réception des travaux.

**Les non-conformités.** Délai de correction, nombre de cycles, conséquences d'un refus. Les conséquences financières éventuelles (retenues, pénalités) relèvent strictement du CPS et du cadre réglementaire.

**Les modifications.** Si le maître d'ouvrage modifie l'EIR en cours de marché (nouvelle exigence, nouvel IDS), comment l'impact est-il évalué et rémunéré ?

**Les droits d'usage.** Le maître d'ouvrage doit pouvoir utiliser les modèles et données livrés pour l'exploitation, la maintenance et les travaux futurs. Le CPS doit le prévoir.

**La sécurité de l'information.** Pour les ouvrages sensibles (cas B, réseau électrique), l'ISO 19650-5:2020 traite de l'approche de la sécurité de l'information ; l'EIR peut renvoyer aux règles de diffusion du maître d'ouvrage. Ces règles se répercutent jusqu'aux sous-traitants.

**Le CDE et l'archive.** Qui fournit la solution, qui la paie, qui ouvre et ferme les accès ? En fin de marché, le titulaire remet les informations publiées, leurs métadonnées et l'archive, dans des formats ouverts. L'archive a une valeur particulière en cas de désaccord : elle montre quelle révision a servi à quelle décision. Le CPS fixe la durée de conservation et le délai de remise.

**Les responsabilités.** L'IFC livré décrit l'ouvrage ; il ne remplace pas les plans et notes visés si le marché les exige. Le CPS doit dire quel support fait foi en cas de divergence.

## Le cadre marocain

Les textes à consulter sont :

- le **décret n° 2-22-431 relatif aux marchés publics**, daté du 8 mars 2023, publié au Bulletin officiel le 9 mars 2023, en vigueur depuis le 1er septembre 2023 (numéro et dates vérifiés ; texte intégral à lire au Bulletin officiel avant toute citation d'article) ;
- le **cahier des clauses administratives générales applicable aux marchés de travaux (CCAG-T)**, dont la référence (décret n° 2-14-394 de 2016 pressenti) et les éventuelles modifications **n'ont pas été vérifiées** pour ce cours ;
- le **CPS** de chaque marché, avec son BPU.

> [Norme] Ce cours ne cite aucun article de ces trois textes. À notre connaissance, aucun de ces textes ne mentionne l'EIR ou l'ISO 19650 ; l'ancrage passe donc par le CPS. Point à confirmer par un juriste.

> [Exemple pédagogique] **Un parcours de vérification pour un marché de travaux public.** 1. Le service des marchés confirme le texte en vigueur et la procédure de passation. 2. Il indique la version du CCAG-T citée dans ses marchés. 3. Le rédacteur propose l'article de renvoi à l'EIR pour le CPS. 4. Le service juridique vérifie qu'il ne contredit pas les deux premiers textes, notamment sur les délais, la réception et les pénalités. 5. La version validée est datée et archivée. Le rédacteur de l'EIR n'intervient seul qu'à l'étape 3.

## Données personnelles et cybersécurité

Un projet BIM contient peu de données personnelles, mais il en contient : noms, téléphones et courriels des intervenants, comptes et journaux de connexion du CDE, photos de chantier où des personnes sont reconnaissables, parfois des données sur les occupants. Il peut aussi contenir des informations sensibles sur un ouvrage.

| Texte | Ce qu'il encadre | Qui est concerné | Ce qui a été vérifié |
| --- | --- | --- | --- |
| Loi n° 09-08 (Maroc), promulguée par le dahir n° 1-09-15 du 18 février 2009 | Le traitement des données personnelles ; autorité : CNDP | En particulier les responsables de traitement établis au Maroc ; les transferts à l'étranger sont encadrés | Texte du portail Adala consulté le 01/01/2027 |
| Loi n° 05-20 (Maroc), promulguée par le dahir n° 1-20-69 du 25 juillet 2020 | La cybersécurité ; autorité nationale : DGSSI | Administrations, collectivités, établissements et entreprises publics, autres personnes morales de droit public, infrastructures d'importance vitale, certains opérateurs et prestataires numériques | Texte du portail Adala consulté le 01/01/2027 |
| RGPD, règlement (UE) 2016/679 | Le traitement des données personnelles dans l'Union européenne | Organisations de l'Union, et dans certains cas organisations extérieures qui visent des personnes dans l'Union | Entré en vigueur en mai 2016, applicable depuis le 25 mai 2018 (article 99) |

**Ce que la loi n° 05-20 change pour le choix d'un CDE.** Les organismes qu'elle vise doivent classer leurs informations et leurs systèmes selon leur sensibilité (article 5). Les **données sensibles doivent être hébergées exclusivement sur le territoire national** (article 11). Confier à un prestataire un système d'information sensible suppose un contrat de droit marocain, avec des engagements sur la protection, l'audit et la réversibilité (article 12). Un décret plus récent, le n° 2-24-921 du 22 octobre 2024, précise le recours aux services Cloud. Les entités et infrastructures d'importance vitale qui ont des systèmes ou des données sensibles doivent passer par un **prestataire Cloud qualifié**. Son article 17 prévoit une exception temporaire si aucun service équivalent n'existe chez un prestataire qualifié, après une analyse des risques.

Un maître d'ouvrage public qui envisage une plateforme hébergée à l'étranger doit donc d'abord savoir si les données du projet sont sensibles au sens de cette loi.

> [Attention] Ce paragraphe résume des articles lus sur le portail du ministère de la Justice. Il ne dit pas si votre projet contient des données sensibles. Les modifications éventuelles de la loi et son décret d'application n° 2-21-406 n'ont pas été analysés. L'entrée en vigueur du décret n° 2-24-921 dépend d'un arrêté, à vérifier. À confirmer par le service juridique et la direction des systèmes d'information.

> [Attention] Un mot, deux sens. Dans la loi n° 09-08 et dans le RGPD, le « sous-traitant » est celui qui traite des données personnelles pour le compte d'un autre : l'hébergeur du CDE, par exemple. Ce n'est pas le sous-traitant de travaux. Le contrat doit dire lequel des deux il vise.

> [Exemple pédagogique] **Trois situations à porter au service juridique.**

| Situation | Question à poser |
| --- | --- |
| Cas A : photos hebdomadaires du chantier, avec des ouvriers reconnaissables | Peut-on les publier dans le CDE ? Combien de temps les garder ? |
| Cas B : le titulaire propose une plateforme hébergée hors du Maroc | Les schémas du poste sont-ils des données sensibles au sens de la loi n° 05-20 ? |
| CHU : un modèle d'essai contient le nom de patients sur des étiquettes de chambres | Pourquoi ces noms y sont-ils ? Ils n'ont aucune utilité dans une maquette : on les retire, et l'on fait vérifier la suite à donner |

# Schémas explicatifs

![Où placer l'EIR dans les pièces du marché (exemple à valider juridiquement)](schema:m13_hierarchie)

# Exemple simple

> [Exemple pédagogique] Clause de renvoi minimale, à valider juridiquement.

« Article X — Exigences d'information. Le titulaire produit et livre l'information du projet conformément au document « Exigences d'échange d'information (EIR) », version [n°] du [date], et à ses annexes [liste], qui font partie intégrante du présent marché. »

Sans cette clause, l'EIR n'est qu'un document d'information.

# Exemple professionnel

> [Exemple pédagogique] Jeu de clauses types pour le cas A. Toutes sont à valider par le service juridique ou des marchés du maître d'ouvrage ; les durées sont des exemples.

| N° | Objet | Clause type (exemple) |
| --- | --- | --- |
| C1 | Renvoi | L'EIR version [n°] et ses annexes [liste] font partie intégrante du marché, au rang [rang] des pièces constitutives. |
| C2 | BEP | Le titulaire remet un BEP dans un délai de [durée] après la notification. Après acceptation par le maître d'ouvrage, le BEP est intégré au marché. |
| C3 | Livraisons | Les livraisons d'information sont effectuées aux jalons définis au chapitre 13 de l'EIR, dans le CDE désigné. |
| C4 | Contrôle | Chaque livraison est contrôlée selon le chapitre 14 de l'EIR. Le rapport de contrôle est notifié au titulaire. |
| C5 | Non-conformités | Le titulaire corrige les non-conformités dans un délai de [durée]. Les conséquences d'un refus sont celles prévues à l'article [à définir] du CPS. |
| C6 | Réception | La réception de l'information au jalon DOE est une condition de [à définir : réception provisoire, levée des réserves...]. |
| C7 | Modifications | Toute modification de l'EIR par le maître d'ouvrage fait l'objet d'un avenant ou d'un ordre de service, selon le cadre réglementaire, avec évaluation de son impact. |
| C8 | Droits d'usage | Le maître d'ouvrage peut utiliser, modifier et transmettre les modèles et données livrés pour l'exploitation, la maintenance et les travaux ultérieurs de l'ouvrage. |
| C9 | Support faisant foi | En cas de divergence entre l'IFC et les plans visés, [à définir] fait foi. |
| C10 | Répercussion | Le titulaire transmet à ses sous-traitants et fournisseurs les exigences de l'EIR qui les concernent et répond de leurs livraisons. |
| C11 | Écarts du BEP | Tout écart du BEP par rapport à l'EIR est signalé dans une liste séparée. Il n'est applicable qu'après acceptation écrite du maître d'ouvrage. |
| C12 | CDE et archive | À la fin du marché, le titulaire remet les informations publiées, leurs métadonnées et l'historique des révisions, dans des formats ouverts, dans un délai de [durée]. Conservation : [durée]. |
| C13 | Sécurité et données personnelles | Les informations désignées comme sensibles ne sont accessibles qu'aux personnes autorisées par le maître d'ouvrage. Leur hébergement respecte [texte applicable à confirmer]. Les accès sont fermés au départ d'une personne. Les données personnelles ne servent qu'à l'exécution du marché. |

# Application sur un projet marocain

> [Exemple pédagogique]

**Cas A (siège administratif, maître d'ouvrage public).** Les clauses C1 à C13 sont insérées dans le CPS. Le BPU peut prévoir un article spécifique pour la production des livrables d'information, si le maître d'ouvrage souhaite les rémunérer distinctement ; à défaut, le CPS précise qu'ils sont inclus dans les prix. Choix à faire avec le service des marchés.

**Cas B (poste source générique).** S'y ajoutent : une clause de confidentialité et de sécurité de l'information (ouvrage d'infrastructure sensible), et une clause sur le format d'import en GMAO de l'exploitant, annexé au marché.

> [Pratique] Faire relire l'ensemble par le service juridique **avant** la publication de l'appel d'offres : une clause ajoutée après l'attribution coûte bien plus cher.

# Procédure étape par étape

1. Recenser les pièces du marché et leur ordre de priorité.
2. Fixer la version de l'EIR et de chaque annexe.
3. Rédiger la clause de renvoi (C1).
4. Rédiger les clauses BEP, livraisons, contrôle, non-conformités, réception (C2 à C6).
5. Traiter modifications, droits d'usage et support faisant foi (C7 à C9), puis répercussion, écarts du BEP, CDE et sécurité (C10 à C13).
6. Vérifier la cohérence avec le BPU (livrables rémunérés ou inclus).
7. Faire valider par le service juridique et des marchés.
8. Publier l'EIR, ses annexes et les fichiers IDS avec le dossier d'appel d'offres.

# Tableau récapitulatif

| Sujet | Où le traiter | Qui valide |
| --- | --- | --- |
| Exigences techniques | EIR et annexes | Maître d'ouvrage |
| Rang de l'EIR | CPS | Service juridique / marchés |
| Réception de l'information | EIR (critères) + CPS (effets) | Les deux |
| Conséquences des refus | CPS, cadre réglementaire | Service juridique / marchés |
| Modifications | CPS, cadre réglementaire | Service juridique / marchés |
| Droits d'usage | CPS | Service juridique |
| Rémunération des livrables | BPU | Service des marchés |
| Hébergement du CDE, données sensibles | CPS, EIR ch. 12 | Service juridique et DSI |
| Données personnelles | CPS | Service juridique |
| Archive et reprise en fin de marché | CPS (délais), EIR ch. 12 (formats) | Maître d'ouvrage |

# Erreurs fréquentes

1. Annexer l'EIR sans clause de renvoi dans le CPS.
2. Citer l'EIR sans version.
3. Mettre des pénalités dans l'EIR au lieu du CPS.
4. Oublier les droits d'usage des données.
5. Laisser ouverte la question du support faisant foi.
6. Modifier l'EIR en cours de marché sans procédure.
7. Citer des articles de textes réglementaires sans les avoir lus.
8. Oublier que le sous-traitant n'a pas de lien direct avec le maître d'ouvrage : sans clause de répercussion, ses données peuvent manquer.
9. Choisir une plateforme hébergée à l'étranger avant d'avoir vérifié si les données sont sensibles.
10. Laisser un écart du BEP sans réponse écrite.

# Bonnes pratiques

1. Le CPS renvoie, l'EIR détaille.
2. Versionner l'EIR et ses annexes, et citer les versions.
3. Faire valider les clauses par le juriste avant publication.
4. Publier les IDS avec le dossier d'appel d'offres.
5. Prévoir dès l'origine la procédure de modification.
6. Prévoir les droits d'usage pour l'exploitation.
7. Demander la liste des écarts du BEP sur une feuille séparée et répondre à chacun.
8. Associer la direction des systèmes d'information avant de publier la consultation.

# Exercice d'application

Le CPS d'un marché contient seulement : « Le titulaire devra fournir une maquette BIM. » Rédigez les clauses de remplacement pour le cas B, en signalant celles qui nécessitent une validation juridique particulière.

# Corrigé détaillé

**Clauses proposées (exemple pédagogique, à valider).**

1. Renvoi (C1) : l'EIR version 1.0 et ses annexes (matrice des exigences, matrice LOIN, dictionnaire, table de classification, fichiers IDS-ELE-001 et IDS-STR-002) font partie intégrante du marché.
2. BEP (C2), livraisons (C3), contrôle (C4).
3. Non-conformités (C5) : **validation juridique particulière**, car elle touche aux conséquences financières.
4. Réception (C6) : **validation juridique particulière**, car elle touche à la réception des travaux.
5. Droits d'usage (C8) : **validation juridique particulière** (propriété intellectuelle).
6. Répercussion (C10), écarts du BEP (C11), CDE et archive (C12).
7. Sécurité de l'information (C13) : diffusion restreinte des modèles du poste aux personnes désignées ; renvoi aux règles de l'exploitant ; lieu d'hébergement du CDE à vérifier au regard de la loi n° 05-20, l'ouvrage pouvant relever d'une infrastructure d'importance vitale. **Validation particulière** (sécurité et juridique).
8. Données GMAO : le format d'import de l'exploitant est annexé ; les identifiants d'actifs suivent sa codification.

Commentaire : la phrase initiale n'a aucun effet utile ; « maquette BIM » ne définit ni contenu, ni format, ni jalon, ni contrôle.

Barème sur 20 : renvoi versionné (4), couverture des sujets (8), signalement des validations juridiques (4), spécificités du cas B (4).

# Questions d'auto-évaluation

1. Un EIR annexé sans clause de renvoi est-il contractuel ? a) Oui ; b) Non, pas de façon certaine.
2. Où placer les conséquences financières d'un refus ?
3. Quel texte marocain relatif aux marchés publics est en vigueur depuis le 1er septembre 2023 ?
4. Ce module donne-t-il un avis juridique ?
5. Pourquoi prévoir les droits d'usage ?
6. Pourquoi une clause de répercussion est-elle nécessaire pour les sous-traitants ?
7. Que demande la loi n° 05-20 pour l'hébergement des données sensibles des organismes qu'elle vise ?
8. Dans la loi n° 09-08, l'hébergeur d'un CDE peut-il être un « sous-traitant » ?

**Réponses.** 1 b ; 2 dans le CPS, selon le cadre réglementaire ; 3 le décret n° 2-22-431 ; 4 non ; 5 pour exploiter et réutiliser les données après réception ; 6 parce qu'ils n'ont de contrat qu'avec le titulaire ; 7 un hébergement exclusivement sur le territoire national ; 8 oui, s'il traite des données personnelles pour le compte d'un autre.

# Résumé du module

- L'EIR n'a d'effet que par un **renvoi explicite et versionné** dans le CPS.
- L'EIR fixe les **critères techniques** ; le CPS fixe les **effets contractuels**.
- Sujets à traiter : BEP, livraisons, contrôle, non-conformités, réception, modifications, droits d'usage, support faisant foi, sécurité.
- Cotraitant et sous-traitant ont le même rôle dans la gestion de l'information, mais pas le même **lien contractuel** : d'où la clause de répercussion.
- L'hébergement du CDE, l'archive et les données personnelles se règlent **avant** la consultation.
- Cadre marocain : décret n° 2-22-431 (vérifié), lois n° 09-08 et n° 05-20 (texte consulté), CCAG-T (à vérifier), CPS et BPU du marché ; **validation juridique obligatoire**.

**Pièce à produire :** les clauses types de renvoi du projet de l'apprenant, annotées « à valider juridiquement ».

#! Références citées dans ce module

| Référence | Usage | Statut au 13/12/2026 |
| --- | --- | --- |
| ISO 19650-2:2018 | Commande d'information et passation | En vigueur, révision en cours |
| ISO 19650-5:2020 | Sécurité de l'information | Confirmée en 2025 |
| Information Protocol (UK BIM Framework) | Exemple d'annexe contractuelle | Non ouvert, à vérifier |
| Décret n° 2-22-431 (Maroc) | Marchés publics | Numéro et dates vérifiés ; articles non cités |
| CCAG-T (Maroc) | Marchés de travaux | Référence non vérifiée |
| Loi n° 09-08 (Maroc) | Données personnelles | Texte consulté sur Adala le 01/01/2027 ; modifications ultérieures non vérifiées |
| Loi n° 05-20 (Maroc) | Cybersécurité, hébergement | Texte consulté sur Adala le 01/01/2027 ; articles 1, 5, 11 et 12 résumés ; décret d'application non analysé |
| RGPD, règlement (UE) 2016/679 | Données personnelles dans l'Union | Article 99 relu sur le site de la CNIL le 01/01/2027 |
| Décret n° 2-24-921 (Maroc) | Prestataires Cloud qualifiés | Version française (BO n° 7380 du 20/02/2025) consultée par résumé le 01/01/2027 ; date d'entrée en vigueur à vérifier |
