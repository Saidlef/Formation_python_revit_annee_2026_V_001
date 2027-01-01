---
titre: Cas pratiques complets
sous_titre: "Cas A, bâtiment tertiaire, et cas B, poste source HT/MT : de la décision du maître d'ouvrage à l'actif en GMAO"
version: "1.1 — équipes, planning de livraison, repère et sécurité des deux cas"
fichier: Module_14_Cas_pratiques.docx
---

#! Fiche du module

| Rubrique | Contenu |
| --- | --- |
| Bloc | F. Contractualiser et appliquer |
| Durée | 8 heures |
| Niveau | Avancé |
| Pièce du dossier de l'apprenant | Dossier complet d'un des deux cas, repris et adapté |
| Fichiers associés | 03_EXEMPLES/Cas_Batiment, 03_EXEMPLES/Cas_Poste_Source_HT_MT, 04_IDS |

> [Exemple pédagogique] Les deux cas sont fictifs. Toutes les valeurs techniques (tensions, puissances, surfaces, délais, formats d'identifiants) sont des exemples pédagogiques. Le cas B ne désigne aucun maître d'ouvrage réel.

# Objectifs pédagogiques

1. Dérouler sur un projet complet la chaîne du cours : besoins, exigences, usages, LOIN, classification, dictionnaire, EIR, IDS, contrôle, contrat.
2. Adapter la méthode à deux natures d'ouvrage très différentes.
3. Vérifier la cohérence de bout en bout : chaque information exigée sert une décision et est contrôlée.
4. Préparer le passage à l'exploitation : DOE numérique, données GMAO, identifiants d'actifs.
5. Organiser les deux projets : équipes, responsabilités, planning de livraison, repère commun et sécurité.

# Prérequis

Modules 1 à 13.

# Explication théorique approfondie

## Pourquoi deux cas

Le cas A est un **bâtiment** : plusieurs disciplines, de nombreux objets, des enjeux de surfaces, de sécurité incendie et de maintenance. Le cas B est une **infrastructure électrique** : peu d'objets, mais des équipements de forte valeur, une exploitation exigeante et une GMAO déjà en place chez l'exploitant. La méthode est la même ; les priorités diffèrent.

## Le fil de cohérence

Pour chaque cas, on suit une même chaîne d'identifiants :

- décision du registre **D-xx** ;
- exigence **EX-DOM-NNN** ;
- ligne LOIN **LOIN-DOM-NN** ;
- propriétés **PR-DOM-NNN-NN** ;
- spécification **IDS-xxx** ;
- ligne du rapport de contrôle.

Un auditeur doit pouvoir partir de n'importe quelle anomalie et remonter jusqu'à la décision qui la justifie.

> [Exemple pédagogique] **Le fil se casse, puis se répare (cas A).** Un auditeur part de la ligne « CTA-02, numéro de série absent ». IDS-CVC-001, puis PR-CVC-001-03, puis LOIN-CVC-01, puis EX-CVC-001, puis D-03 : le fil tient. Il prend ensuite une propriété « niveau sonore » de la maquette : aucune ligne du dictionnaire, aucune exigence. Soit le besoin existe et manque au registre, soit quelqu'un produit une donnée que personne n'a demandée.

## Ce qui a été réellement testé

Les fichiers IDS et IFC des deux cas existent dans le dossier 04_IDS. Ils ont été validés et contrôlés (module 11). Les fichiers IFC de test ne contiennent **pas de géométrie** : ils servent à tester les données, pas la coordination.

> [Exemple pédagogique] **Ce que l'on peut affirmer, et ce que l'on ne peut pas.** On peut dire : « IDS-ELE-001 refuse TR2 dans le fichier fautif du cas B », car le contrôle a été exécuté et le rapport existe. On ne peut pas dire : « les massifs du cas B sont bien placés », car ces fichiers n'ont pas de géométrie. Dans vos propres rapports, séparez de la même façon ce qui est contrôlé et ce qui est supposé.

# Schémas explicatifs

![Cas B : d'un équipement installé à un actif en GMAO](schema:m14_actif)

# Exemple simple

> [Exemple pédagogique] La chaîne pour une seule information, dans chaque cas.

| Maillon | Cas A : degré coupe-feu des portes | Cas B : identifiant d'actif des transformateurs |
| --- | --- | --- |
| Décision | D-02 : planifier les contrôles réglementaires | D-B03 : créer les actifs en GMAO sans ressaisie |
| Exigence | EX-ARC-001 | EX-ELE-001 |
| LOIN | LOIN-ARC-01 (DOE) | LOIN-ELE-01 (réception) |
| Propriété | PR-ARC-001-01 : Pset_DoorCommon.FireRating | PR-ELE-001-07 : Pset_ConstructionOccurence.AssetIdentifier |
| IDS | IDS-ARC-001 (liste fermée) | IDS-ELE-001 (motif PS-XXX-TR-NNN) |
| Contrôle du fichier fautif | Porte P02 « 60 minutes » refusée | Transformateur TR2 « TR2 » refusé |

# Exemple professionnel

## Cas A — Siège administratif (bâtiment tertiaire)

> [Exemple pédagogique]

**Contexte.** Maître d'ouvrage public, siège administratif d'environ 8 000 m², R+4 sur un niveau de sous-sol, structure en béton armé, lots architecture, structure, électricité, CVC, plomberie, sécurité incendie. Marché de travaux en entreprise générale.

**Extrait du registre des besoins.**

| ID | Décision | Utilisateur | Jalon |
| --- | --- | --- | --- |
| D-01 | Arrêter le coût d'objectif et vérifier les métrés | Économiste, service des marchés | APD, DCE |
| D-02 | Planifier les contrôles réglementaires de sécurité incendie | Service patrimoine | DOE |
| D-03 | Démarrer la maintenance des équipements techniques | Exploitant | DOE |
| D-04 | Vérifier les surfaces par rapport au programme | Direction de projet | APD |
| D-05 | Rapprocher les objets des articles du BPU | Service des marchés | DCE |

**Usages retenus** (module 5) : 1, 2, 3, 4, 5, 6, 10, 11, 12.

**Matrice des exigences (extrait).**

| Exigence | Objet (IFC) | Information | Jalon | Contrôle | Critère |
| --- | --- | --- | --- | --- | --- |
| EX-ARC-001 | IfcDoor, DOOR | FireRating (liste fermée) | DOE | IDS-ARC-001 | 100 % |
| EX-ARC-010 | IfcSpace | Name, NetPlannedArea | APD | IDS + revue | 100 % |
| EX-STR-001 | IfcBeam, IfcColumn | LoadBearing, StrengthClass | APD puis EXE | IDS-STR-001 | 100 % |
| EX-CVC-001 | IfcUnitaryEquipment, AIRHANDLER | Manufacturer, ModelReference, SerialNumber, InstallationDate | DOE | IDS-CVC-001 | 100 % |
| EX-ELE-002 | IfcElectricDistributionBoard, DISTRIBUTIONBOARD | RatedCurrent, IP_Code, Manufacturer | DOE | IDS (à écrire) | 100 % |
| EX-PLB-001 | IfcPump | Manufacturer, SerialNumber | DOE | IDS (à écrire) | 100 % |
| EX-SSI-001 | IfcFireSuppressionTerminal, SPRINKLER | ActivationTemperature (Pset_FireSuppressionTerminalTypeSprinkler) | DOE | IDS (à écrire) | 100 % |
| EX-SSI-002 | IfcAlarm, BREAKGLASSBUTTON | Manufacturer, AssetIdentifier | DOE | IDS (à écrire) | 100 % |
| EX-GEN-001 | IfcWall | Classification du MOA | DCE | IDS-GEN-001 | 100 % |
| EX-GEN-002 | Tous | Aucun IfcBuildingElementProxy | Toutes | IDS-GEN-001 | zéro |

Les classes, types prédéfinis et propriétés de ce tableau ont été vérifiés dans le schéma IFC 4.3 (IfcOpenShell 0.9.0). Les exigences marquées « IDS (à écrire) » font l'objet de l'exercice.

**Classification.** Uniclass 2015 pour les systèmes (exemples vérifiés : Ss_25_10_32_70 murs porteurs en béton armé, Ss_20_20_75_70 poutres, Ss_20_30_75_70 poteaux, Ss_25_30_20_39 portes battantes) ; classification propre fictive CLASSIF_MOA_EXEMPLE pour les murs ; codes BPU : à renseigner depuis le BPU du marché.

**Contrôles réalisés.** Le fichier conforme passe les quatre IDS du cas A ; le fichier fautif échoue sur chacune des six spécifications (module 11).

**Variante IFC2x3 du cas A.** Si le marché accepte des livraisons IFC2x3, les objets du cas A se traduisent ainsi (vérifié dans le schéma IFC2X3) :

| Objet | IFC 4.3 | IFC2x3 | Information qui change |
| --- | --- | --- | --- |
| Porte | IfcDoor, DOOR | IfcDoor, sans type prédéfini | Aucune (Pset_DoorCommon.FireRating identique) |
| Mur | IfcWall | IfcWall ou IfcWallStandardCase | L'IDS doit lister les deux classes |
| Poutre, poteau | IfcBeam BEAM, IfcColumn COLUMN | Sans type prédéfini | Classe de résistance dans MOA_Beton.ClasseResistance |
| CTA | IfcUnitaryEquipment, AIRHANDLER | IfcEnergyConversionDevice + IfcUnitaryEquipmentType AIRHANDLER | Date de mise en service dans MOA_Exploitation |
| Pompe | IfcPump | IfcFlowMovingDevice + IfcPumpType | Sélection par le type |
| Sprinkleur | IfcFireSuppressionTerminal, SPRINKLER | IfcFlowTerminal + IfcFireSuppressionTerminalType SPRINKLER | Propriétés portées par le type |
| Disjoncteur | IfcProtectiveDevice, CIRCUITBREAKER | IfcFlowController + IfcProtectiveDeviceType CIRCUITBREAKER | Sélection par le type |

Les fichiers Cas_A_Batiment_IFC2X3_conforme.ifc et Cas_A_Batiment_IFC2X3_fautif.ifc ont été contrôlés avec les quatre IDS de la variante : même résultat que pour IFC 4.3 (tout conforme d'un côté, chaque spécification en échec de l'autre).

**Équipes et responsabilités du cas A.** La partie désignante est l'établissement public. L'entreprise générale est partie désignée principale du marché de travaux. Les titulaires de lots sont ses sous-traitants : le marché contient donc la clause de répercussion C10 (module 13).

| Activité | Établissement public | Entreprise générale | Lot CVC | Lot menuiseries | Service patrimoine |
| --- | --- | --- | --- | --- | --- |
| Accepter le BEP | A/R | C | I | I | I |
| Écrire le TIDP de son lot | I | C | A/R (CVC) | A/R (menuiseries) | I |
| Contrôler avant partage | | I | A/R (CVC) | A/R (menuiseries) | |
| Coordonner et autoriser | I | A/R | C | C | |
| Accepter les données de maintenance | A | I | I | I | R |

Les lignes 2 et 3 regroupent deux activités distinctes, une par lot : chacune garde un seul A.

**Planning de livraison du cas A (extrait).**

| Conteneur | Exigences portées | Producteur | Jalon | Décision servie |
| --- | --- | --- | --- | --- |
| Maquette architecture (IFC) | EX-ARC-001, EX-ARC-010, EX-GEN-002 | Architecte, puis lot menuiseries | APD, DOE | D-02, D-04 |
| Maquette structure (IFC) | EX-STR-001 | BET structure, puis entreprise | APD, EXE | D-01 |
| Maquette CVC (IFC) et tableau des équipements | EX-CVC-001 | Lot CVC | DOE | D-03 |
| Procès-verbaux de classement des portes (PDF) | EX-ARC-001 | Lot menuiseries | DOE | D-02 |

Relisez ce tableau avec la matrice des exigences : EX-SSI-001, EX-SSI-002, EX-PLB-001, EX-ELE-002 et EX-GEN-001 n'y figurent pas encore. C'est le contrôle des « trous » du module 2, et la première chose à compléter.

**Repère commun du cas A.** Origine au croisement des axes A et 1, fichier de référence tenu par l'architecte, coordonnées à renseigner d'après le relevé du géomètre. Contrôle au premier échange sur deux croisements d'axes éloignés.

## Cas B — Poste source HT/MT générique

> [Exemple pédagogique]

**Contexte.** Poste de transformation HT/MT fictif (par exemple 60/22 kV), deux transformateurs de puissance, un bâtiment de commande, des massifs de fondation pour les portiques et les équipements, une charpente métallique de portiques. Maître d'ouvrage générique : exploitant d'un réseau électrique disposant d'une GMAO.

**Extrait du registre des besoins.**

| ID | Décision | Utilisateur | Jalon |
| --- | --- | --- | --- |
| D-B01 | Coordonner génie civil, charpente et équipements | Maîtrise d'œuvre | APD, EXE |
| D-B02 | Vérifier les métrés de génie civil et de charpente | Économiste | APD |
| D-B03 | Créer les actifs en GMAO sans ressaisie | Exploitant | Réception |
| D-B04 | Disposer des PV d'essais par équipement | Exploitant | Réception |

**Usages retenus** : 2, 3, 4, 5, 10, 11, 12 ; usage 13 en préparation seulement.

**Matrice des exigences (extrait).**

| Exigence | Objet (IFC) | Information | Jalon | Contrôle | Critère |
| --- | --- | --- | --- | --- | --- |
| EX-ELE-001 | IfcTransformer, VOLTAGE | PrimaryVoltage, SecondaryVoltage, MaximumApparentPower, TransformerVectorGroup, Manufacturer, SerialNumber, AssetIdentifier | Réception | IDS-ELE-001 | 100 % |
| EX-ELE-003 | IfcProtectiveDevice, CIRCUITBREAKER | Manufacturer, SerialNumber, AssetIdentifier | Réception | IDS (à écrire) | 100 % |
| EX-ELE-004 | IfcCableSegment, CABLESEGMENT | Nom, appartenance au circuit | EXE | Revue | 100 % des câbles HT |
| EX-STR-010 | IfcFooting, PAD_FOOTING | Type, LoadBearing | EXE | IDS-STR-002 | 100 % |
| EX-STR-011 | IfcMember | Matériau acier, Span | APD | IDS-STR-002 | 100 % |
| EX-DOC-001 | Équipements HT et MT | PV d'essais liés | Réception | Revue | 100 % |

**Du transformateur à l'actif GMAO.**

1. Le transformateur est posé et essayé.
2. L'entreprise met à jour l'objet IfcTransformer (type VOLTAGE) dans le modèle tel que construit.
3. Elle renseigne les propriétés du dictionnaire, dont l'identifiant d'actif au format de l'exploitant.
4. Le maître d'ouvrage contrôle avec IDS-ELE-001 : le fichier fautif révèle deux erreurs sur TR2 (couplage « YNd11 » hors liste IFC 4.3, identifiant « TR2 » hors format).
5. Après correction, les données sont exportées au format d'import de la GMAO et la fiche d'actif est créée.

**Classification.** Ss_70_20_25_89 (systèmes de transformateurs de transport et de distribution) en conception ; Pr_60_70_36_30 (transformateurs immergés) ou Pr_60_70_36_24 (transformateurs secs) à la réception, selon le produit posé. Codes vérifiés le 13/12/2026.

**Repère commun du cas B.** Le génie civil et les équipements n'ont pas la même tolérance. Les massifs se placent par rapport au relevé du terrain, les ancrages par rapport aux axes des portiques. Le fichier de référence relie les deux. Une erreur d'angle, invisible près de l'origine, peut déplacer un massif situé à l'autre bout du poste : d'où le contrôle sur deux points éloignés.

**Sécurité de l'information du cas B.** Un poste électrique est un ouvrage sensible. L'évaluation se fait avant d'ouvrir le CDE.

| Information | Sensibilité (exemple) | Qui y accède | Mesure |
| --- | --- | --- | --- |
| Terrassements, massifs, clôture courante | Faible | Tous les intervenants du marché | Droits par lot |
| Implantation des équipements HT, schémas unifilaires | Élevée | Personnes désignées | Espace séparé du CDE, téléchargement tracé |
| Contrôle d'accès, vidéosurveillance, réseau de commande | Très élevée | Liste nominative de l'exploitant | Hors du modèle fédéré ; remise selon les règles de l'exploitant |
| Données de maintenance | Moyenne | Exploitant, titulaire du lot | Export vérifié avant l'import en GMAO |

Trois conséquences sur les livrables : le modèle fédéré diffusé à tous ne contient pas les installations de sûreté ; les fiches détaillées ne sont pas envoyées par courriel ; le lieu d'hébergement du CDE est validé par l'exploitant au regard de la loi n° 05-20 (module 13). Ces niveaux sont fictifs : le classement réel appartient à l'exploitant.

**Variante IFC2x3 du cas B.** En IFC2x3, la classe IfcTransformer n'existe pas : chaque transformateur est un IfcEnergyConversionDevice relié à un objet type IfcTransformerType (VOLTAGE). Les caractéristiques assignées (PrimaryVoltage, SecondaryVoltage, MaximumApparentPower) sont portées **une fois par le type**, et chaque occurrence porte ce qui lui est propre : numéro de série et identifiant d'actif. Le couplage (TransformerVectorGroup) et le jeu Pset_ConstructionOccurence n'existent pas : l'identifiant d'actif passe dans MOA_Exploitation.IdentifiantActif, et le couplage, s'il est exigé, dans un jeu propre au maître d'ouvrage. Pour les semelles, Pset_FootingCommon n'existe pas : seul le type PAD_FOOTING est contrôlé.

Contrôle de Cas_B_Poste_Source_IFC2X3_fautif.ifc avec la variante : TR2 refusé (identifiant « TR2 »), semelle S01 refusée (STRIP_FOOTING), Portique M02 refusé (Span absente).

# Application sur un projet marocain

> [Exemple pédagogique]

Les deux cas sont situés au Maroc, dans un cadre de marchés publics (module 13). Points d'adaptation :

- **Langue** : EIR, dictionnaire et instructions IDS en français ; noms IFC inchangés.
- **BPU** : rapprochement objets-articles prévu, codes « à renseigner depuis le BPU du marché ».
- **Réglementation** : les exigences de sécurité incendie (cas A) et les règles de l'exploitant (cas B) priment ; l'EIR les sert, il ne les réécrit pas.
- **Exploitant** (cas B) : sa codification d'actifs et son format d'import sont des données d'entrée ; l'EIR ne les invente pas.

# Procédure étape par étape

1. Choisir un des deux cas.
2. Relire le registre et le compléter de deux décisions propres à votre contexte.
3. Mettre à jour la matrice des usages.
4. Compléter la matrice des exigences (au moins dix exigences).
5. Construire la matrice LOIN correspondante.
6. Compléter la table de classification (codes vérifiés uniquement).
7. Compléter le dictionnaire (propriétés vérifiées dans IFC 4.3).
8. Rédiger l'EIR en dix-huit chapitres.
9. Écrire les IDS manquants, les valider (XSD) et les tester (conforme et fautif).
10. Rédiger les clauses de renvoi (à valider juridiquement).
11. Vérifier la traçabilité de bout en bout.
12. Écrire la matrice RACI et le planning de livraison, puis chercher les exigences qu'aucun conteneur ne porte.
13. Décrire le repère commun et l'évaluation de sensibilité.

# Tableau récapitulatif

| Aspect | Cas A — bâtiment | Cas B — poste source |
| --- | --- | --- |
| Objets | Nombreux, multi-disciplines | Peu nombreux, forte valeur |
| Enjeu principal | Surfaces, sécurité incendie, maintenance | Équipements, essais, GMAO |
| Géométrie | Coordination dense | Coordination génie civil / équipements |
| Documentation | Notices, PV de classement | PV d'essais, certificats |
| Identifiants d'actifs | Selon besoin du patrimoine | Codification existante de l'exploitant |
| IDS du cours | ARC-001, STR-001, CVC-001, GEN-001 | ELE-001, STR-002 |
| Repère commun | Croisement d'axes du bâtiment | Axes des portiques reliés au relevé du terrain |
| Sécurité | Droits par lot, plans de sécurité à part | Accès restreint, hébergement validé par l'exploitant |

# Erreurs fréquentes

1. Copier le cas A pour un ouvrage d'infrastructure sans revoir les priorités.
2. Exiger pour le cas B une géométrie détaillée sans usage.
3. Inventer une codification d'actifs au lieu de reprendre celle de l'exploitant.
4. Oublier les PV d'essais, essentiels à la réception d'un poste.
5. Écrire une exigence sans IDS ni revue.
6. Laisser un objet générique (proxy) pour un équipement faute de classe connue.
7. Diffuser à tous un modèle fédéré qui contient les installations de sûreté.
8. Établir un planning de livraison sans vérifier que chaque exigence y est portée par un conteneur.

# Bonnes pratiques

1. Garder le fil des identifiants de la décision au rapport.
2. Adapter les priorités à la nature de l'ouvrage.
3. Reprendre les référentiels existants de l'exploitant.
4. Tester chaque IDS sur un fichier conforme et un fichier fautif.
5. Marquer toute valeur technique comme exemple tant qu'elle n'est pas validée.
6. Faire valider la liste des informations sensibles par l'exploitant avant le premier dépôt.

# Exercice d'application

**Cas A.** Écrivez les spécifications IDS des exigences EX-SSI-001 (sprinkleurs) et EX-PLB-001 (pompes), en vous appuyant sur les propriétés vérifiées données ci-dessus. Indiquez comment vous construiriez le fichier fautif pour les tester.

**Cas B.** Écrivez la spécification IDS de l'exigence EX-ELE-003 (disjoncteurs HT/MT).

**Variante IFC2x3.** Réécrivez EX-SSI-001 pour des livraisons IFC2x3.

**Planning de livraison du cas A.** Complétez l'extrait : ajoutez les conteneurs qui porteront EX-SSI-001, EX-SSI-002, EX-PLB-001, EX-ELE-002 et EX-GEN-001, avec producteur, jalon et décision servie.

# Corrigé détaillé

**EX-SSI-001 — Sprinkleurs.**

```
<ids:specification name="EX-SSI-001 Sprinkleurs" ifcVersion="IFC4X3_ADD2" identifier="IDS-SSI-001">
  <ids:applicability minOccurs="0" maxOccurs="unbounded">
    <ids:entity>
      <ids:name><ids:simpleValue>IFCFIRESUPPRESSIONTERMINAL</ids:simpleValue></ids:name>
      <ids:predefinedType><ids:simpleValue>SPRINKLER</ids:simpleValue></ids:predefinedType>
    </ids:entity>
  </ids:applicability>
  <ids:requirements>
    <ids:property dataType="IFCTHERMODYNAMICTEMPERATUREMEASURE" cardinality="required">
      <ids:propertySet><ids:simpleValue>Pset_FireSuppressionTerminalTypeSprinkler</ids:simpleValue></ids:propertySet>
      <ids:baseName><ids:simpleValue>ActivationTemperature</ids:simpleValue></ids:baseName>
    </ids:property>
  </ids:requirements>
</ids:specification>
```

Remarques : minOccurs="0" car un niveau peut ne pas comporter de sprinkleurs ; la température est comparée en unités SI (kelvins) si une valeur ou une plage est fixée.

**EX-PLB-001 — Pompes.** Applicabilité IFCPUMP ; exigences Pset_ManufacturerTypeInformation.Manufacturer (IFCLABEL) et Pset_ManufacturerOccurrence.SerialNumber (IFCIDENTIFIER), même structure que IDS-CVC-001.

**EX-ELE-003 — Disjoncteurs.** Applicabilité IFCPROTECTIVEDEVICE avec predefinedType CIRCUITBREAKER ; exigences Manufacturer, SerialNumber et Pset_ConstructionOccurence.AssetIdentifier avec un motif fixé par l'exploitant.

**EX-SSI-001 en IFC2x3.** IfcFireSuppressionTerminal n'existe pas : on sélectionne les IfcFlowTerminal dont le type est un IfcFireSuppressionTerminalType SPRINKLER. Pset_FireSuppressionTerminalTypeSprinkler.ActivationTemperature existe en IFC2x3 (porté par le type).

```
<ids:specification name="EX-SSI-001 Sprinkleurs" ifcVersion="IFC2X3" identifier="IDS-SSI-001">
  <ids:applicability minOccurs="0" maxOccurs="unbounded">
    <ids:entity>
      <ids:name><ids:simpleValue>IFCFLOWTERMINAL</ids:simpleValue></ids:name>
      <ids:predefinedType><ids:simpleValue>SPRINKLER</ids:simpleValue></ids:predefinedType>
    </ids:entity>
  </ids:applicability>
  <ids:requirements>
    <ids:property dataType="IFCTHERMODYNAMICTEMPERATUREMEASURE" cardinality="required">
      <ids:propertySet><ids:simpleValue>Pset_FireSuppressionTerminalTypeSprinkler</ids:simpleValue></ids:propertySet>
      <ids:baseName><ids:simpleValue>ActivationTemperature</ids:simpleValue></ids:baseName>
    </ids:property>
  </ids:requirements>
</ids:specification>
```

**Fichier fautif.** Pour chaque règle : un objet conforme, un objet sans la propriété, un objet avec une valeur hors règle. La règle est validée si elle signale exactement les deux objets fautifs.

> [Pratique] Les deux spécifications EX-SSI-001 ci-dessus (IFC 4.3 et IFC2X3) ont été validées contre le schéma XSD IDS 1.0, mais **n'ont pas été testées sur un IFC**. Les deux autres sont décrites, pas écrites. Aucune n'a été ajoutée au dossier 04_IDS : avant tout usage, l'apprenant doit les valider et les tester, comme l'exige le module 10.

**Planning de livraison du cas A — Réponse possible.**

| Conteneur | Exigences portées | Producteur | Jalon | Décision servie |
| --- | --- | --- | --- | --- |
| Maquette sécurité incendie (IFC) | EX-SSI-001, EX-SSI-002 | Lot sécurité incendie | DOE | D-02, D-03 |
| Maquette plomberie (IFC) | EX-PLB-001 | Lot plomberie | DOE | D-03 |
| Maquette électricité (IFC) | EX-ELE-002 | Lot électricité | DOE | D-03 |
| Maquette architecture (IFC), version de consultation | EX-GEN-001 | Maîtrise d'œuvre | DCE | D-05 |

EX-GEN-001 est attendue au DCE : elle revient à la maîtrise d'œuvre, pas à l'entreprise, qui n'est pas encore choisie. Confondre les deux est l'erreur la plus fréquente de cet exercice.

Barème des spécifications IDS sur 20 : structure (4), classes et types prédéfinis (4), propriétés et dataTypes exacts (6), cardinalités justifiées (3), plan de test (3).

# Questions d'auto-évaluation

1. Quelle est la différence de priorité entre le cas A et le cas B ?
2. D'où vient la codification des actifs dans le cas B ?
3. Quelle classe IFC et quel type pour un disjoncteur ?
4. Les fichiers IFC de test contiennent-ils de la géométrie ?
5. Quelles erreurs le contrôle révèle-t-il sur TR2 ?
6. Pourquoi le modèle fédéré du cas B ne contient-il pas la vidéosurveillance ?
7. Pourquoi EX-GEN-001 ne peut-elle pas être confiée à l'entreprise générale ?

**Réponses.** 1 cas A : surfaces, sécurité, maintenance ; cas B : équipements, essais, GMAO ; 2 de l'exploitant ; 3 IfcProtectiveDevice, CIRCUITBREAKER ; 4 non ; 5 couplage hors liste et identifiant hors format ; 6 il est diffusé à tous les intervenants, alors que cette information est réservée ; 7 elle est attendue au DCE, avant le choix de l'entreprise.

# Résumé du module

- Les deux cas appliquent **la même méthode** à des ouvrages de nature différente.
- Le **fil des identifiants** relie chaque anomalie à une décision du maître d'ouvrage.
- Le cas B montre le passage **de l'équipement posé à l'actif en GMAO**, contrôlé par IDS.
- Un **planning de livraison** se relit contre la matrice des exigences pour trouver ce que personne ne livre.
- Le **repère commun** et la **sensibilité** des informations se décident avant le premier dépôt, surtout pour le cas B.
- Toute valeur technique reste un **exemple pédagogique** ; tout nouvel IDS doit être validé et testé.
- La **variante IFC2x3** des deux cas montre ce qui change : objets typés au lieu de classes dédiées, et propriétés propres au maître d'ouvrage là où IFC2x3 n'a pas d'équivalent.

**Pièce à produire :** le dossier complet d'un des deux cas, adapté par l'apprenant.

#! Références citées dans ce module

| Référence | Usage | Statut au 13/12/2026 |
| --- | --- | --- |
| ISO 16739-1:2024 (IFC 4.3) | Classes, types et propriétés | Vérifiés via IfcOpenShell 0.9.0 |
| IDS 1.0 | Fichiers des cas, IFC 4.3 et IFC2X3 | Validés XSD et testés |
| IFC2x3 | Variante des cas | Schéma IFC2X3 d'IfcOpenShell 0.9.0 |
| Uniclass 2015 | Codes cités | Vérifiés le 13/12/2026 |
| Décret n° 2-22-431 | Cadre des marchés | Voir module 13 |
| ISO 19650-5:2020, loi n° 05-20 | Sécurité du cas B | Voir modules 2 et 13 |
