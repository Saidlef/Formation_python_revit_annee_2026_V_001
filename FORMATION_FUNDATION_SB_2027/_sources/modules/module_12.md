---
titre: Atelier Plannerly
sous_titre: Construire et suivre un EIR dans une plateforme de gestion des exigences (atelier non testé)
version: "1.0 — production d'ensemble des modules 2 à 15"
fichier: Module_12_Atelier_Plannerly.docx
---

#! Fiche du module

| Rubrique | Contenu |
| --- | --- |
| Bloc | E. Contrôler |
| Durée | 4 heures |
| Niveau | Intermédiaire |
| Pièce du dossier de l'apprenant | EIR du projet structuré dans une plateforme, ou à défaut dans les tableurs du cours |
| Statut de l'atelier | **Non testé** : rédigé d'après la documentation publique de l'éditeur, sans compte disponible |

> [Pratique] Avertissement. Cet atelier n'a pas pu être rejoué sur un compte Plannerly. Les noms d'espaces et d'actions sont repris de la documentation publique consultée le 13/12/2026 ; l'interface peut différer. Chaque étape est à confirmer sur la plateforme avant d'être enseignée. Le contenu méthodologique (ce que l'on fait et pourquoi) reste valable avec n'importe quel outil.

# Objectifs pédagogiques

1. Comprendre ce qu'apporte une plateforme de gestion des exigences par rapport à des tableurs.
2. Transposer les matrices des modules 3 à 8 dans les espaces d'une plateforme.
3. Relier l'EIR, les exigences structurées et les fichiers IDS.
4. Suivre les livraisons et leur contrôle dans un même environnement.
5. Évaluer de façon critique ce qu'une plateforme fait réellement, en la testant sur les fichiers du cours.

# Prérequis

Modules 9 à 11 : EIR rédigé, fichiers IDS, protocole de contrôle.

# Explication théorique approfondie

## Pourquoi une plateforme

Les tableurs du cours suffisent pour construire un EIR. Une plateforme apporte surtout trois choses :

- **le partage** : tous les acteurs voient la même version des exigences ;
- **la traçabilité** : chaque exigence est reliée à son responsable, son jalon et son contrôle ;
- **l'intégration du contrôle** : les IFC livrés sont vérifiés là où les exigences sont écrites.

En contrepartie, elle crée une dépendance à un éditeur et à un abonnement. L'EIR contractuel doit rester exportable en formats ouverts (document, tableur, IDS).

## Les espaces utilisés dans l'atelier

D'après la documentation publique, Plannerly s'organise en espaces. L'atelier en utilise quatre :

| Espace | Usage dans l'atelier | Correspondance dans le cours |
| --- | --- | --- |
| Docs | Rédiger le texte de l'EIR | Module 9 |
| Scope | Structurer les exigences par objet, responsable et jalon | Modules 4, 6, 7, 8 |
| Verify | Contrôler les IFC livrés, notamment à partir d'IDS | Modules 10 et 11 |
| File Manager | Stocker les livrables | CDE (module 2) |

> [Norme] Le journal des modifications de l'éditeur mentionne l'import et l'export de fichiers IDS, une aide à la saisie reliée au bSDD et le contrôle dans Verify. Ces fonctions n'ont pas été testées pour ce cours.

## Ce que la plateforme ne fait pas à votre place

- Elle ne décide pas des besoins : le registre (module 3) reste un travail d'entretien.
- Elle ne garantit pas que les propriétés existent : le dictionnaire (module 8) doit être vérifié.
- Elle ne rend pas l'EIR contractuel : c'est le rôle du CPS (module 13).

# Schémas explicatifs

![Les quatre espaces utilisés dans l'atelier](schema:m12_plannerly)

# Exemple simple

> [Exemple pédagogique] Transposer une exigence.

L'exigence EX-ARC-001 (degré coupe-feu des portes) devient, dans l'espace de structuration : un objet « Portes », un responsable « entreprise menuiserie », un jalon « DOE », une information « Pset_DoorCommon.FireRating », et un lien vers le fichier IDS-ARC-001 importé dans l'espace de contrôle. Le texte de l'EIR (chapitre 7) renvoie à cette ligne par son identifiant.

# Exemple professionnel

> [Exemple pédagogique] Déroulé de l'atelier en quatre séquences d'une heure. Étapes à confirmer sur la plateforme.

| Séquence | Espace | Actions | Contrôle de fin de séquence |
| --- | --- | --- | --- |
| 1 | Docs | Créer le projet cas A ; coller le plan en 18 chapitres ; rédiger les chapitres 1 à 6 | Plan complet, versions notées |
| 2 | Scope | Créer les lignes d'exigences EX-ARC-001, EX-STR-001, EX-CVC-001, EX-GEN-001 et 002 avec objet, responsable, jalon et propriétés | Chaque ligne a un identifiant et un jalon |
| 3 | Verify | Importer les six fichiers IDS du cours ; charger Cas_A_Batiment_conforme.ifc puis Cas_A_Batiment_fautif.ifc | Résultats identiques à la synthèse IfcTester (module 11) |
| 4 | File Manager | Déposer les livrables et les rapports ; exporter l'EIR et les exigences en formats ouverts | Export réussi ; EIR lisible hors plateforme |

**Critère clé de la séquence 3.** Si la plateforme ne trouve pas les mêmes non-conformités qu'IfcTester sur les fichiers de test (porte P02, mur M02, poutre B01, poteau C01, CTA 01, objet générique), il faut comprendre pourquoi avant de s'en servir pour accepter ou refuser une livraison.

# Application sur un projet marocain

> [Exemple pédagogique]

Avant d'adopter une plateforme en ligne, un maître d'ouvrage public marocain doit vérifier :

1. **L'hébergement des données** : où sont stockées les données du projet, et ce que permet la réglementation applicable à l'organisme (point à faire valider par son service juridique et informatique).
2. **Le mode d'achat** : un abonnement logiciel relève des règles de la commande publique.
3. **La réversibilité** : export complet en formats ouverts, à la fin du marché ou de l'abonnement.
4. **La langue** : interface et exports utilisables par les équipes et les entreprises.

Si ces conditions ne sont pas réunies, les tableurs du cours, les fichiers IDS et IfcTester permettent de mener le même processus.

# Procédure étape par étape

1. Vérifier les conditions d'adoption (hébergement, achat, réversibilité).
2. Créer le projet et les rôles des acteurs.
3. Rédiger ou importer le texte de l'EIR.
4. Structurer les exigences à partir de la matrice des exigences.
5. Importer les fichiers IDS.
6. Tester avec l'IFC conforme et l'IFC fautif du cours ; comparer avec IfcTester.
7. Ouvrir la plateforme aux titulaires ; leur montrer exigences et contrôles.
8. À chaque livraison : contrôle, rapport, anomalies, décision.
9. Exporter régulièrement l'EIR et les résultats en formats ouverts.

# Tableau récapitulatif

| Besoin | Avec une plateforme | Sans plateforme (outils du cours) |
| --- | --- | --- |
| Rédiger l'EIR | Espace de rédaction | Modèle Word |
| Structurer les exigences | Espace de structuration | Matrices en tableur |
| Contrôler les IFC | Espace de contrôle avec IDS | IfcTester + rapports HTML/BCF |
| Stocker | Gestionnaire de fichiers | CDE du projet |
| Réversibilité | À vérifier contractuellement | Native (formats ouverts) |

# Erreurs fréquentes

1. Croire qu'acheter une plateforme suffit à produire un bon EIR.
2. Ne pas comparer ses résultats de contrôle avec un outil de référence.
3. Rendre l'EIR contractuel seulement « dans la plateforme », sans export.
4. Négliger la question de l'hébergement des données.
5. Enseigner des manipulations d'interface sans les avoir vérifiées.

# Bonnes pratiques

1. Méthode d'abord, outil ensuite.
2. Tester l'outil sur des fichiers dont on connaît le résultat.
3. Garder l'EIR contractuel en formats ouverts.
4. Vérifier hébergement, achat et réversibilité avant adoption.
5. Dater et versionner tout ce qui est exporté.

# Exercice d'application

Vous devez conseiller un maître d'ouvrage public sur l'adoption d'une plateforme de gestion des exigences. Rédigez une note d'une page : critères de choix, test d'acceptation à réaliser avec les fichiers du cours, alternative sans plateforme.

# Corrigé détaillé

**Éléments attendus dans la note (exemple pédagogique).**

1. **Critères** : support d'IDS 1.0 ; export en formats ouverts (document, tableur, IDS, BCF) ; hébergement conforme aux règles de l'organisme ; coût et mode d'achat ; langue ; gestion des droits par acteur.
2. **Test d'acceptation** : importer les six IDS du cours ; contrôler les quatre IFC de test ; comparer avec la synthèse IfcTester : mêmes objets non conformes, mêmes raisons. Tout écart doit être expliqué par l'éditeur.
3. **Alternative** : matrices en tableur, IDS, IfcTester et CDE existant ; même processus, moins d'intégration.
4. **Recommandation** : démarrer par un projet pilote, sans rendre la plateforme obligatoire pour les titulaires tant que le test d'acceptation n'est pas passé.

Barème sur 20 : critères (6), test d'acceptation (8), alternative (3), recommandation (3).

# Questions d'auto-évaluation

1. Cet atelier a-t-il été testé sur un compte ? a) Oui ; b) Non.
2. Quel test réaliser avant d'utiliser le contrôle d'une plateforme pour une réception ?
3. Pourquoi garder l'EIR en formats ouverts ?
4. La plateforme rend-elle l'EIR contractuel ?
5. Peut-on mener le processus du cours sans plateforme ?

**Réponses.** 1 b ; 2 comparer ses résultats avec IfcTester sur les fichiers de test ; 3 pour la réversibilité et la valeur contractuelle ; 4 non, c'est le CPS ; 5 oui.

# Résumé du module

- Une plateforme apporte **partage, traçabilité et contrôle intégré**, au prix d'une dépendance à un éditeur.
- L'atelier transpose les matrices du cours dans quatre espaces : rédaction, structuration, contrôle, stockage.
- **Atelier non testé** : chaque manipulation est à confirmer sur la plateforme.
- Tout outil se valide sur les **fichiers de test** du cours avant de servir à une réception.

**Pièce à produire :** l'EIR du projet structuré dans une plateforme, ou dans les tableurs du cours.

#! Références citées dans ce module

| Référence | Usage | Statut au 13/12/2026 |
| --- | --- | --- |
| Plannerly (journal des modifications) | Fonctions IDS et Verify | Documentation éditeur ; non testé |
| IDS 1.0 | Fichiers importés | Version finale, juin 2024 |
| IfcTester 0.9.0 | Outil de comparaison | Testé dans ce cours |
