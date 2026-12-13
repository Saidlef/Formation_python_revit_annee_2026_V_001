---
titre: Contrôle automatique des maquettes IFC
sous_titre: Monter la chaîne EIR, IDS, IFC, rapport, correction et validation
version: "1.0 — production d'ensemble des modules 2 à 15"
fichier: Module_11_Controle_IFC.docx
---

#! Fiche du module

| Rubrique | Contenu |
| --- | --- |
| Bloc | E. Contrôler |
| Durée | 6 heures |
| Niveau | Avancé |
| Pièce du dossier de l'apprenant | Protocole de contrôle et rapport de conformité |
| Fichiers associés | _scripts/controler_ids.py ; 04_IDS/Rapports_Controle (HTML, JSON, BCF), y compris le sous-dossier IFC2X3 |

# Objectifs pédagogiques

1. Décrire la chaîne complète de contrôle, de l'EIR à la validation d'une livraison.
2. Exécuter un contrôle IDS avec IfcTester (Python) et lire le rapport.
3. Connaître les outils du marché qui lisent l'IDS et la façon de vérifier ce qu'ils supportent.
4. Transmettre les anomalies au format BCF et suivre leur correction.
5. Rédiger un protocole de contrôle et un rapport de conformité opposables.

# Prérequis

Module 10 : fichiers IDS. Notions de base de Python appréciées, non indispensables.

# Explication théorique approfondie

## La chaîne de contrôle

Le contrôle n'est pas un acte isolé : c'est le dernier maillon d'une chaîne qui part de l'EIR.

- **EIR** : dit ce qui est exigé.
- **Matrice des exigences** : identifie chaque exigence (EX-xxx).
- **LOIN** : précise objet, usage, jalon.
- **IDS** : traduit l'exigence en règle machine.
- **IFC livré** : le fichier à contrôler, déposé dans le CDE.
- **Contrôle automatique** : un outil applique les IDS à l'IFC.
- **Rapport de conformité** : résultat par exigence et par objet.
- **Correction** : le titulaire corrige à partir des anomalies.
- **Validation** : le maître d'ouvrage accepte la livraison quand les seuils sont atteints.

Toute non-conformité renvoie à la correction, puis à une nouvelle livraison, qui repasse par tout le contrôle.

## Contrôle automatique et revue

Tout ne se contrôle pas par IDS (module 10). Un protocole de contrôle combine :

- le **contrôle automatique IDS** : présence, type et valeur des informations alphanumériques ;
- le **contrôle géométrique** (collisions, tolérances) par les outils de coordination, si l'EIR l'exige ;
- la **revue** humaine : cohérence d'ensemble, documents liés, lisibilité.

> [Pratique] Le protocole dit, pour chaque exigence, laquelle de ces trois méthodes s'applique. Une exigence sans méthode n'est pas contrôlée.

## IfcTester : l'outil de référence du cours

IfcTester fait partie d'IfcOpenShell, bibliothèque libre. Il lit un IDS, l'applique à un IFC et produit des rapports (console, HTML, JSON, tableur, BCF...). Le cours l'utilise parce qu'il est gratuit, scriptable et traçable : le même script donne toujours le même résultat.

Les contrôles du cours ont été exécutés avec **IfcTester 0.9.0** et **IfcOpenShell 0.9.0** (13/12/2026), par le script _scripts/controler_ids.py, dont voici le cœur :

```
import ifcopenshell
from ifctester import ids, reporter

specification = ids.open("IDS-ELE-001_Transformateurs_HT_MT.ids", validate=True)  # validation XSD
modele = ifcopenshell.open("Cas_B_Poste_Source_fautif.ifc")
specification.validate(modele)                    # applique toutes les règles

reporter.Console(specification).report()          # lecture rapide
html = reporter.Html(specification); html.report(); html.to_file("rapport.html")
bcf = reporter.Bcf(specification); bcf.report(); bcf.to_file("anomalies.bcf")
```

## Les autres outils

| Outil | Rôle vis-à-vis de l'IDS | Statut de la vérification |
| --- | --- | --- |
| IfcTester (IfcOpenShell) | Contrôle IDS en ligne de commande et en Python | Testé dans ce cours |
| Bonsai (extension libre de Blender, ex-BlenderBIM) | Interface graphique s'appuyant sur IfcOpenShell | Non testé ; capacités IDS à vérifier |
| Solibri | Règle de contrôle IDS | Documentation éditeur : IDS 0.9.6, 0.9.7 et 1.0 ; non testé |
| BIMcollab Nexus / Zoom | Création d'IDS (Nexus), contrôle (Zoom) | Documentation éditeur ; non testé |
| Plannerly | Import IDS et contrôle (Verify) | Documentation éditeur ; voir module 12, non testé |

> [Pratique] Avant d'imposer un outil ou d'accepter le rapport d'un outil tiers, faites passer au même outil l'IFC conforme et l'IFC fautif du cours : les résultats doivent être les mêmes que ceux d'IfcTester. Les implémentations de l'IDS ne sont pas toutes au même niveau.

## Le BCF : transmettre les anomalies

Le BCF (BIM Collaboration Format, buildingSMART) transporte des anomalies rattachées à des objets IFC, avec un titre, une description et un point de vue. IfcTester crée un sujet BCF par exigence échouée et par objet. Le titulaire ouvre le fichier BCF dans son logiciel, retrouve l'objet, corrige, et répond dans le même sujet.

> [Exemple pédagogique] Le fichier 04_IDS/Rapports_Controle/IDS-ELE-001__Cas_B_Poste_Source_fautif.bcf contient deux sujets pour le transformateur TR2 : couplage « YNd11 » hors liste et identifiant « TR2 » hors format. IfcTester 0.9.0 produit du BCF version 2.1.

## Lire un rapport de conformité

Un rapport utile donne, pour chaque spécification :

- le nombre d'objets applicables, conformes et non conformes ;
- pour chaque objet non conforme, son identifiant (GlobalId), son nom et la raison précise ;
- le statut global : conforme ou non conforme.

Les rapports HTML et JSON du dossier Rapports_Controle sont des exemples réels de ce que produit IfcTester.

## Le cas des règles « interdites »

Pour une spécification d'interdiction (minOccurs="0" maxOccurs="0", par exemple aucun objet générique), le rapport peut afficher un objet « applicable » qui « passe » les exigences, alors que la spécification est non conforme : c'est la **présence même** de l'objet qui fait échouer la règle. Il faut lire le statut de la spécification, pas seulement les compteurs d'objets.

## Protocole et opposabilité

Pour qu'un rapport soit opposable, le protocole doit fixer : la version des IDS, l'outil et sa version, la version de l'IFC contrôlé (nom et date dans le CDE), la date du contrôle et la personne qui l'a lancé. Le rapport est archivé avec la livraison.

## Contrôler une livraison IFC2x3

Si l'EIR accepte des livraisons en IFC2x3 (la référence du cours reste IFC 4.3), le protocole doit le prévoir :

- **un jeu d'IDS par version** : les fichiers IFC 4.3 ne s'appliquent pas à un IFC2x3. Avec IfcTester 0.9.0, un IDS IFC4X3_ADD2 appliqué à un fichier IFC2x3 est signalé non conforme pour version incompatible ; le rapport ne dit donc rien de la qualité des données ;
- **un contrôle préalable de la version** du fichier livré (en-tête du fichier IFC) ;
- **des propriétés propres au maître d'ouvrage** là où IFC2x3 n'a pas d'équivalent standard (identifiant d'actif, date de mise en service, classe de résistance du béton) : elles doivent figurer dans le dictionnaire et être connues des titulaires dès la consultation ;
- **une vérification de l'outil** : en IFC2x3, un transformateur ou une CTA est sélectionné par le type prédéfini de son objet type ; un outil qui ne lit pas le type ne les trouvera pas.

Le script _scripts/controler_ids.py contrôle les deux variantes : IFC 4.3 (rapports dans 04_IDS/Rapports_Controle) et IFC2X3 (rapports dans 04_IDS/Rapports_Controle/IFC2X3).

# Schémas explicatifs

![La chaîne de contrôle des livraisons IFC](schema:m11_chaine)

# Exemple simple

> [Exemple pédagogique]

Contrôle de la livraison DOE du cas A avec IDS-ARC-001 (portes coupe-feu) :

| Fichier | Portes applicables | Conformes | Non conformes | Statut |
| --- | --- | --- | --- | --- |
| Cas_A_Batiment_conforme.ifc | 3 | 3 | 0 | Conforme |
| Cas_A_Batiment_fautif.ifc | 3 | 2 | 1 | Non conforme |

Raison donnée par IfcTester pour la porte P02 : « The property value "60 minutes" does not match the requirements » (la valeur ne fait pas partie de la liste). Action : anomalie BCF transmise à l'entreprise de menuiserie, qui corrige en « EI 60 ».

# Exemple professionnel

> [Exemple pédagogique] Synthèse réelle des contrôles exécutés sur les quatre fichiers de test (extrait de 04_IDS/Rapports_Controle/Synthese_controles.md).

| IDS | IFC | Spécification | Contrôlés | Conformes | Non conformes | Statut |
| --- | --- | --- | --- | --- | --- | --- |
| IDS-ARC-001 | Cas A fautif | EX-ARC-001 Degré coupe-feu | 3 | 2 | 1 | Non conforme |
| IDS-CVC-001 | Cas A fautif | EX-CVC-001 Données GMAO des CTA | 1 | 0 | 1 | Non conforme |
| IDS-GEN-001 | Cas A fautif | EX-GEN-001 Classification des murs | 2 | 1 | 1 | Non conforme |
| IDS-GEN-001 | Cas A fautif | EX-GEN-002 Aucun objet générique | 1 | 1 | 0 | Non conforme |
| IDS-STR-001 | Cas A fautif | EX-STR-001a Poutres béton | 1 | 0 | 1 | Non conforme |
| IDS-STR-001 | Cas A fautif | EX-STR-001b Poteaux béton | 1 | 0 | 1 | Non conforme |
| IDS-ELE-001 | Cas B fautif | EX-ELE-001 Transformateurs | 2 | 1 | 1 | Non conforme |
| IDS-STR-002 | Cas B fautif | EX-STR-010 Semelles isolées | 1 | 0 | 1 | Non conforme |
| IDS-STR-002 | Cas B fautif | EX-STR-011 Charpente métallique | 2 | 1 | 1 | Non conforme |

Sur les fichiers conformes, toutes les spécifications sont conformes. La ligne EX-GEN-002 illustre le cas des règles interdites : un objet « passe » mais la spécification échoue, car l'objet générique n'aurait pas dû exister.

**Variante IFC2X3 : synthèse réelle** (04_IDS/Rapports_Controle/IFC2X3/Synthese_controles.md). Sur les fichiers conformes, toutes les spécifications sont conformes ; sur les fichiers fautifs, chacune échoue :

| IDS (variante IFC2X3) | Spécification | Contrôlés | Conformes | Non conformes | Défaut introduit dans le fichier fautif |
| --- | --- | --- | --- | --- | --- |
| IDS-ARC-001 | EX-ARC-001 Degré coupe-feu | 3 | 2 | 1 | Porte P02 « 60 minutes » |
| IDS-CVC-001 | EX-CVC-001 Données GMAO des CTA | 1 | 0 | 1 | Numéro de série absent |
| IDS-GEN-001 | EX-GEN-001 Classification des murs | 2 | 1 | 1 | Mur IfcWallStandardCase non classé |
| IDS-GEN-001 | EX-GEN-002 Aucun objet générique | 1 | 1 | 0 | Présence d'un IfcBuildingElementProxy |
| IDS-STR-001 | EX-STR-001a Poutres béton | 1 | 0 | 1 | Classe « B25 » dans MOA_Beton |
| IDS-STR-001 | EX-STR-001b Poteaux béton | 1 | 0 | 1 | MOA_Beton absent |
| IDS-ELE-001 | EX-ELE-001 Transformateurs | 2 | 1 | 1 | Identifiant d'actif « TR2 » |
| IDS-STR-002 | EX-STR-010 Semelles isolées | 1 | 0 | 1 | Type STRIP_FOOTING |
| IDS-STR-002 | EX-STR-011 Charpente métallique | 2 | 1 | 1 | Span absente |

**Rapport de conformité type (structure).**

1. Identification : projet, jalon, fichier IFC contrôlé (nom, version CDE, date).
2. Méthode : IDS utilisés (identifiant, version), outil et version, date, opérateur.
3. Résultats par exigence : tableau ci-dessus.
4. Anomalies : renvoi au fichier BCF.
5. Revue manuelle : points examinés, constats.
6. Décision : accepté, accepté avec réserves, refusé ; délai de correction.

# Application sur un projet marocain

> [Exemple pédagogique]

Un maître d'ouvrage public qui ne dispose pas encore de licences d'outils commerciaux peut démarrer avec IfcTester : gratuit, il fonctionne sur un poste standard et produit des rapports HTML lisibles par tous. L'assistant à maîtrise d'ouvrage peut lancer les contrôles et archiver les rapports dans le CDE.

Pour le cas B, le contrôle de l'IDS-ELE-001 est placé **avant** l'import en GMAO : un identifiant d'actif hors format bloquerait l'import ou créerait un doublon.

> [Pratique] Les délais de contrôle et de correction (par exemple cinq jours ouvrés pour le contrôle, dix pour la correction) doivent figurer dans l'EIR et être cohérents avec les délais du marché. Les valeurs données ici sont des exemples.

# Procédure étape par étape

1. Recevoir la livraison IFC dans l'état « partagé » du CDE.
2. Vérifier l'identification du fichier (nom, version, jalon) et sa version IFC (4.3 ou 2x3).
3. Charger les IDS de la version en vigueur et de la même version IFC que le fichier (annexe de l'EIR).
4. Lancer le contrôle (IfcTester ou outil équivalent dont les résultats ont été comparés).
5. Produire les rapports HTML ou PDF, et le fichier BCF des anomalies.
6. Compléter par la revue manuelle des exigences non couvertes par IDS.
7. Rédiger le rapport de conformité et la décision.
8. Transmettre au titulaire (rapport + BCF).
9. Recevoir la livraison corrigée et recommencer à l'étape 2.
10. Archiver rapports et décision avec la livraison.

# Tableau récapitulatif

| Étape | Entrée | Sortie | Responsable |
| --- | --- | --- | --- |
| Dépôt | IFC du titulaire | Fichier dans le CDE | Titulaire |
| Contrôle IDS | IFC + IDS | Rapport HTML/JSON + BCF | MOA ou AMO |
| Revue | IFC + documents | Constats | MOA ou AMO |
| Décision | Rapports | Accepté / réserves / refusé | MOA |
| Correction | BCF | Nouvelle livraison | Titulaire |
| Archivage | Tout | Dossier de livraison | MOA |

# Erreurs fréquentes

1. Contrôler sans figer la version des IDS.
2. Accepter le rapport d'un outil non comparé à IfcTester sur les fichiers de test.
3. Ne lire que les compteurs d'objets et ignorer le statut des spécifications.
4. Envoyer des anomalies par courriel sans lien avec les objets (au lieu du BCF).
5. Oublier la revue manuelle des exigences non couvertes par IDS.
6. Ne pas archiver le rapport avec la livraison.
7. Contrôler un IFC2x3 avec des IDS écrits pour IFC 4.3.

# Bonnes pratiques

1. Un protocole écrit : quoi, comment, qui, quand.
2. Versions figées et notées : IDS, outil, IFC.
3. Rapport lisible + BCF pour la correction.
4. Contrôle avant tout import en GMAO.
5. Tester tout nouvel outil sur l'IFC conforme et l'IFC fautif du cours.
6. Archiver chaque contrôle dans le CDE.

# Exercice d'application

À partir du rapport JSON 04_IDS/Rapports_Controle/IDS-STR-002__Cas_B_Poste_Source_fautif.json (ou de sa version HTML) : (a) identifiez les objets non conformes et la raison ; (b) rédigez les deux anomalies à transmettre au titulaire ; (c) rédigez la décision.

# Corrigé détaillé

**a) Objets non conformes.**

| Spécification | Objet | Raison |
| --- | --- | --- |
| EX-STR-010 Semelles isolées | Semelle S01 | « The predefined type "STRIP_FOOTING" does not meet the required type » : type STRIP_FOOTING au lieu de PAD_FOOTING |
| EX-STR-011 Charpente métallique | Portique M02 | « The required property set does not exist » : Pset_MemberCommon absent, donc Span absente |

**b) Anomalies (rédaction attendue dans le BCF).**

1. « EX-STR-010 — La semelle S01 [GlobalId] est typée STRIP_FOOTING. Les massifs de portiques du poste sont des semelles isolées : corriger le type en PAD_FOOTING, ou justifier qu'il s'agit d'une semelle filante et la sortir du périmètre de l'exigence. »
2. « EX-STR-011 — L'élément Portique M02 [GlobalId] ne porte pas Pset_MemberCommon.Span. Renseigner la portée (valeur positive, unité du projet). »

**c) Décision.** « Livraison EXE génie civil et charpente du [date] : refusée pour non-conformité aux exigences EX-STR-010 et EX-STR-011 (seuil 100 %). Livraison corrigée attendue sous dix jours ouvrés (exemple). Rapport et BCF joints. »

Barème sur 20 : lecture du rapport (6), anomalies précises et actionnables (8), décision motivée (6).

# Questions d'auto-évaluation

1. L'IDS remplace-t-il la revue manuelle ? a) Oui ; b) Non.
2. Quel format transmet les anomalies rattachées aux objets ?
3. Pourquoi tester un outil tiers sur les fichiers de test du cours ?
4. Une règle « aucun objet générique » peut-elle échouer alors que tous les objets « passent » ?
5. Que doit noter un rapport opposable ?

**Réponses.** 1 b ; 2 BCF ; 3 pour vérifier que son implémentation donne les mêmes résultats ; 4 oui, c'est la présence de l'objet qui fait échouer la règle ; 5 versions des IDS, de l'outil et de l'IFC, date, opérateur.

# Résumé du module

- Le contrôle est le dernier maillon de la chaîne **EIR → exigences → LOIN → IDS → IFC → contrôle → rapport → correction → validation**.
- **IfcTester** (libre) suffit pour démarrer ; tout autre outil est comparé sur les fichiers de test.
- Les anomalies circulent en **BCF**, rattachées aux objets.
- Un rapport opposable note **versions, date et opérateur**, et se termine par une **décision**.
- Une livraison **IFC2x3** se contrôle avec la **variante IFC2X3** des IDS, jamais avec les IDS IFC 4.3.

**Pièce à produire :** le protocole de contrôle et un rapport de conformité du projet de l'apprenant.

#! Références citées dans ce module

| Référence | Usage | Statut au 13/12/2026 |
| --- | --- | --- |
| IDS 1.0 | Règles contrôlées | Version finale, juin 2024 |
| IfcTester / IfcOpenShell 0.9.0 | Outil utilisé | Testé dans ce cours |
| BCF (buildingSMART) | Anomalies | Version 2.1 produite par IfcTester ; dernière édition à vérifier |
| Solibri, BIMcollab, Plannerly, Bonsai | Outils cités | Documentation éditeur, non testés |
