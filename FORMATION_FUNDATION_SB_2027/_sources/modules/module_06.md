---
titre: Level of Information Need
sous_titre: Définir juste l'information nécessaire, objet par objet, usage par usage et jalon par jalon
version: "1.1 — échelles nationales, tableau de conversion, lien avec le TIDP"
fichier: Module_06_LOIN.docx
---

#! Fiche du module

| Rubrique | Contenu |
| --- | --- |
| Bloc | C. Structurer l'information |
| Durée | 6 heures |
| Niveau | Intermédiaire |
| Pièce du dossier de l'apprenant | Matrice LOIN du projet |
| Modèle associé | 02_TEMPLATES/Matrice_LOIN.xlsx (étape 7) |

# Objectifs pédagogiques

1. Expliquer le concept de niveau d'information nécessaire (LOIN) tel que le pose l'ISO 7817-1:2024.
2. Distinguer le LOIN des « LOD » commerciaux (LOD 100 à 500) et expliquer pourquoi l'EIR ne doit pas se limiter à un LOD.
3. Décrire un besoin d'information selon ses trois composantes : géométrie, information alphanumérique, documentation.
4. Construire une matrice LOIN par objet, usage, jalon et acteur.
5. Relier chaque ligne LOIN aux exigences (module 4) et aux propriétés du dictionnaire (module 8).

# Prérequis

Modules 4 et 5 : matrice des exigences et matrice des usages.

# Explication théorique approfondie

## D'où vient le LOIN

L'ISO 19650-1 demande que le niveau d'information nécessaire soit défini pour chaque livrable, sans le détailler. Le concept a d'abord été développé en Europe dans l'EN 17412-1:2020, puis repris au niveau international dans l'**ISO 7817-1:2024** (publiée en juin 2024), qui en fixe les concepts et principes.

> [Norme] ISO 7817-1:2024 : la norme décrit une méthode pour spécifier le niveau d'information nécessaire. Elle ne fixe aucun contenu par type d'objet : c'est à chaque maître d'ouvrage de définir ses besoins. Ce cours reformule ses concepts ; il ne cite pas ses articles, à lire dans le texte officiel.

> [Exemple pédagogique] **La même demande, avant et après.** Avant : « portes en LOD 300 ». Trois entreprises comprennent trois choses, et aucune ne pense au degré coupe-feu. Avec la méthode LOIN : « pour le contrôle réglementaire, au DOE, l'entreprise de menuiserie livre une porte en forme simple, avec son degré coupe-feu et son procès-verbal ». L'objectif, le jalon et l'acteur sont écrits ; il ne reste rien à deviner.

## Le principe : « juste assez, au bon moment »

Le LOIN repose sur une idée simple : **toute information produite doit servir un objectif**. Trop peu d'information empêche la décision ; trop d'information coûte cher à produire et à contrôler, et noie l'utilisateur. Le niveau nécessaire n'est donc pas une qualité absolue de la maquette : il dépend de **ce que l'on veut faire** de l'information.

> [Exemple pédagogique] **Le transformateur TR1, à trois moments (cas B).**

| Jalon | Juste assez | Trop | Pas assez |
| --- | --- | --- | --- |
| APD | Un volume à la bonne taille, à la bonne place | Les ailettes et les boulons | Un simple symbole en 2D : impossible de vérifier les distances |
| EXE | Volume, points d'ancrage, accès de maintenance | Le numéro de série, encore inconnu | Aucun ancrage : le massif ne peut pas être dimensionné |
| Réception | Données réelles, numéro de série, procès-verbaux | La modélisation de l'intérieur de la cuve | Les valeurs du catalogue au lieu de celles de la plaque |

## Les prérequis d'une spécification LOIN

Avant de dire « quoi », on fixe le cadre. La norme pose quatre prérequis, que le cours traduit ainsi :

- **L'objectif** : quel usage (module 5) l'information sert-elle ?
- **Le jalon** : à quelle livraison l'information est-elle attendue ?
- **L'acteur** : qui produit l'information et qui la reçoit ?
- **L'objet** : de quel élément parle-t-on (porte, poutre, transformateur, CTA) ?

Le même objet a donc plusieurs lignes LOIN : une porte n'a pas les mêmes besoins pour la vérification des surfaces en APD et pour la maintenance au DOE.

> [Exemple pédagogique] **Une porte, deux lignes LOIN (cas A).**

| Prérequis | Ligne 1 | Ligne 2 |
| --- | --- | --- |
| Objectif | Vérifier les largeurs de passage | Planifier les contrôles incendie |
| Jalon | APD | DOE |
| Acteur | Architecte vers direction de projet | Lot menuiseries vers service patrimoine |
| Objet | Porte | Porte |
| Conséquence | La géométrie compte, le degré est prévisionnel | La géométrie reste simple, le degré réel et le procès-verbal comptent |

## Les trois composantes

**1. L'information géométrique.** Elle se décrit par cinq aspects :

- **le niveau de détail** : simple volume englobant ou forme détaillée ;
- **la dimensionnalité** : 0D (un point), 1D, 2D ou 3D ;
- **la localisation** : absolue (géoréférencée) ou relative à un autre objet ;
- **l'apparence** : symbolique ou réaliste ;
- **le comportement paramétrique** : la forme peut-elle être modifiée par paramètres ?

**2. L'information alphanumérique.** Elle se décrit par :

- **l'identification** : nom, type, code ;
- **le contenu informationnel** : la liste des propriétés exigées, qui renvoie au dictionnaire (module 8).

**3. La documentation.** Fiches techniques, procès-verbaux d'essais, notices, certificats, garanties : tout ce qui n'est pas porté par l'objet lui-même mais lui est lié.

> [Exemple pédagogique] **Les trois composantes d'un groupe électrogène du CHU, à la réception.**

| Composante | Besoin | Raison |
| --- | --- | --- |
| Géométrie | Volume 3D englobant, placé dans le local, avec la zone d'accès ; aucun paramétrage exigé | Vérifier que l'on peut sortir le groupe pour le remplacer |
| Alphanumérique | Puissance maximale, fabricant, numéro de série, identifiant d'actif (EX-ELE-101) | Créer la fiche dans la GMAO |
| Documentation | Notice, procès-verbal d'essais | Entretenir et justifier les essais |

Ici, la donnée la plus chère à modéliser, la géométrie détaillée du moteur, est justement celle dont personne n'a besoin.

## LOIN et LOD : pourquoi il ne faut pas confondre

Les « LOD 100, 200, 300, 350, 400, 500 » sont des échelles commerciales, issues de publications américaines et reprises sous différentes formes. Elles ne sont pas définies par l'ISO 19650 ni par l'ISO 7817-1. Leur défaut : elles fixent un niveau global, identique pour toutes les informations d'un objet, alors qu'un maître d'ouvrage a besoin d'une géométrie simple et de données très riches pour un équipement à maintenir, ou l'inverse pour une façade.

> [Pratique] Un EIR peut citer une échelle LOD comme repère de discussion, mais l'exigence contractuelle doit être formulée en composantes LOIN : quelle géométrie, quelles propriétés, quels documents.

**Le même mot, des sens différents.** Selon le pays et le guide, l'échelle est notée par des chiffres (100 à 500) ou par des lettres (A à G dans la série italienne UNI 11337-4), avec des définitions qui ne se correspondent pas. « LOD D » ou « LOD 300 » dans un contrat ouvre donc une discussion au lieu de la fermer. Quand un titulaire propose une échelle, demandez-lui de la traduire :

| Question à poser | Réponse à obtenir |
| --- | --- |
| Quelle forme, avec quelle fidélité ? | « Encombrement exact et zones de maintenance, sans détail interne » |
| Quelles données ? | Liste de propriétés du dictionnaire |
| Quels documents ? | Liste nommée, avec le moyen de les relier à l'objet |
| Pour quel usage et quel jalon ? | Une ligne de la matrice LOIN |

> [Exemple pédagogique] Une pompe, au DOE, pour la maintenance. Géométrie : un volume simple à la bonne place, avec l'espace de démontage. Données : fabricant, référence, numéro de série, mise en service, fin de garantie. Documents : notice et procès-verbal de mise en service. Sur une échelle unique, cette pompe serait « faible » en géométrie et « élevée » en données : aucun niveau global ne la décrit.

## Le LOIN dans le planning de livraison

La matrice LOIN dit ce qui est nécessaire ; le TIDP (module 2) dit qui le livrera et quand. Chaque ligne du TIDP cite l'identifiant LOIN de ce qu'elle contient. On obtient ainsi deux contrôles simples : une ligne LOIN absente de tous les TIDP ne sera pas livrée ; une ligne de TIDP sans LOIN annonce une production que personne n'a demandée.

> [Exemple pédagogique] **Le contrôle dans les deux sens (cas A).** La matrice contient LOIN-ARC-01 pour les portes au DOE. Le TIDP du lot menuiseries ne la cite pas : la donnée ne sera pas livrée, on le signale avant d'accepter le planning. Dans l'autre sens, le TIDP du lot CVC annonce « nuage de points des locaux techniques » sans identifiant LOIN : soit un besoin a été oublié, soit cette production n'a pas lieu d'être.

## Ce que le LOIN n'est pas

- Ce n'est pas un niveau d'avancement du projet.
- Ce n'est pas un niveau de précision des mesures (la tolérance de position est une exigence distincte, à écrire si elle compte).
- Ce n'est pas une liste de logiciels.

> [Exemple pédagogique] **La tolérance, à part.** Pour les massifs du poste source, le LOIN dit : « 3D, forme réelle, position relative aux axes des portiques ». Il ne dit pas si un écart de 5 mm ou de 50 mm est admis. Si cet écart compte pour la pose de la charpente, une exigence séparée l'écrit, avec une valeur fixée par le bureau d'études.

# Schémas explicatifs

![Le LOIN : un cadre (objet, usage, jalon, acteur) et trois composantes](schema:m06_loin)

# Exemple simple

> [Exemple pédagogique]

Une porte coupe-feu dans un bâtiment administratif, pour l'usage « contrôles réglementaires » au jalon DOE :

| Composante | Besoin |
| --- | --- |
| Géométrie | 3D, forme simplifiée (cadre + vantail), localisation dans le mur, apparence symbolique, pas de comportement paramétrique exigé |
| Alphanumérique | Identification : type de porte ; contenu : degré coupe-feu (Pset_DoorCommon.FireRating), sortie de secours (Pset_DoorCommon.FireExit) |
| Documentation | Procès-verbal de classement au feu du bloc-porte |

On voit que la géométrie peut rester simple : le contrôle réglementaire repose sur la propriété et le PV, pas sur le dessin de la quincaillerie.

# Exemple professionnel

> [Exemple pédagogique] Extrait d'une matrice LOIN. Les propriétés citées existent dans les gabarits IFC 4.3 (vérifiés avec IfcOpenShell) ; les besoins sont des exemples à adapter.

| ID LOIN | Objet (IFC) | Usage | Jalon | Producteur | Géométrie | Alphanumérique | Documentation | Exigence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| LOIN-ARC-01 | Porte (IfcDoor) | Contrôles réglementaires | DOE | Entreprise menuiserie | 3D simplifiée, localisée | FireRating, FireExit | PV de classement | EX-ARC-001 |
| LOIN-ARC-02 | Espace (IfcSpace) | Conception, surfaces | APD | Architecte | 3D volume, localisé par niveau | Name, NetPlannedArea | Aucune | EX-ARC-010 |
| LOIN-STR-01 | Poutre (IfcBeam) | Quantification | APD | BET structure | 3D section réelle | LoadBearing, StrengthClass | Aucune | EX-STR-001 |
| LOIN-STR-02 | Poutre (IfcBeam) | DOE | Réception | Entreprise GO | 3D telle que construite | idem + classe d'exposition (ExposureClass) | Fiches de contrôle béton | EX-STR-001 |
| LOIN-CVC-01 | CTA (IfcUnitaryEquipment, AIRHANDLER) | Maintenance | DOE | Entreprise CVC | 3D encombrement + zones d'accès | Manufacturer, ModelReference, SerialNumber, InstallationDate | Notice, fiche technique, PV de mise en service | EX-CVC-001 |
| LOIN-ELE-01 | Transformateur (IfcTransformer, VOLTAGE) | GMAO | Réception | Entreprise électricité | 3D encombrement | PrimaryVoltage, SecondaryVoltage, MaximumApparentPower, TransformerVectorGroup, SerialNumber, AssetIdentifier | PV d'essais, notice, certificat | EX-ELE-001 |

> [Pratique] La colonne « Exigence » rend la matrice traçable : chaque ligne LOIN doit renvoyer à une exigence EX-xxx, et chaque propriété au dictionnaire. Une ligne LOIN sans exigence est une information que personne n'a demandée.

# Application sur un projet marocain

> [Exemple pédagogique] Cas A et cas B, fictifs.

**Cas A (siège administratif).** Le maître d'ouvrage public prévoit une réception avec dossier des ouvrages exécutés. Le LOIN au DOE privilégie : les équipements techniques (données de maintenance), les portes coupe-feu (contrôles de la protection civile) et les espaces (inventaire patrimonial). Les éléments de second œuvre décoratif restent en géométrie simple sans propriétés exigées.

**Cas B (poste source HT/MT générique).** Les équipements HT et MT portent l'essentiel du besoin : caractéristiques assignées, identifiant d'actif, documents d'essais. Le génie civil (massifs, caniveaux, bâtiment de commande) a besoin de géométrie fiable pour la coordination avec les équipements, mais de peu de données alphanumériques après réception.

> [Pratique] Pour un exploitant de réseau électrique, la documentation (PV d'essais, certificats) a souvent plus de valeur que la géométrie détaillée. Le LOIN doit le dire explicitement.

# Procédure étape par étape

1. Partir de la matrice des usages (module 5) : un usage retenu par ligne de travail.
2. Lister les objets concernés par chaque usage (avec leur classe IFC, module 7).
3. Pour chaque couple objet-usage, fixer le jalon et les acteurs (producteur, destinataire).
4. Décrire la géométrie par les cinq aspects, au minimum nécessaire.
5. Lister les propriétés alphanumériques, avec renvoi au dictionnaire (module 8).
6. Lister les documents liés attendus.
7. Rattacher chaque ligne à une exigence EX-xxx et donner un identifiant LOIN-DOM-NN.
8. Faire relire par les futurs utilisateurs (exploitant, économiste) : chaque information doit avoir un utilisateur.
9. Supprimer ce qui n'a pas d'utilisateur.
10. À la réception des TIDP, vérifier que chaque ligne LOIN du jalon y est citée avec une date et un responsable.

# Tableau récapitulatif

| Élément | Question | Exemple |
| --- | --- | --- |
| Objectif | Pour quoi faire ? | Maintenance |
| Jalon | Quand ? | DOE |
| Acteur | Qui produit, qui reçoit ? | Entreprise CVC → exploitant |
| Objet | De quoi parle-t-on ? | CTA (IfcUnitaryEquipment, AIRHANDLER) |
| Géométrie | Quelle forme, quelle position ? | Encombrement + zones d'accès |
| Alphanumérique | Quelles propriétés ? | Fabricant, référence, n° de série |
| Documentation | Quels documents liés ? | Notice, PV de mise en service |

# Erreurs fréquentes

1. Écrire « LOD 400 pour toute la maquette » au lieu de décrire des besoins.
2. Exiger une géométrie détaillée là où seules les données comptent.
3. Oublier la documentation, alors qu'elle conditionne souvent la réception.
4. Définir un LOIN unique pour tous les jalons.
5. Lister des propriétés qui n'existent ni dans l'IFC ni dans le dictionnaire du maître d'ouvrage.
6. Confondre niveau d'information et précision de position.
7. Reprendre une échelle de LOD étrangère en croyant qu'elle vient de l'ISO 19650.

# Bonnes pratiques

1. Une ligne LOIN = un objet, un usage, un jalon, un producteur.
2. Décrire la géométrie au minimum nécessaire.
3. Renvoyer chaque propriété au dictionnaire.
4. Identifier chaque ligne (LOIN-DOM-NN) et la rattacher à une exigence.
5. Faire valider par les utilisateurs finaux.
6. Réviser la matrice à chaque jalon si les usages changent.
7. Faire citer les identifiants LOIN dans les TIDP.

# Exercice d'application

Pour le cas B, rédigez trois lignes LOIN : (a) un transformateur HT/MT au jalon réception pour l'usage GMAO ; (b) une semelle de fondation de portique au jalon EXE pour l'usage coordination ; (c) un élément de charpente métallique au jalon APD pour l'usage quantification. Précisez les trois composantes et l'exigence associée.

# Corrigé détaillé

| ID | Objet | Usage, jalon | Géométrie | Alphanumérique | Documentation | Exigence |
| --- | --- | --- | --- | --- | --- | --- |
| LOIN-ELE-01 | IfcTransformer, VOLTAGE | GMAO, réception | 3D encombrement, localisé dans le poste | PrimaryVoltage, SecondaryVoltage, MaximumApparentPower, TransformerVectorGroup (Pset_TransformerTypeCommon) ; Manufacturer ; SerialNumber ; AssetIdentifier (Pset_ConstructionOccurence) | PV d'essais, notice, certificat | EX-ELE-001 |
| LOIN-STR-03 | IfcFooting, PAD_FOOTING | Coordination, EXE | 3D forme réelle, localisation absolue | Type (PredefinedType), LoadBearing (Pset_FootingCommon) | Plan de coffrage | EX-STR-010 |
| LOIN-STR-04 | IfcMember | Quantification, APD | 3D section réelle | Matériau (acier), Span (Pset_MemberCommon) | Aucune | EX-STR-011 |

Commentaires : (a) la géométrie reste simple, la valeur est dans les données et les documents ; (b) la localisation absolue est indispensable car la coordination avec les ancrages d'équipements en dépend ; (c) le matériau et la portée suffisent au métré en APD. Les lignes (b) et (c) sont contrôlées par le fichier IDS-STR-002 du dossier 04_IDS.

Barème : cadre complet (4), géométrie proportionnée (4), propriétés existantes (6), documentation (3), traçabilité (3).

# Questions d'auto-évaluation

1. Quelle norme internationale fixe les concepts du LOIN ? a) ISO 7817-1:2024 ; b) ISO 16739-1.
2. Les échelles « LOD 100 à 500 » sont-elles définies par l'ISO 19650 ? a) Oui ; b) Non.
3. Citez les trois composantes d'un LOIN.
4. Un même objet peut-il avoir plusieurs lignes LOIN ? a) Non ; b) Oui, une par usage et jalon.
5. Les PV d'essais relèvent de quelle composante ?
6. Que signale une ligne LOIN qui n'apparaît dans aucun TIDP ?

**Réponses.** 1 a ; 2 b ; 3 géométrie, alphanumérique, documentation ; 4 b ; 5 documentation ; 6 une information exigée que personne n'a prévu de livrer.

# Résumé du module

- Le LOIN spécifie **l'information juste nécessaire** à un objectif, selon l'ISO 7817-1:2024.
- Il se fixe pour un **objet**, un **usage**, un **jalon** et des **acteurs**.
- Trois composantes : **géométrie** (détail, dimensionnalité, localisation, apparence, comportement), **alphanumérique** (identification, contenu), **documentation**.
- Les « LOD » commerciaux ne remplacent pas un LOIN.
- Chaque ligne LOIN renvoie à une exigence et chaque propriété au dictionnaire ; les **TIDP** citent les lignes LOIN.

**Pièce à produire :** la matrice LOIN du projet de l'apprenant.

#! Références citées dans ce module

| Référence | Usage | Statut au 13/12/2026 |
| --- | --- | --- |
| ISO 7817-1:2024 | Concepts du LOIN | Publiée en juin 2024 |
| ISO 19650-1:2018 | Exigence de définir le niveau d'information nécessaire | En vigueur, révision en cours |
| ISO 16739-1:2024 (IFC 4.3) | Classes et propriétés citées | En vigueur |
| UNI 11337-4 (Italie) | Exemple d'échelle nationale notée par lettres | Cité pour information ; texte et édition en vigueur non vérifiés |
