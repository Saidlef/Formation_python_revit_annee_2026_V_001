---
titre: "Chaîne de données BIM : de la maquette au tableau de bord"
sous_titre: Extraire, contrôler, enrichir et visualiser les données IFC avec des outils ouverts et des scripts gouvernés
version: "1.0 — module ajouté le 14/12/2026"
fichier: Module_17_Chaine_Donnees_BIM.docx
---

#! Fiche du module

| Rubrique | Contenu |
| --- | --- |
| Bloc | G. Exploiter les données |
| Durée | 8 heures |
| Niveau | Avancé |
| Pièce du dossier de l'apprenant | Chaîne de traitement documentée : carnet, tables, tableau de bord et fiche de gouvernance des scripts |
| Fichiers associés | 03_EXEMPLES/Chaine_Donnees_CHU (carnet Colab, tables pour Power BI, registre d'exemple, maquette enrichie et journal), générés par _scripts/generer_chaine_exemple.py ; bibliothèque _scripts/chaine_donnees_bim.py ; requirements.txt |

# Objectifs pédagogiques

1. Décrire une chaîne de traitement de données BIM : extraire, transformer, charger, visualiser.
2. Automatiser un traitement simple avec un outil visuel à nœuds (IfcFlow).
3. Ouvrir et interroger un fichier IFC avec IfcOpenShell dans Google Colab.
4. Produire un inventaire, contrôler et enrichir une maquette par script.
5. Construire un tableau de bord Power BI relié à la maquette.
6. Appliquer des règles de gouvernance aux scripts.

# Prérequis

- Module 8 (dictionnaire des propriétés), module 10 (IDS, expressions régulières) et module 11 (contrôle des maquettes IFC).
- Module 16 (identifiants d'actif, GlobalId, registre des actifs).
- Notions de Python : variables, listes, dictionnaires, boucles, fonctions. Le module ne forme pas à Python ; il montre comment l'utiliser sur une maquette.
- Un compte Google pour Colab ; Power BI Desktop (Windows) pour l'objectif 5.

# Explication théorique approfondie

## Pourquoi une chaîne de données

Une maquette IFC livrée contient des milliers d'informations. Le maître d'ouvrage n'en exploite qu'une petite partie, mais il veut l'exploiter **à chaque livraison**, de la même façon, et en tirer des chiffres qu'il peut justifier : combien d'équipements maintenables, combien sans code d'actif, quel lot est en retard sur ses exigences, quelles surfaces par service. Refaire ce travail à la main à chaque livraison coûte cher et donne des résultats différents selon la personne.

Une **chaîne de données** est une suite d'étapes automatisées qui transforme la maquette livrée en informations utiles à une décision. Le vocabulaire vient de l'informatique décisionnelle : ETL, pour Extract, Transform, Load (extraire, transformer, charger), auquel on ajoute ici la visualisation.

| Étape | Ce qu'elle fait | Exemple sur le CHU fictif | Outil du cours |
| --- | --- | --- | --- |
| Extraire | Lire la maquette et en tirer des tables | une ligne par équipement : classe, nom, niveau, code d'actif, numéro de série | IfcOpenShell, IfcFlow |
| Transformer | Contrôler, normaliser, calculer | code d'actif conforme au motif ? degré coupe-feu dans la liste ? | Python (règles en paramètres) |
| Enrichir | Ajouter des données venues d'ailleurs | code d'actif et criticité depuis le registre de la GMAO | IfcOpenShell (écriture de propriétés) |
| Charger | Écrire les tables dans un format stable | CSV et classeur Excel, une feuille par table | Python, pandas, openpyxl |
| Visualiser | Montrer les résultats à ceux qui décident | taux de conformité par exigence, liste des écarts | Power BI |

> [Pratique] L'enrichissement est une étape à part, parce qu'elle **écrit** dans une maquette. Les autres étapes ne font que lire. Séparer lecture et écriture rend la chaîne plus sûre : on peut rejouer l'extraction autant de fois qu'on veut sans risque.

**Où se place la chaîne dans l'ISO 19650.** Elle s'exécute sur les conteneurs d'information déposés dans le CDE, au moment de leur vérification (contrôle avant acceptation), puis tout au long de l'exploitation sur l'AIM. Elle ne remplace pas le contrôle IDS (module 10) : elle le complète par des contrôles que l'IDS n'exprime pas (cohérence avec le registre des actifs, comptages, tendances d'une livraison à l'autre) et par la restitution des résultats.

## Les données d'une maquette IFC, vues comme des tables

Une maquette IFC n'est pas une table : c'est un graphe d'objets reliés. Pour l'analyser, on le « met à plat ».

| Ce qu'on veut | Où c'est dans l'IFC | Fonction IfcOpenShell |
| --- | --- | --- |
| Les éléments physiques | entités dérivées d'IfcElement | modele.by_type("IfcElement") |
| La classe et le type prédéfini | e.is_a(), attribut PredefinedType | e.is_a(), e.PredefinedType |
| Le niveau ou le local qui contient l'élément | relation IfcRelContainedInSpatialStructure | ifcopenshell.util.element.get_container(e) |
| Le type (IfcTypeObject) | relation IfcRelDefinesByType | ifcopenshell.util.element.get_type(e) |
| Les propriétés | IfcPropertySet par IfcRelDefinesByProperties | ifcopenshell.util.element.get_psets(e) |
| Le système | IfcRelAssignsToGroup vers un IfcSystem | attribut inverse HasAssignments |
| L'identifiant | attribut GlobalId | e.GlobalId ; modele.by_guid(gid) |

**La clé de toutes les tables est le GlobalId.** Il relie une ligne de tableau à l'objet de la maquette, et donc au registre des actifs (module 16). Le nom d'un élément n'est pas une clé : il peut se répéter et changer.

## Un outil visuel à nœuds : IfcFlow

Tout le monde ne programme pas. Les outils **à nœuds** permettent de construire une chaîne en reliant des boîtes à l'écran : chaque boîte (nœud) fait une opération, et les liens transportent les données d'un nœud au suivant. Dynamo, dans Revit, suit ce principe (module 11, partie A). Pour les fichiers IFC, le cours présente **IfcFlow**.

**Ce qu'est IfcFlow.** Un logiciel libre (licence GNU AGPL-3.0), développé publiquement sur GitHub (dépôt louistrue/ifc-flow) et accessible en ligne (ifcflow.com). Il fonctionne **dans le navigateur** : le traitement IFC se fait côté client, en WebAssembly, avec IfcOpenShell (version 0.8.1 d'après le dépôt) exécuté par Pyodide. Le fichier IFC n'a donc pas besoin d'être envoyé à un serveur pour être traité, ce qui compte pour la confidentialité des maquettes (ISO 19650-5).

**Les nœuds disponibles** (liste du dépôt au 14/12/2026) :

| Nœud | Rôle |
| --- | --- |
| IFC | charger un fichier IFC |
| Filter | filtrer les éléments par propriété (notation Pset.Propriete) |
| Property | lire, modifier, ajouter ou retirer des propriétés |
| Classification | gérer les classifications des éléments |
| Spatial | requêtes spatiales (niveaux, locaux) |
| Relationship | interroger les relations entre éléments |
| Quantity | extraire les quantités |
| Geometry, Transform, Viewer | géométrie, transformations, affichage 3D |
| Analysis | analyses, comme la détection de conflits |
| Watch, Parameter | afficher des valeurs ; définir des paramètres du flux |
| Export | exporter en CSV, JSON ou IFC |

**Un flux type pour l'inventaire des équipements :** IFC → Filter (classe des équipements) → Property (lecture de Pset_ConstructionOccurence.AssetIdentifier et Pset_ManufacturerOccurrence.SerialNumber) → Watch (vérifier les valeurs) → Export (CSV). Pour un enrichissement : IFC → Filter → Property (action « Set ») → Export (format IFC). Le flux s'enregistre et se recharge, ce qui permet de le rejouer à chaque livraison.

> [Attention] **IfcFlow n'a pas été testé pour ce cours.** La description ci-dessus vient du dépôt public (README, licence, fichier package.json) consulté le 14/12/2026. L'outil évolue vite : vérifiez les nœuds et leurs libellés dans la version en ligne avant l'atelier. Pour une utilisation sur des maquettes confidentielles, faites valider l'outil par le responsable de la sécurité de l'information.

**Quand préférer les nœuds, quand préférer le script.** Les nœuds conviennent aux traitements courts, montrés à des non-programmeurs et rejoués à l'identique. Le script convient dès qu'il faut des règles nombreuses, des jointures avec d'autres sources (registre, GMAO), des tests automatiques et un historique des versions.

## IfcOpenShell dans Google Colab

**Google Colab** exécute des carnets Python (format .ipynb, celui de Jupyter) dans un navigateur, sur une machine distante de Google. Rien n'est installé sur le poste : c'est un bon terrain d'apprentissage. Au 14/12/2026, la version d'environnement la plus récente publiée par Colab (2026.10) utilise Python 3.13.18.

**IfcOpenShell** est la bibliothèque libre de référence pour lire et écrire l'IFC en Python. Elle s'installe dans Colab avec pip. La version publiée sur PyPI au 14/12/2026 est la 0.9.0.post1 (Python 3.10 à 3.15, paquets binaires pour Linux, Windows et macOS) ; c'est celle du cours.

**Les gestes de base**, dans l'ordre du carnet du cours :

```
!pip install -q ifcopenshell==0.9.0.post1 pandas openpyxl

import ifcopenshell
import ifcopenshell.util.element as ue

modele = ifcopenshell.open("Cas_CHU_IFC4X3_fautif.ifc")
modele.schema                              -> 'IFC4X3'
[n.Name for n in modele.by_type("IfcBuildingStorey")]
groupe = modele.by_type("IfcElectricGenerator")[0]
ue.get_psets(groupe)                       -> dictionnaire {jeu: {propriété: valeur}}
ue.get_container(groupe).Name             -> 'RDC'
```

**Déposer et récupérer les fichiers.** Dans Colab, le module google.colab.files permet de déposer un fichier depuis le poste (files.upload) et de télécharger un résultat (files.download). Les fichiers déposés disparaissent à la fin de la session : la maquette et les résultats doivent être conservés dans le CDE, pas dans Colab.

> [Attention] Colab exécute le code sur une machine de Google. Une maquette confidentielle (site sensible, établissement de santé, ouvrage du réseau électrique) ne doit y être déposée qu'avec l'accord écrit du maître d'ouvrage, au regard de sa stratégie de sécurité (ISO 19650-5). Pour ces maquettes, le même carnet s'exécute en local avec Jupyter, sans changement de code.

## Inventaire, contrôle et enrichissement par script

La bibliothèque du cours, _scripts/chaine_donnees_bim.py, découpe la chaîne en quatre fonctions, une par étape :

| Fonction | Entrée | Sortie |
| --- | --- | --- |
| extraire(modele) | maquette ouverte | table des éléments (GlobalId, classe, type prédéfini, nom, niveau, local, système, code d'actif, numéro de série, fabricant, date d'installation, degré coupe-feu) et table des locaux |
| controler(modele, REGLES) | maquette et règles | une ligne par contrôle : GlobalId, exigence, règle, statut, détail |
| charger(...) | tables | Elements.csv, Locaux.csv, Controles.csv et Tableau_de_bord.xlsx (feuille Info + une feuille par table) |
| enrichir(source, registre, sortie, journal) | maquette, registre CSV | nouvelle maquette et journal des modifications ; la source n'est jamais écrasée |

**Les règles sont des paramètres.** Chaque règle est un dictionnaire relié à une exigence de l'EIR : classes interdites (EX-GEN-001), motif du code d'actif (EX-GMAO-002), numéro de série obligatoire (EX-GMAO-003), liste des degrés coupe-feu admis (EX-ARC-001). Changer de projet, c'est changer ces paramètres, pas le code des contrôles. C'est aussi ce qui permet de relire les règles sans lire Python.

**L'enrichissement.** Le registre des actifs du maître d'ouvrage (export de la GMAO) donne, pour chaque GlobalId, le code d'actif et la criticité. Le script écrit ces valeurs dans Pset_ConstructionOccurence.AssetIdentifier et dans un jeu propre au maître d'ouvrage (MOA_Exploitation.Criticite, exemple pédagogique), puis note chaque changement (avant, après, version du script, horodatage) dans un journal.

> [Norme] Écrire une propriété dans une maquette livrée, c'est modifier un conteneur d'information. Dans la logique de l'ISO 19650, la maquette enrichie est une **nouvelle révision**, déposée dans le CDE avec son statut et sa traçabilité ; la maquette livrée par le titulaire n'est pas modifiée en place.

## Transformer : normaliser avant de contrôler

Les données extraites d'une maquette ne sont jamais propres. Avant de les contrôler ou de les afficher, l'étape « transformer » les **normalise**, toujours de la même façon et dans le script, pour que deux livraisons soient comparables.

| Problème rencontré | Exemple | Règle de normalisation |
| --- | --- | --- |
| Valeur absente sous plusieurs formes | propriété absente, chaîne vide, « n/a », NaN dans pandas | une seule représentation (cellule vide en sortie) ; une fonction « vide » unique dans le script |
| Unités | une surface en m², une longueur en mm (unités du projet IFC) | lire les unités du projet (IfcUnitAssignment) et convertir dans l'unité de la table ; indiquer l'unité dans le nom de colonne |
| Dates | « 2028-03-01 », « 01/03/2028 », date et heure | format AAAA-MM-JJ en sortie ; une valeur illisible devient un écart, pas une date devinée |
| Espaces et casse | « EI 60 », « EI60 », « ei 60 » | ne pas corriger en silence : signaler l'écart ; la liste admise est celle de l'EIR |
| Héritage type / occurrence | propriété portée par le type, pas par l'occurrence | ifcopenshell.util.element.get_psets(e) fusionne par défaut les jeux du type et ceux de l'occurrence (paramètre should_inherit) : le dire dans la documentation du script |
| Doublons | deux objets avec le même GlobalId (export défectueux) | écart bloquant ; ne jamais dédoublonner sans le signaler |

> [Pratique] Une normalisation ne doit jamais masquer une erreur du titulaire. Le script peut harmoniser la forme (format de date, unité) ; il ne corrige pas le fond (valeur fausse, valeur hors liste). Le fond est renvoyé au titulaire comme écart.

## Comparer deux livraisons

Le tableau de bord devient vraiment utile quand il montre l'**évolution** d'une livraison à l'autre. La comparaison se fait par le GlobalId :

| Cas | Détection | Lecture pour le maître d'ouvrage |
| --- | --- | --- |
| Élément ajouté | GlobalId présent dans la nouvelle livraison seulement | travaux ou modélisation complémentaires ; vérifier qu'il est attendu |
| Élément supprimé | GlobalId présent dans l'ancienne livraison seulement | suppression réelle, ou objet recréé (nouveau GlobalId) : à vérifier, surtout pour un équipement déjà inscrit dans la GMAO |
| Élément modifié | même GlobalId, valeurs différentes | lister les champs changés (code d'actif, local, numéro de série) |
| Écart corrigé ou nouvel écart | même GlobalId et même règle, statut différent | suivi des corrections demandées au titulaire |

Un élément supprimé puis recréé (nouveau GlobalId, même nom, même code d'actif) est le cas typique qui crée des doublons dans une GMAO (module 16). La comparaison le détecte en croisant le GlobalId et l'identifiant d'actif : un code d'actif connu associé à un nouveau GlobalId doit être signalé, et la GMAO met à jour son lien vers la maquette au lieu de créer un nouvel actif.

> [Exemple pédagogique] Dans l'exemple du cours, la maquette enrichie garde les GlobalId de la maquette source : la comparaison avant et après enrichissement ne trouve ni ajout ni suppression, seulement sept champs modifiés, qui sont exactement les lignes du journal.

## Un tableau de bord Power BI relié à la maquette

Power BI Desktop (Microsoft, Windows) importe des tables, les relie entre elles et produit des visuels interactifs. Le tableau de bord du cours ne lit pas l'IFC directement : il lit les **tables produites par la chaîne**. Ainsi la logique de contrôle reste dans le script testé, et Power BI ne fait qu'afficher.

**Le modèle de données.**

| Table | Clé | Relation |
| --- | --- | --- |
| Elements | GlobalId | table centrale, une ligne par élément |
| Controles | GlobalId (non unique) | plusieurs contrôles par élément : Elements 1 → * Controles |
| Locaux | Local | un local contient plusieurs éléments : Locaux 1 → * Elements |
| Registre des actifs (option) | GlobalId | Elements 1 → 1 Registre |
| Info | — | source, version du script, règles appliquées (à afficher sur chaque page) |

**Trois façons de relier Power BI à la maquette :**

1. **Fichiers produits par la chaîne (méthode du cours).** Accueil > Obtenir les données > Classeur Excel (ou Texte/CSV), choisir Tableau_de_bord.xlsx, charger les feuilles Elements, Locaux et Controles, créer les relations dans la vue Modèle. Pour une nouvelle livraison : rejouer la chaîne, puis Actualiser.
2. **Script Python dans Power BI.** Accueil > Obtenir les données > Autre > Script Python. Power BI exécute le script avec le Python installé sur le poste et importe les tables pandas qu'il produit. Microsoft indique les limites : seules les tables pandas sont importées, un script de plus de 30 minutes est interrompu, les chemins doivent être absolus, la distribution Python de python.org est recommandée. Cette méthode cache la chaîne dans le rapport : le cours la déconseille pour un usage contractuel.
3. **Visuel IFC dans le rapport.** Des visuels personnalisés affichent la maquette 3D dans Power BI ; par exemple « IFC Viewer » de Flinker GmbH, gratuit dans Power BI Desktop d'après sa fiche (une licence est demandée pour Power BI en ligne). Ils complètent les tables ; ils ne remplacent pas les contrôles.

**Les mesures utiles** (langage DAX de Power BI), à créer dans la table Controles :

```
Contrôles = COUNTROWS(Controles)
Écarts = CALCULATE(COUNTROWS(Controles), Controles[Statut] = "non conforme")
Taux de conformité = DIVIDE([Contrôles] - [Écarts], [Contrôles])
Équipements sans code d'actif = CALCULATE(COUNTROWS(Elements), Elements[CodeActif] = "", Elements[Classe] <> "IfcDoor")
```

**Les pages du tableau de bord du cours :**

| Page | Visuels | Question à laquelle elle répond |
| --- | --- | --- |
| Synthèse | cartes : éléments, contrôles, écarts, taux de conformité ; date et version (table Info) | La livraison est-elle acceptable ? |
| Par exigence | histogramme des écarts par Exigence ; segment par Classe | Quelle exigence pose problème ? |
| Écarts | tableau : Nom, Classe, Exigence, Detail, GlobalId | Que doit corriger le titulaire ? |
| Inventaire | matrice Classe × Niveau ; nombre d'équipements sans code d'actif | Le patrimoine livré est-il complet ? |

> [Attention] **Le tableau de bord n'a pas été construit dans Power BI pour ce cours** (Power BI Desktop n'est pas disponible dans l'environnement de production du cours). Les tables, le modèle et les mesures ont été préparés pour lui ; les menus cités viennent de la documentation de Microsoft consultée le 14/12/2026. Faites un essai complet avant l'atelier.

## Gouverner les scripts

Un script qui produit les chiffres d'une réception engage le maître d'ouvrage. Il doit donc être aussi maîtrisé qu'un document contractuel. Le cours retient six règles, toutes appliquées dans le dépôt de la formation :

| Règle | Ce qu'elle impose | Comment le dépôt du cours l'applique |
| --- | --- | --- |
| 1. Dépôt versionné | Tout script vit dans un dépôt Git, avec un historique et des relectures | dépôt GitHub de la formation, modifications par pull request |
| 2. Règles en paramètres | Motifs, listes, seuils hors du code et reliés à une exigence | dictionnaire REGLES de chaine_donnees_bim.py |
| 3. Source en lecture seule | Écrire une copie ; journaliser chaque modification | enrichir() refuse d'écraser la source et écrit un journal |
| 4. Environnement figé | Versions des bibliothèques notées | requirements.txt ; version d'IfcOpenShell figée dans le carnet |
| 5. Tests et relecture | Chaque script est testé sur un jeu conforme et un jeu fautif ; relu par une deuxième personne | _tests/ (pytest) ; un test vérifie que chaque script est documenté et sans chemin absolu |
| 6. Traçabilité des sorties | Chaque sortie dit d'où elle vient | feuille Info du classeur ; colonnes Script et Horodatage du journal |

> [Pratique] Ajouter trois règles d'organisation : un **propriétaire** nommé pour chaque script (qui répond des résultats), une **licence** connue pour chaque outil tiers (IfcOpenShell est sous LGPL-3.0, IfcFlow sous AGPL-3.0 : vérifier ce que ces licences impliquent avant de redistribuer un outil modifié), et une **règle de confidentialité** qui dit où une maquette peut être traitée (poste, serveur du MOA, service en ligne).

**La fiche de gouvernance d'un script.** Chaque script utilisé sur une livraison est accompagné d'une fiche d'une page, tenue dans le dépôt à côté du script. Modèle du cours, rempli pour chaine_donnees_bim.py :

| Rubrique | Contenu (exemple pédagogique) |
| --- | --- |
| Nom et version | chaine_donnees_bim.py 1.0.0 |
| Propriétaire | AMO BIM du projet (nom de la personne responsable) |
| Objet | Inventaire, contrôle des exigences EX-GEN-001, EX-GMAO-002, EX-GMAO-003, EX-ARC-001 ; enrichissement depuis le registre des actifs |
| Entrées | Maquette IFC 4.3 déposée dans le CDE ; registre des actifs exporté de la GMAO (CSV) |
| Sorties | Tables CSV et classeur pour Power BI ; maquette enrichie (nouvelle révision) ; journal |
| Règles appliquées | Dictionnaire REGLES, relu et validé par le maître d'ouvrage le (date) |
| Environnement | requirements.txt (IfcOpenShell 0.9.0.post1, pandas 3.1.2, openpyxl 3.1.5), Python 3.13 |
| Tests | _tests/test_chaine_donnees.py : jeu conforme, jeu fautif, carnet, gouvernance |
| Lieu d'exécution | Poste ou serveur du maître d'ouvrage ; pas de service en ligne pour les maquettes sensibles |
| Licences | IfcOpenShell LGPL-3.0 ; pandas BSD-3-Clause ; openpyxl MIT |
| Historique | Une ligne par version : date, auteur, relecteur, changement |

**Écrire les règles dans l'EIR et le BEP.** Si le maître d'ouvrage accepte des contrôles par script, l'EIR dit quels scripts font foi (nom, version), et le BEP du titulaire dit comment il les exécute avant livraison. Le titulaire doit pouvoir rejouer les mêmes contrôles : publier les règles (et si possible le script) dès la consultation, comme les IDS (module 10).

# Schémas explicatifs

![La chaîne de données BIM : extraire, transformer, charger, visualiser](schema:m17_etl)

![Le modèle de données du tableau de bord](schema:m17_modele_pbi)

![Six règles de gouvernance des scripts](schema:m17_gouvernance)

# Exemple simple

> [Exemple pédagogique] Compter les équipements par classe et lister ceux qui n'ont pas de numéro de série, dans Colab, sur la maquette fautive du CHU.

```
import ifcopenshell, ifcopenshell.util.element as ue
import pandas as pd

modele = ifcopenshell.open("Cas_CHU_IFC4X3_fautif.ifc")
lignes = [{"Nom": e.Name, "Classe": e.is_a(),
           "NumeroSerie": ue.get_psets(e).get("Pset_ManufacturerOccurrence", {}).get("SerialNumber")}
          for e in modele.by_type("IfcElement")]
table = pd.DataFrame(lignes)
table["Classe"].value_counts()
table[table["NumeroSerie"].isna() & table["Classe"].isin(["IfcUnitaryEquipment", "IfcElectricGenerator", "IfcTransportElement"])]
```

**Résultat sur la maquette fautive :** 9 éléments (2 portes, 2 groupes électrogènes, 2 CTA, 2 ascenseurs et 1 objet générique IfcBuildingElementProxy) ; une seule ligne dans la liste des équipements sans numéro de série : « CTA bloc 02 ».

# Exemple professionnel

> [Exemple pédagogique] La chaîne complète sur la maquette fautive du CHU fictif. Fichiers dans 03_EXEMPLES/Chaine_Donnees_CHU, produits par _scripts/generer_chaine_exemple.py.

**1. Extraire et contrôler.** 9 éléments, 3 locaux, 15 contrôles, **4 en échec** :

| Exigence | Élément | Écart |
| --- | --- | --- |
| EX-ARC-001 | Porte recoupement P01 | FireRating = « 1 h », hors liste EI 30, EI 60, EI 90, EI 120 |
| EX-GEN-001 | Equipement non classe | classe IfcBuildingElementProxy interdite à la livraison |
| EX-GMAO-002 | Groupe electrogene GE2 | AssetIdentifier = « GE2 », ne suit pas le motif CHU-[A-Z]{2,3}-[0-9]{3} |
| EX-GMAO-003 | CTA bloc 02 | SerialNumber absent |

**2. Charger.** Elements.csv, Locaux.csv, Controles.csv et Tableau_de_bord.xlsx (feuilles Info, Elements, Locaux, Controles), prêts pour Power BI.

**3. Enrichir.** Le registre fictif (Registre_actifs_exemple.csv, six équipements) apporte le code d'actif et la criticité. Le script écrit une nouvelle maquette, Cas_CHU_IFC4X3_enrichi.ifc, et un journal de **7 modifications** : le code d'actif de GE2 passe de « GE2 » à « CHU-GE-002 », et la criticité (A ou B) est ajoutée aux six équipements dans MOA_Exploitation.

**4. Rejouer les contrôles.** Sur la maquette enrichie, **3 écarts** restent : ils ne relèvent pas du registre du maître d'ouvrage (degré coupe-feu, objet générique, numéro de série) et sont renvoyés au titulaire. C'est le message clé de l'exemple : la chaîne corrige ce qui appartient au maître d'ouvrage et renvoie le reste à celui qui en est responsable.

**5. Visualiser.** Dans Power BI : taux de conformité avant enrichissement 11/15 (73 %), après enrichissement 12/15 (80 %) ; la page Écarts liste les trois points à corriger par le titulaire, avec leur GlobalId pour les retrouver dans la maquette.

**Reproduire l'exemple.**

```
cd FORMATION_FUNDATION_SB_2027/_scripts
python generer_chaine_exemple.py
python chaine_donnees_bim.py inventaire ../03_EXEMPLES/Cas_CHU/IFC_Test/Cas_CHU_IFC4X3_fautif.ifc sortie
python chaine_donnees_bim.py enrichir ../03_EXEMPLES/Cas_CHU/IFC_Test/Cas_CHU_IFC4X3_fautif.ifc ../03_EXEMPLES/Chaine_Donnees_CHU/Registre_actifs_exemple.csv enrichi.ifc
```

Le carnet Chaine_donnees_IFC_Colab.ipynb refait les mêmes étapes, cellule par cellule, avec pandas ; il s'ouvre dans Colab (Fichier > Importer un notebook) ou dans Jupyter.

# Application sur un projet marocain

> [Exemple pédagogique]

Beaucoup de maîtres d'ouvrage publics marocains disposent déjà d'outils décisionnels (Excel, Power BI) et d'une GMAO, mais pas d'équipe de développement. La chaîne de données leur permet de tirer parti des maquettes sans investissement lourd, à condition de bien répartir les rôles :

1. **Le maître d'ouvrage** fixe les règles (motif du code d'actif, listes de valeurs, classes interdites) et les publie dans l'EIR. Il détient le registre des actifs.
2. **L'AMO BIM** écrit et maintient le script ou le flux IfcFlow, avec les règles de gouvernance du module ; il remet le tableau de bord au maître d'ouvrage.
3. **Le titulaire** reçoit les mêmes règles et les exécute avant chaque dépôt, pour livrer une maquette sans écart.

**Points d'attention au Maroc.**

- **Confidentialité des données.** Pour les établissements de santé, les ouvrages énergétiques ou les sites sensibles, préférer l'exécution locale (Jupyter, Power BI Desktop) aux services en ligne (Colab, outils web), et l'écrire dans la stratégie de sécurité du projet. La loi 09-08 sur la protection des données personnelles s'applique dès qu'une table contient des noms de personnes (contacts COBie, par exemple).
- **Langue.** Les noms de colonnes des tables peuvent être en français ; les noms de classes et de propriétés IFC restent en anglais, car ce sont des clés.
- **Montée en compétence.** Commencer par IfcFlow ou par le carnet Colab avec des maquettes d'exemple, puis passer au script versionné pour les livraisons contractuelles.

Pour le cas B (poste source HT/MT), la même chaîne compte les transformateurs, cellules et protections, vérifie leur code d'actif et produit le tableau de bord de la réception, avec la même gouvernance.

# Procédure étape par étape

1. **Partir des décisions.** Lister les questions auxquelles le tableau de bord doit répondre (réception, complétude, suivi des écarts).
2. **Écrire les règles en paramètres.** Une règle par exigence de l'EIR, avec son identifiant.
3. **Prototyper.** Construire le traitement dans IfcFlow ou dans le carnet Colab, sur une maquette d'exemple.
4. **Industrialiser.** Passer le traitement dans un script versionné (dépôt Git), avec ses fonctions extraire, controler, charger, enrichir.
5. **Tester.** Jeu conforme (aucun écart attendu) et jeu fautif (écarts connus) ; tests automatiques.
6. **Figer l'environnement.** requirements.txt ; version d'IfcOpenShell notée dans le carnet.
7. **Exécuter sur la livraison.** Maquette déposée dans le CDE ; tables produites ; journal conservé.
8. **Enrichir si nécessaire.** Depuis le registre des actifs ; nouvelle révision de la maquette déposée dans le CDE.
9. **Visualiser.** Charger les tables dans Power BI, créer les relations et les mesures, actualiser.
10. **Diffuser et archiver.** Rapport au titulaire (écarts), tableau de bord au maître d'ouvrage ; tables et journal archivés avec la livraison.

# Tableau récapitulatif

| Objectif | À retenir | Fichier ou outil du cours |
| --- | --- | --- |
| Chaîne ETL | Extraire, transformer, (enrichir), charger, visualiser ; lecture et écriture séparées | Schéma de la chaîne |
| Outil à nœuds | IfcFlow : libre (AGPL-3.0), dans le navigateur, nœuds IFC, Filter, Property, Export | ifcflow.com (non testé) |
| Colab | ifcopenshell.open, by_type, get_psets, get_container ; version figée | Chaine_donnees_IFC_Colab.ipynb |
| Script | Inventaire, contrôle par règles paramétrées, enrichissement journalisé | chaine_donnees_bim.py |
| Power BI | Tables reliées par le GlobalId ; logique dans le script, affichage dans Power BI | Tableau_de_bord.xlsx (rapport non construit) |
| Gouvernance | Six règles : dépôt, paramètres, source en lecture seule, environnement figé, tests, traçabilité | requirements.txt, _tests |

# Erreurs fréquentes

| Erreur | Conséquence | Correction |
| --- | --- | --- |
| Utiliser le nom comme clé de jointure | Doublons et lignes perdues | Joindre par le GlobalId |
| Écrire les règles dans le code | Règles illisibles pour le maître d'ouvrage, oubliées au projet suivant | Dictionnaire de règles relié aux exigences |
| Modifier la maquette livrée en place | Plus de preuve de ce qui a été livré | Écrire une nouvelle révision et un journal |
| Logique de contrôle dans Power BI | Résultats impossibles à tester et à rejouer | Contrôles dans le script, affichage dans Power BI |
| Carnet Colab sans version figée | Résultat différent quand la bibliothèque évolue | Version d'IfcOpenShell indiquée dans pip install |
| Maquette confidentielle déposée dans un service en ligne | Fuite de données sensibles | Exécution locale ; accord écrit du MOA |
| Script sur un seul poste, sans dépôt | Perte, versions multiples, aucun historique | Dépôt Git, relecture, propriétaire nommé |
| Pas de jeu fautif de test | Un contrôle cassé passe inaperçu | Jeu conforme et jeu fautif à chaque modification |

# Bonnes pratiques

- Commencer petit : une question, trois règles, un tableau ; étendre ensuite.
- Garder **la même règle** dans l'IDS, dans le script et dans la spécification COBie (motif du code d'actif).
- Afficher la **source, la version du script et la date** sur chaque page du tableau de bord.
- Publier les règles au titulaire **dès la consultation**, pour qu'il les exécute avant livraison.
- Préférer des formats de sortie **simples et durables** (CSV, Excel) aux formats propres à un outil.
- Faire relire tout script qui produit un chiffre contractuel par une **deuxième personne**.

# Exercice d'application

**Exercice 1 — Chaîne (objectif 1).** Décrivez, étape par étape, la chaîne qui produirait chaque mois le nombre de locaux par service et leur surface totale, depuis la maquette d'exploitation du CHU.

**Exercice 2 — IfcFlow (objectif 2).** Dessinez le flux de nœuds qui exporte en CSV les portes dont le degré coupe-feu n'est pas « EI 60 ». Indiquez la propriété filtrée.

**Exercice 3 — Colab (objectif 3).** Dans le carnet, ajoutez une cellule qui affiche le nombre d'éléments par niveau, puis la liste des équipements dont le fabricant est absent.

**Exercice 4 — Script (objectif 4).** Ajoutez au dictionnaire REGLES une règle EX-GMAO-004 : la date d'installation (Pset_ConstructionOccurence.InstallationDate) est obligatoire pour les CTA. Quel résultat attendez-vous sur la maquette fautive ?

**Exercice 5 — Power BI (objectif 5).** Proposez le modèle de données et trois visuels pour suivre l'évolution du taux de conformité d'une livraison à l'autre.

**Exercice 6 — Gouvernance (objectif 6).** Un collègue vous envoie par courriel un script qui « corrige automatiquement les codes d'actif » dans les maquettes livrées. Listez les questions à lui poser avant de l'utiliser.

**Exercice 7 — Normaliser et comparer (objectifs 4 et 6).** Entre deux livraisons, la porte P01 a un nouveau GlobalId, le même nom et un degré coupe-feu « EI60 ». Que doit signaler la chaîne, et que ne doit-elle pas faire ?

# Corrigé détaillé

**Exercice 1.** Extraire : les IfcSpace (Name, LongName, niveau) et leur surface (quantité NetFloorArea, si elle est exigée) ; le service vient d'une IfcZone ou d'une propriété du local. Transformer : regrouper par service, sommer les surfaces, contrôler que chaque local a un service. Charger : table Locaux (une ligne par local et par mois, avec la date de la maquette). Visualiser : histogramme des surfaces par service, courbe mensuelle. Gouvernance : source et date dans chaque table.

**Exercice 2.** IFC → Filter (classe IfcDoor) → Filter (Pset_DoorCommon.FireRating différent de « EI 60 ») → Watch (contrôle visuel) → Export (CSV). La propriété filtrée est Pset_DoorCommon.FireRating. Sur la maquette fautive, deux portes sortent : P01 (« 1 h ») et P02 (« EI 30 »).

**Exercice 3.** inventaire.groupby("Niveau").size() ; pour le fabricant, ajouter la colonne lors de l'extraction (Pset_ManufacturerTypeInformation.Manufacturer), puis filtrer les équipements où elle est vide. Sur la maquette fautive, tous les équipements ont un fabricant ; seules les portes et l'objet générique n'en ont pas.

**Exercice 4.** Ajouter une entrée {"exigence": "EX-GMAO-004", "classes": ["IfcUnitaryEquipment"], "pset": "Pset_ConstructionOccurence", "propriete": "InstallationDate"} et l'ajouter à la boucle des règles de propriété. Résultat attendu : 2 contrôles conformes (CTA bloc 01 et 02 ont une date au 01/03/2028). Écrire le test correspondant avant de livrer la modification.

**Exercice 5.** Ajouter une colonne DateLivraison (ou un identifiant de livraison) aux tables Elements et Controles ; une table Livraisons (une ligne par livraison) reliée aux deux. Visuels : courbe du taux de conformité par livraison ; histogramme empilé des écarts par exigence et par livraison ; tableau des écarts de la dernière livraison.

**Exercice 6.** Où est le code (dépôt, version) ? Qui en est propriétaire ? D'où viennent les codes corrects (registre de la GMAO) ? La maquette source est-elle conservée ? Y a-t-il un journal des modifications ? Le script a-t-il été testé sur un jeu conforme et un jeu fautif ? Quelles versions de bibliothèques ? Où s'exécute-t-il (confidentialité) ? Sans réponses satisfaisantes, on ne l'utilise pas sur une livraison contractuelle.

**Exercice 7.** La comparaison signale une suppression (ancien GlobalId) et un ajout (nouveau GlobalId) avec le même nom : l'objet a probablement été recréé ; c'est sans conséquence pour la GMAO puisqu'une porte n'y est pas inscrite comme actif, mais c'est à noter dans le rapport. Le contrôle EX-ARC-001 signale « EI60 » hors liste. La chaîne ne doit ni rapprocher automatiquement les deux objets par leur nom, ni corriger « EI60 » en « EI 60 » : elle signale, le titulaire corrige dans sa maquette.

# Questions d'auto-évaluation

1. Que signifient les lettres ETL, et quelle étape ajoute-t-on pour un tableau de bord ?
2. Pourquoi séparer l'enrichissement des autres étapes ?
3. Quelle est la clé de jointure entre une table d'éléments, une table de contrôles et un registre des actifs ?
4. Où s'exécute le traitement IFC dans IfcFlow, et sous quelle licence l'outil est-il publié ?
5. Quelle fonction d'IfcOpenShell donne les jeux de propriétés d'un élément ?
6. Pourquoi indiquer la version d'IfcOpenShell dans la cellule d'installation du carnet ?
7. Pourquoi la logique de contrôle ne doit-elle pas être écrite dans Power BI ?
8. Quelles sont les limites de la source « Script Python » de Power BI indiquées par Microsoft ?
9. Citez les six règles de gouvernance du module.
10. Une maquette d'hôpital peut-elle être déposée dans Colab ? À quelles conditions ?

**Réponses.** 1 Extract, Transform, Load ; la visualisation ; 2 c'est la seule étape qui écrit dans une maquette : on la trace et on protège la source ; 3 le GlobalId ; 4 dans le navigateur (WebAssembly, IfcOpenShell par Pyodide) ; GNU AGPL-3.0 ; 5 ifcopenshell.util.element.get_psets ; 6 pour obtenir le même résultat quand la bibliothèque évolue (reproductibilité) ; 7 elle ne serait ni testée ni rejouable hors du rapport ; 8 tables pandas seulement, 30 minutes au plus, chemins absolus, Python de python.org recommandé, pas de tables imbriquées ; 9 dépôt versionné, règles en paramètres, source en lecture seule, environnement figé, tests et relecture, traçabilité des sorties ; 10 seulement avec l'accord écrit du maître d'ouvrage, conformément à sa stratégie de sécurité ; sinon exécuter le carnet en local.

# Résumé du module

- Une **chaîne de données** transforme chaque livraison IFC en informations de décision : **extraire, transformer, (enrichir), charger, visualiser**.
- **IfcFlow** permet de construire ces traitements avec des **nœuds**, dans le navigateur ; le **script** prend le relais pour les traitements contractuels.
- Dans **Colab**, IfcOpenShell ouvre et interroge une maquette en quelques lignes ; la version est figée et la confidentialité vérifiée.
- Le script du cours produit l'**inventaire**, **contrôle** des règles paramétrées et **enrichit** une copie de la maquette depuis le registre des actifs, avec un journal.
- **Power BI** affiche des tables reliées par le **GlobalId** ; la logique reste dans le script testé.
- Six règles de **gouvernance** rendent les chiffres justifiables : dépôt, paramètres, source en lecture seule, environnement figé, tests, traçabilité.

**Pièce à produire :** la chaîne de traitement du projet de l'apprenant (carnet ou script, règles en paramètres, tables, maquette de tableau de bord) et sa fiche de gouvernance.

#! Points vérifiés et points non vérifiés

| Point | État au 14/12/2026 |
| --- | --- |
| Bibliothèque chaine_donnees_bim.py, exemple CHU (4 écarts, 7 modifications, 3 écarts après enrichissement) | Testé (pytest) |
| Carnet Colab | Toutes les cellules exécutées hors Colab par un test automatique (Python 3.13.18, IfcOpenShell 0.9.0.post1, pandas 3.1.2) ; **non exécuté dans Colab** |
| Version de Python de Colab (2026.10 : Python 3.13.18) | Vérifié sur la FAQ des versions d'environnement de Colab |
| IfcOpenShell 0.9.0.post1 sur PyPI (Python 3.10 à 3.15) | Vérifié sur PyPI |
| IfcFlow : licence, fonctionnement dans le navigateur, liste des nœuds | Vérifié sur le dépôt public ; **outil non testé** |
| Power BI : source Script Python et ses limites | Vérifié dans la documentation Microsoft ; **rapport non construit** |
| Visuel « IFC Viewer » de Flinker GmbH | Fiche de la place de marché consultée ; non testé |
| Mesures DAX du module | Non testées dans Power BI |

#! Références citées dans ce module

| Référence | Usage | Statut au 14/12/2026 |
| --- | --- | --- |
| IfcOpenShell 0.9.0.post1 (PyPI), ifcopenshell.util.element | Lecture et écriture IFC en Python | Version utilisée et testée |
| IfcFlow (dépôt louistrue/ifc-flow, ifcflow.com) | Outil visuel à nœuds | Dépôt consulté ; non testé |
| Google Colab, FAQ des versions d'environnement | Exécution du carnet | Consultée |
| Microsoft Learn, « Run Python scripts in Power BI Desktop » | Source Script Python de Power BI | Consultée |
| Microsoft Marketplace, « IFC Viewer » (Flinker GmbH) | Visuel IFC pour Power BI | Consultée ; non testé |
| ISO 19650-5:2020 | Sécurité de l'information | En vigueur ; aucune clause citée |
| Loi marocaine 09-08 | Données personnelles | Citée sans analyse juridique |
