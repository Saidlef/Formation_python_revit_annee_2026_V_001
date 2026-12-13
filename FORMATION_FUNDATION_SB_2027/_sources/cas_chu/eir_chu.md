---
titre: "CHU — Exigences d'échange d'information (EIR)"
sous_titre: "Cas complet : centre hospitalier universitaire fictif et générique, plateau technique et hospitalisation"
version: "1.0 — exemple pédagogique"
---

#! Avertissement

> [Exemple pédagogique] Ce document est un exemple de formation. Le CHU est fictif et générique : aucun maître d'ouvrage réel n'est désigné. Les valeurs techniques, les formats d'identifiants, les délais et les clauses sont des exemples à adapter et, pour les clauses, à faire valider par le service juridique du maître d'ouvrage. Les classes, types prédéfinis et propriétés IFC cités ont été vérifiés dans les schémas IFC4X3_ADD2 et IFC2X3 fournis avec IfcOpenShell 0.9.0 (13/12/2026).

**Pièces du cas (dossier 03_EXEMPLES/Cas_CHU).**

| Livrable | Fichier |
| --- | --- |
| L1 Questionnaire et registre des besoins | Cas_CHU_Matrices.xlsx, feuilles Questionnaire et Registre |
| L2 Matrice des exigences | Cas_CHU_Matrices.xlsx, feuille Exigences |
| L3 Matrice des usages | Cas_CHU_Matrices.xlsx, feuille Usages |
| L4 Matrice LOIN | Cas_CHU_Matrices.xlsx, feuille LOIN |
| L5 Table de classification | Cas_CHU_Matrices.xlsx, feuille Classification |
| L6 Dictionnaire des propriétés | Cas_CHU_Matrices.xlsx, feuille Dictionnaire |
| L7 EIR | Ce document |
| L8 IDS validés et testés | IDS/IFC4X3, IDS/IFC2X3, IFC_Test |
| L9 Protocole et rapport de contrôle | Cas_CHU_Rapport_Controle.docx, dossier Rapports |
| L10 Clauses contractuelles | Annexe A de ce document |

# Objet, périmètre et statut du document

Le présent document fixe les exigences d'échange d'information du maître d'ouvrage pour la construction d'un CHU (bâtiment principal : plateau technique, urgences, hospitalisation). Il s'applique à toutes les équipes de production, des études à la réception, pour les lots architecture, structure, CVC, fluides médicaux, électricité (courants forts et alimentation de secours), sécurité incendie, ascenseurs et plomberie.

Il est une pièce contractuelle du marché, au rang fixé par le CPS (annexe A, clause C1). Version 1.0 du 13/12/2026.

# Présentation du projet et du maître d'ouvrage

> [Exemple pédagogique] CHU d'environ 500 lits, bâtiment principal R+6 sur deux niveaux de sous-sol ; plateau technique comprenant blocs opératoires, réanimation et imagerie. Maître d'ouvrage public ; exploitation assurée par les services techniques et biomédicaux du CHU, qui disposent d'une GMAO.

L'établissement reste en exploitation pendant des décennies : l'information livrée à la réception doit permettre de démarrer la maintenance, les contrôles réglementaires et la gestion du patrimoine sans ressaisie.

# Objectifs du maître d'ouvrage

Les objectifs sont issus des entretiens menés avec la direction, les services techniques, la sécurité, le biomédical et le service des marchés (questionnaire en feuille Questionnaire du classeur). Chaque exigence du chapitre 7 renvoie à au moins une de ces décisions.

{{REGISTRE}}

# Usages BIM retenus

Les usages ci-dessous sont retenus parce qu'ils servent au moins une décision du chapitre 3. Les usages non retenus sont indiqués, avec leur justification, pour éviter tout malentendu sur l'étendue des prestations.

{{USAGES}}

Les quantités extraites des maquettes sont **informatives** : elles ne remplacent pas les métrés contractuels.

# Acteurs, rôles et responsabilités

| Rôle | Acteur (exemple) | Responsabilité informationnelle |
| --- | --- | --- |
| Maître d'ouvrage | Direction du CHU, direction des projets | Valide les exigences, accepte ou refuse les livraisons |
| Assistant à maîtrise d'ouvrage BIM | Prestataire désigné | Rédige l'EIR, lance les contrôles, rédige les rapports |
| Partie désignée principale | Maîtrise d'œuvre, puis entreprise générale | Remet le BEP, coordonne les équipes de production |
| Équipes de production | BET, entreprises par lot, ascensoriste | Produisent l'information exigée |
| Utilisateurs finaux | Services techniques, biomédical, sécurité | Valident les données d'exploitation |

# Références normatives et documents applicables

| Référence | Usage dans cet EIR | Statut au 13/12/2026 |
| --- | --- | --- |
| ISO 19650-1:2018 et ISO 19650-2:2018 | Concepts et processus | En vigueur, révision en cours |
| ISO 7817-1:2024 | Niveau d'information nécessaire | En vigueur |
| ISO 16739-1:2024 (IFC 4.3) | Format d'échange de référence | En vigueur |
| IFC2x3 | Variante admise (chapitre 11) | Version antérieure |
| IDS 1.0 (buildingSMART) | Règles de contrôle | Version finale, juin 2024 |
| Uniclass 2015 | Classification des systèmes (codes vérifiés) | Tables Ss v1.44 |
| Décret n° 2-22-431 relatif aux marchés publics | Cadre du marché | En vigueur depuis le 1er septembre 2023 ; aucun article cité |

# Exigences d'information

Chaque exigence comporte un identifiant, la décision qu'elle sert, un responsable, un objet, l'information demandée, un jalon, une méthode de contrôle et un critère d'acceptation. La matrice complète figure dans la feuille Exigences du classeur.

{{EXIGENCES}}

> [Pratique] Les exigences EX-GEN-102, EX-BIO-101 et EX-DOC-101 ne sont pas traduisibles en IDS : elles sont contrôlées par revue (chapitre 14).

# Niveau d'information nécessaire

Le niveau d'information nécessaire est défini, conformément aux principes de l'ISO 7817-1:2024, par objet, usage, jalon et acteur, selon trois composantes : géométrie, information alphanumérique, documentation. Aucune échelle « LOD » globale ne s'y substitue.

{{LOIN}}

# Classification et identification

Quatre informations sont portées dans quatre champs distincts : classe IFC, code de classification, code article BPU, identifiant d'actif. La classification est portée par une référence de classification IFC. Les codes Uniclass 2015 cités ont été vérifiés sur le site officiel NBS le 13/12/2026 (tables Products et Systems v1.44) ; tout code ajouté doit l'être de la même façon.

{{CLASSIFICATION}}

Les identifiants d'actifs suivent la codification de la GMAO du CHU. Les formats CHU-CTA-NNN, CHU-GE-NNN et CHU-ASC-NNN sont des exemples pédagogiques.

# Dictionnaire des propriétés

Une propriété standard IFC est utilisée chaque fois qu'elle existe. Les propriétés propres au maître d'ouvrage sont rangées dans les jeux MOA_Hopital, MOA_Exploitation et MOA_Marche (jamais préfixés Pset_). Le dictionnaire donne, pour chaque propriété, son équivalent en IFC2x3.

{{DICTIONNAIRE}}

# Formats et standards d'échange

- **IFC 4.3** (IFC4X3_ADD2) est le format de référence des livraisons.
- **IFC2x3** est admis si un titulaire justifie, dans son BEP, que ses logiciels ne permettent pas un export IFC 4.3 fiable. Les règles de la variante (chapitre 18 et feuille Differences_IFC2x3) s'appliquent alors.
- **BCF** pour les anomalies ; **PDF** pour les documents ; **tableur** pour les données tabulaires.

Différences prises en compte entre les deux versions :

{{DIFFERENCES}}

# Environnement commun de données, nommage et états

Le CDE est fourni par le maître d'ouvrage. Les conteneurs d'information passent par les états « en cours », « partagé », « publié » et « archivé ». Toute livraison contractuelle est déposée dans l'état « partagé » et n'est publiée qu'après acceptation. Le nommage des fichiers suit la convention annexée au BEP.

# Jalons et plan de livraison

| Jalon | Contenu principal | Exigences concernées |
| --- | --- | --- |
| APD | Maquettes de conception, tableau des locaux, liste biomédicale | EX-ARC-101, EX-BIO-101 |
| DCE | Maquettes de consultation, rapprochement BPU | EX-GEN-102 |
| EXE | Maquettes d'exécution coordonnées | EX-GEN-101 |
| DOE | Modèle tel que construit, documents liés | EX-ARC-102, EX-CVC-101, EX-DOC-101 |
| Réception | Données d'exploitation des équipements | EX-ELE-101, EX-ASC-101 |

# Méthode de vérification

Chaque livraison IFC est contrôlée par l'assistant à maîtrise d'ouvrage avec les fichiers IDS de l'annexe B, de la même version IFC que la livraison, à l'aide d'IfcTester ou d'un outil dont les résultats ont été comparés sur les fichiers de test du cas. Le contrôle est réalisé dans un délai de cinq jours ouvrés (exemple). Les exigences non couvertes par IDS font l'objet d'une revue consignée dans le même rapport. Le protocole détaillé figure dans Cas_CHU_Rapport_Controle.docx.

# Critères d'acceptation et non-conformités

Une livraison est acceptée lorsque toutes les exigences de seuil 100 % sont satisfaites et qu'aucun objet générique n'est présent. Toute non-conformité fait l'objet d'une anomalie BCF rattachée à l'objet. Le titulaire livre une version corrigée dans un délai de dix jours ouvrés (exemple). Les conséquences contractuelles sont fixées par le CPS (annexe A, clause C5).

# Réception et DOE numérique

Le DOE numérique comprend le modèle IFC tel que construit, conforme aux exigences des chapitres 7 à 10, et les documents liés (EX-DOC-101) : PV d'essais des groupes électrogènes, PV de mise en service des CTA, déclarations de conformité et notices des ascenseurs, PV de classement au feu des portes.

# Exploitation, GMAO et modèle d'information de l'actif

Les équipements maintenables (CTA, groupes électrogènes, ascenseurs) sont importés dans la GMAO du CHU à partir des données contrôlées. Le contrôle IDS est réalisé **avant** l'import : un identifiant d'actif hors format bloque l'import ou crée un doublon. Après réception, le maître d'ouvrage tient à jour le modèle d'information de l'actif.

# Annexes

## Annexe A — Clauses types (à valider juridiquement)

> [Pratique] Ces clauses sont des exemples. Elles doivent être validées par le service juridique et des marchés du maître d'ouvrage avant toute utilisation.

| N° | Objet | Clause type |
| --- | --- | --- |
| C1 | Renvoi | Le présent EIR, version 1.0, et ses annexes (classeur Cas_CHU_Matrices.xlsx, fichiers IDS des dossiers IFC4X3 et IFC2X3) font partie intégrante du marché, au rang [à définir] des pièces constitutives. |
| C2 | BEP | Le titulaire remet un BEP dans un délai de [durée] après la notification ; il y précise la version IFC de ses livraisons. Après acceptation, le BEP est intégré au marché. |
| C3 | Livraisons | Les livraisons d'information sont effectuées aux jalons du chapitre 13, dans le CDE du maître d'ouvrage. |
| C4 | Contrôle | Chaque livraison est contrôlée selon le chapitre 14 ; le rapport est notifié au titulaire. |
| C5 | Non-conformités | Le titulaire corrige les non-conformités dans un délai de [durée]. Les conséquences d'un refus sont celles prévues à l'article [à définir] du CPS. |
| C6 | Réception | L'acceptation de la livraison DOE et des données de réception est une condition de [à définir]. |
| C7 | Modifications | Toute modification de l'EIR fait l'objet d'un avenant ou d'un ordre de service, selon le cadre réglementaire applicable. |
| C8 | Droits d'usage | Le maître d'ouvrage peut utiliser, modifier et transmettre les modèles et données livrés pour l'exploitation, la maintenance et les travaux ultérieurs. |
| C9 | Sécurité de l'information | Les plans des locaux techniques et des installations de secours sont diffusés aux seules personnes désignées par le maître d'ouvrage. |

## Annexe B — Fichiers IDS

| Fichier | Spécifications | Versions |
| --- | --- | --- |
| IDS-CHU-ARC-001_Locaux_et_portes | EX-ARC-101, EX-ARC-102 | IFC4X3, IFC2X3 |
| IDS-CHU-CVC-001_CTA_zones_maitrisees | EX-CVC-101 | IFC4X3, IFC2X3 |
| IDS-CHU-ELE-001_Groupes_electrogenes | EX-ELE-101 | IFC4X3, IFC2X3 |
| IDS-CHU-GEN-001_Ascenseurs_et_objets_generiques | EX-ASC-101, EX-GEN-101 | IFC4X3, IFC2X3 |

Tous les fichiers ont été validés contre le schéma XSD IDS 1.0 et testés avec IfcTester 0.9.0 sur un IFC conforme et un IFC fautif de chaque version (résultats dans Cas_CHU_Rapport_Controle.docx).

## Annexe C — Conventions de la variante IFC2x3

Conventions retenues et validées le 13/12/2026 :

- Les groupes électrogènes sont des IfcEnergyConversionDevice typés par un IfcElectricGeneratorType de type USERDEFINED dont l'attribut ElementType vaut ENGINEGENERATOR. En IFC2x3, l'énumération ne contient que USERDEFINED et NOTDEFINED ; la valeur ENGINEGENERATOR n'apparaît qu'à partir d'IFC4.
- Les ascenseurs sont des IfcTransportElement dont l'attribut OperationType vaut ELEVATOR. À partir d'IFC4, cet attribut devient PredefinedType.
- La date de mise en service et l'identifiant d'actif sont portés par le jeu MOA_Exploitation.
