---
titre: Classes, types et classifications
sous_titre: Distinguer classe IFC, système de classification, code BPU et identifiant d'actif
version: "1.1 — nom de fichier, classification d'objet et classification de conteneur"
fichier: Module_07_Classifications.docx
---

#! Fiche du module

| Rubrique | Contenu |
| --- | --- |
| Bloc | C. Structurer l'information |
| Durée | 5 heures |
| Niveau | Intermédiaire |
| Pièce du dossier de l'apprenant | Table de classification du projet (quatre champs séparés) |
| Modèle associé | 02_TEMPLATES/Table_Classification.xlsx (étape 7) |

# Objectifs pédagogiques

1. Distinguer la **classe IFC**, le **type prédéfini**, le **code de classification**, le **code article BPU** et l'**identifiant d'actif GMAO**.
2. Expliquer le rôle de l'ISO 12006-2 et la place des systèmes Uniclass, OmniClass et Uniformat.
3. Choisir un système de classification adapté au projet et l'écrire dans l'EIR.
4. Lire un code Uniclass 2015 et vérifier son statut sur le site officiel.
5. Concevoir une table où chaque information occupe son propre champ.

# Prérequis

Module 6 : matrice LOIN. Notions sur le schéma IFC (module 2).

# Explication théorique approfondie

## Quatre questions différentes

Devant un transformateur posé dans un poste, quatre questions se posent, et chacune a sa réponse propre :

- **Qu'est-ce que c'est, pour le logiciel ?** La classe IFC (IfcTransformer) et son type prédéfini (VOLTAGE). C'est la structure du fichier d'échange.
- **Dans quelle famille le range-t-on ?** Le code de classification (par exemple Uniclass 2015). C'est un langage commun pour trier, rechercher, mesurer.
- **Sur quelle ligne du marché est-il payé ?** Le code article du bordereau des prix unitaires (BPU). Il appartient au marché.
- **Comment l'exploitant le suit-il ?** L'identifiant d'actif dans la GMAO. Il appartient au maître d'ouvrage.

> [Pratique] Règle du cours : ces quatre informations restent **dans des champs distincts**. Les fusionner (« TR-PS-Pr_60_70_36_30-art. 4.2 ») rend le contrôle automatique impossible et fait dépendre la maquette d'un seul marché.

## Classe IFC et type prédéfini

Le schéma IFC 4.3 (ISO 16739-1:2024) définit des classes d'objets : IfcWall, IfcDoor, IfcBeam, IfcColumn, IfcFooting, IfcMember, IfcTransformer, IfcUnitaryEquipment, IfcElectricDistributionBoard... Beaucoup ont un attribut **PredefinedType** qui précise la nature : IfcFooting PAD_FOOTING ou STRIP_FOOTING, IfcUnitaryEquipment AIRHANDLER, IfcTransformer VOLTAGE.

La classe IFC n'est pas une classification au sens de l'ISO 12006-2 : c'est un type de données. Un objet mal classé (un transformateur exporté en IfcBuildingElementProxy) perd ses gabarits de propriétés et échappe aux contrôles.

> [Norme] Les valeurs de PredefinedType citées dans ce cours ont été vérifiées dans le schéma IFC4X3_ADD2 chargé par IfcOpenShell 0.9.0.

> [Exemple pédagogique] **Ce que change une mauvaise classe (cas B).** L'entreprise exporte TR1 en IfcTransformer de type VOLTAGE et TR2 en IfcBuildingElementProxy nommé « Transformateur TR2 ». À l'écran, les deux se ressemblent. Mais l'IDS cherche les IfcTransformer : il contrôle TR1 et **ne voit pas** TR2. Le rapport peut donc être vert alors qu'un transformateur manque. C'est pourquoi le cours ajoute toujours une règle « aucun objet générique » et compare le nombre d'objets trouvés au nombre attendu.

## L'ISO 12006-2 : un cadre, pas une liste

L'**ISO 12006-2:2015** (confirmée en 2026) fixe un cadre pour organiser l'information sur la construction : elle définit des classes de concepts (ouvrages, espaces, éléments, systèmes, produits, activités...). Elle ne donne aucun code. Les systèmes nationaux comme Uniclass 2015 se construisent sur ce cadre.

> [Exemple pédagogique] **Ranger le CHU dans les classes de concepts.** L'hôpital est un ouvrage ; un bloc opératoire, un espace ; un mur, un élément ; la distribution d'air, un système ; la CTA livrée par un fabricant, un produit. La norme donne ces tiroirs. Uniclass, elle, colle un code sur chaque tiroir.

## Les systèmes de classification

- **Uniclass 2015** (NBS, Royaume-Uni) : tables structurées par préfixe (EF éléments/fonctions, Ss systèmes, Pr produits, SL espaces, etc.), mises à jour régulièrement, consultables gratuitement sur uniclass.thenbs.com. C'est le système du UK BIM Framework.
- **OmniClass** (Amérique du Nord) : tables numérotées, également construites sur l'ISO 12006-2.
- **Uniformat** (Amérique du Nord) : classification par éléments fonctionnels, utilisée pour l'estimation.

> [Norme] Ce cours ne cite **que des codes Uniclass vérifiés un par un** sur le site officiel le 13/12/2026 (liste dans _sources/uniclass_verifies.yaml). Aucun code OmniClass ou Uniformat n'est cité : ils n'ont pas été vérifiés.

> [Exemple pédagogique] **Système ou produit ? Le cas du transformateur.** En conception, on ne connaît pas encore le modèle : on classe le système, Ss_70_20_25_89 (systèmes de transformateurs de transport et de distribution). À la réception, on connaît l'appareil posé : on classe le produit, Pr_60_70_36_30 pour un transformateur immergé ou Pr_60_70_36_24 pour un transformateur sec. L'EIR précise donc la table attendue à chaque jalon.

## Lire un code Uniclass

Un code Uniclass se lit de gauche à droite, du général au particulier : Ss_70_20_25_89 se lit « Systèmes (Ss) → groupe 70 → sous-groupe 20 → section 25 → objet 89 ». Les titres officiels sont en anglais. Les tables évoluent : un code peut être déclaré **non en usage** et remplacé.

Exemple vérifié : **EF_20_20 « Beams »** est marqué non en usage dans la table Elements/functions ; il renvoie vers les systèmes de poutres Ss_20_20_75. Citer un code sans vérifier son statut, c'est risquer d'exiger un code mort.

## Le code BPU

Le BPU du marché public marocain liste les prix unitaires par article. Son numérotage est propre à chaque marché. Relier les objets de la maquette aux articles du BPU est utile pour les métrés (usage 6), mais le code article ne peut pas être imposé dans l'EIR tant que le BPU n'existe pas.

> [Pratique] Dans les gabarits du cours, la colonne BPU porte la mention « à renseigner depuis le BPU du marché ». Le lien objet-article se fait par une propriété du dictionnaire du maître d'ouvrage, distincte du code de classification.

> [Exemple pédagogique] **Rapprocher les portes de la maquette et le bordereau (cas A).** La maquette contient 312 portes, dont 84 coupe-feu. Le bordereau a deux articles, un pour les portes courantes, un pour les portes coupe-feu. Si chaque porte porte le code de son article, un tri donne aussitôt 228 et 84. Sans code, quelqu'un compte sur les plans. Les numéros d'articles ne figurent pas ici : ils viennent du BPU du marché. Les quantités sont fictives.

## L'identifiant d'actif GMAO

L'identifiant d'actif est attribué par le maître d'ouvrage ou son exploitant, selon sa propre codification. L'IFC 4.3 fournit une propriété adaptée : **Pset_ConstructionOccurence.AssetIdentifier** (vérifiée dans les gabarits IFC 4.3). L'EIR fixe le **format** de l'identifiant (par exemple un motif contrôlable par IDS), pas sa valeur.

## Où porter la classification dans l'IFC

L'IFC prévoit un mécanisme dédié : une **référence de classification** (IfcClassificationReference) rattachée à l'objet, avec le nom du système (IfcClassification). Un IDS peut contrôler ce rattachement par sa facette « classification » (module 10). Écrire le code dans une propriété libre ou dans le nom de l'objet empêche ce contrôle.

> [Exemple pédagogique] **Bon et mauvais emplacement, pour la porte P01 du cas A.** Mauvais : l'objet s'appelle « Porte Ss_25_30_20_39 bureau ». L'IDS cherche une classification et n'en trouve pas ; un logiciel de tri ne voit qu'un nom. Bon : l'objet s'appelle « P01 » et une référence de classification lui est rattachée, avec le système « Uniclass 2015 » et le code Ss_25_30_20_39. On peut alors filtrer toutes les portes battantes, même si leur nom change.

## Classer un objet, nommer un fichier : deux sujets

La classification range un **objet** dans une famille. Le nom de fichier identifie un **conteneur d'information**. Les deux emploient des codes, et on les confond souvent.

| | Classification d'un objet | Nom d'un fichier |
| --- | --- | --- |
| Répond à | « De quelle famille est cet objet ? » | « Quel est ce fichier, qui l'a produit, pour quelle partie de l'ouvrage ? » |
| Système | Uniclass, OmniClass ou système du maître d'ouvrage | Convention de nommage du projet |
| Exemple | Un code de la table Ss sur un mur | ADM01-BET-ZZ-XX-M3-CVC-0001 |
| Où elle est portée | IfcClassificationReference | Nom du fichier dans le CDE |
| Où l'écrire dans l'EIR | Chapitre 9 | Chapitre 12 |

> [Exemple pédagogique] Nom fictif lu champ par champ : projet ADM01, émetteur BET, tous volumes (ZZ), niveau sans objet (XX), maquette 3D (M3), discipline CVC, numéro 0001. Le tiret sépare les champs : il ne doit donc jamais apparaître à l'intérieur d'un champ. On écrit « BATA », pas « BAT-A ».

La révision et l'état ne se mettent pas dans le nom : ce sont des métadonnées du CDE (module 2). Si le nom change à chaque révision, tous les liens entre les fichiers se rompent.

> [Norme] L'ISO 19650-2 demande que le CDE permette d'attribuer à chaque conteneur une révision, un état **et une classification**. Il existe donc aussi une classification du conteneur : elle dit de quoi parle le fichier, pas ce que contient chaque objet. Le projet peut employer le même système pour les deux, à condition de dire quelle table sert à quoi. Reformulation d'après le guide britannique sur le CDE, à vérifier dans le texte officiel.

# Schémas explicatifs

![Quatre informations, quatre champs distincts](schema:m07_champs)

# Exemple simple

> [Exemple pédagogique]

Une porte de bureau battante :

| Champ | Valeur | Origine |
| --- | --- | --- |
| Classe IFC | IfcDoor, PredefinedType DOOR | Schéma IFC 4.3 |
| Classification | Ss_25_30_20_39 « Hinged doorset systems » | Uniclass 2015, vérifié le 13/12/2026 |
| Code article BPU | à renseigner depuis le BPU du marché | Marché |
| Identifiant d'actif | non exigé (porte non maintenue en GMAO dans cet exemple) | Maître d'ouvrage |

# Exemple professionnel

> [Exemple pédagogique] Table de classification extraite du cas A et du cas B. Codes Uniclass vérifiés sur uniclass.thenbs.com le 13/12/2026 ; formats d'identifiants inventés pour l'exercice.

| Objet | Classe IFC | Type prédéfini | Classification (Uniclass 2015) | Titre officiel | Code BPU | Identifiant d'actif (format) |
| --- | --- | --- | --- | --- | --- | --- |
| Mur porteur béton armé | IfcWall | STANDARD | Ss_25_10_32_70 | Reinforced concrete wall structure systems | à renseigner depuis le BPU du marché | non exigé |
| Poutre béton armé | IfcBeam | BEAM | Ss_20_20_75_70 | Reinforced concrete beam systems | à renseigner depuis le BPU du marché | non exigé |
| Poteau béton armé | IfcColumn | COLUMN | Ss_20_30_75_70 | Reinforced concrete column systems | à renseigner depuis le BPU du marché | non exigé |
| Porte battante | IfcDoor | DOOR | Ss_25_30_20_39 | Hinged doorset systems | à renseigner depuis le BPU du marché | non exigé |
| Transformateur HT/MT (système) | IfcTransformer | VOLTAGE | Ss_70_20_25_89 | Transmission and distribution power transformer systems | à renseigner depuis le BPU du marché | PS-XXX-TR-NNN |
| Transformateur immergé (produit) | IfcTransformer | VOLTAGE | Pr_60_70_36_30 | High-voltage liquid-immersed power transformers | à renseigner depuis le BPU du marché | PS-XXX-TR-NNN |
| Transformateur sec (produit) | IfcTransformer | VOLTAGE | Pr_60_70_36_24 | High-voltage dry-type power transformers | à renseigner depuis le BPU du marché | PS-XXX-TR-NNN |

> [Pratique] Un même objet peut porter un code « système » (Ss) et un code « produit » (Pr) : l'EIR doit dire quelle table est exigée, à quel jalon. Le cours propose Ss en conception et Pr à la réception, quand le produit réel est connu.

# Application sur un projet marocain

> [Exemple pédagogique]

Au Maroc, aucun système national de classification BIM n'est imposé à ce jour à notre connaissance (point à vérifier auprès des maîtres d'ouvrage concernés). Trois options s'offrent au maître d'ouvrage :

1. **Adopter Uniclass 2015** : complet, gratuit, maintenu, mais en anglais.
2. **Créer une classification propre**, construite sur le cadre de l'ISO 12006-2 et alignée sur la structure de ses BPU types.
3. **Combiner** : Uniclass pour les objets, classification propre pour les lots et articles.

Le cours utilise l'option 3 dans ses exemples : Uniclass dans le champ classification, et un système fictif « CLASSIF_MOA_EXEMPLE » (motif ARC-MUR-NN) pour montrer un système propre contrôlé par IDS (fichier IDS-GEN-001).

**Cas B.** L'exploitant d'un réseau électrique dispose généralement déjà d'une codification de ses actifs. L'EIR doit la reprendre telle quelle pour l'identifiant d'actif et ne pas en inventer une autre.

# Procédure étape par étape

1. Lister les objets de la matrice LOIN.
2. Attribuer à chacun sa classe IFC et son type prédéfini (vérifier dans le schéma IFC 4.3).
3. Choisir le système de classification et sa version (date de la table).
4. Rechercher chaque code sur le site officiel ; noter le titre exact et le statut (en usage ou non).
5. Prévoir la colonne BPU, vide, avec la mention « à renseigner depuis le BPU du marché ».
6. Récupérer auprès de l'exploitant le format de ses identifiants d'actifs.
7. Écrire dans l'EIR : système, version, mécanisme IFC (référence de classification), jalon d'exigibilité.
8. Traduire en règles IDS : facette classification et motif d'identifiant.

# Tableau récapitulatif

| Information | Qui la définit | Où dans l'IFC | Contrôle |
| --- | --- | --- | --- |
| Classe IFC + type | Schéma IFC | Entité et PredefinedType | IDS facette entity |
| Classification | Système choisi (ex. Uniclass) | IfcClassificationReference | IDS facette classification |
| Code BPU | Marché | Propriété du dictionnaire du MOA | Revue ou IDS (présence) |
| Identifiant d'actif | Maître d'ouvrage / exploitant | Pset_ConstructionOccurence.AssetIdentifier | IDS (motif) |

# Erreurs fréquentes

1. Confondre classe IFC et classification.
2. Exporter des équipements en IfcBuildingElementProxy.
3. Citer un code Uniclass de mémoire, sans vérifier titre et statut.
4. Fusionner classification, BPU et identifiant dans un même champ.
5. Exiger un code BPU dans l'EIR avant que le BPU existe.
6. Inventer une codification d'actifs différente de celle de l'exploitant.
7. Ne pas préciser la version de la table de classification.
8. Glisser un code de classification d'objet dans le nom du fichier.
9. Écrire la révision dans le nom du fichier au lieu d'utiliser la métadonnée prévue.

# Bonnes pratiques

1. Quatre informations, quatre champs.
2. Vérifier chaque code sur la source officielle et dater la vérification.
3. Préciser système, table et version dans l'EIR.
4. Porter la classification par une référence de classification IFC.
5. Reprendre la codification d'actifs existante de l'exploitant.
6. Contrôler par IDS : facette classification et motif d'identifiant.
7. Fixer le séparateur des noms de fichiers et interdire ce caractère dans les champs.

# Exercice d'application

Un BET vous transmet la table suivante. Identifiez les erreurs et proposez une version corrigée.

| Objet | Classe IFC | Classification |
| --- | --- | --- |
| Poutre BA | IfcBuildingElementProxy | EF_20_20 |
| Transformateur | IfcTransformer | TR-PS-01 / art. 4.2 |
| Porte | IfcDoor | Porte bois |

# Corrigé détaillé

1. **Poutre BA.** La classe IfcBuildingElementProxy est un objet générique : il faut IfcBeam, type BEAM. Le code EF_20_20 « Beams » est **non en usage** dans Uniclass ; le site renvoie vers Ss_20_20_75, et le code vérifié des systèmes de poutres en béton armé est Ss_20_20_75_70.
2. **Transformateur.** Le champ classification mélange un identifiant d'actif (TR-PS-01) et un article de BPU (art. 4.2). Correction : classification Ss_70_20_25_89 (ou Pr_60_70_36_30 si l'on classe le produit immergé) ; identifiant d'actif dans Pset_ConstructionOccurence.AssetIdentifier au format fixé par l'exploitant ; code BPU dans une propriété distincte, à renseigner depuis le BPU du marché.
3. **Porte.** « Porte bois » est une description, pas un code. Correction : Ss_25_30_20_39 si la porte est battante ; le matériau se porte dans une autre information.

| Objet | Classe IFC | Type | Classification | BPU | Identifiant d'actif |
| --- | --- | --- | --- | --- | --- |
| Poutre BA | IfcBeam | BEAM | Ss_20_20_75_70 | à renseigner depuis le BPU du marché | non exigé |
| Transformateur | IfcTransformer | VOLTAGE | Ss_70_20_25_89 | à renseigner depuis le BPU du marché | selon format de l'exploitant |
| Porte | IfcDoor | DOOR | Ss_25_30_20_39 | à renseigner depuis le BPU du marché | non exigé |

Barème : classe IFC (4), statut du code (4), séparation des champs (8), justification (4).

# Questions d'auto-évaluation

1. IfcTransformer est-il un code de classification ? a) Oui ; b) Non, c'est une classe IFC.
2. L'ISO 12006-2 donne-t-elle des codes ? a) Oui ; b) Non, un cadre.
3. Que signifie le préfixe Pr dans Uniclass 2015 ?
4. Le code EF_20_20 est-il en usage ?
5. Où porter l'identifiant d'actif dans l'IFC 4.3 ?
6. Dans la convention du cours, le champ « BAT-A » est-il correct dans un nom de fichier séparé par des tirets ?

**Réponses.** 1 b ; 2 b ; 3 Products (produits) ; 4 non, il renvoie vers Ss_20_20_75 ; 5 Pset_ConstructionOccurence.AssetIdentifier ; 6 non, le tiret y serait lu comme un séparateur : écrire « BATA ».

# Résumé du module

- Classe IFC, classification, code BPU et identifiant d'actif sont **quatre informations distinctes**, dans **quatre champs distincts**.
- L'ISO 12006-2 fixe le cadre ; Uniclass, OmniClass et Uniformat sont des systèmes concrets.
- Le **nom de fichier** identifie un conteneur ; la **classification** range un objet ou décrit le sujet d'un conteneur. La révision et l'état restent des métadonnées.
- Tout code cité doit être **vérifié sur la source officielle**, avec son statut et sa version.
- Le code BPU reste « à renseigner depuis le BPU du marché » ; l'identifiant d'actif suit la codification de l'exploitant.

**Pièce à produire :** la table de classification du projet de l'apprenant.

#! Références citées dans ce module

| Référence | Usage | Statut au 13/12/2026 |
| --- | --- | --- |
| ISO 12006-2:2015 | Cadre de classification | Confirmée en 2026 |
| Uniclass 2015 (NBS) | Codes cités | Tables Ss et Pr v1.44, EF v1.16, vérifiées le 13/12/2026 |
| OmniClass, Uniformat | Systèmes alternatifs | Aucun code cité |
| ISO 16739-1:2024 (IFC 4.3) | Classes, types prédéfinis, AssetIdentifier | En vigueur |
