---
titre: "IDS : rendre l'EIR vérifiable"
sous_titre: Traduire une exigence d'information en spécification IDS 1.0 valide et testée
version: "1.0 — production d'ensemble des modules 2 à 15"
fichier: Module_10_IDS.docx
---

#! Fiche du module

| Rubrique | Contenu |
| --- | --- |
| Bloc | E. Contrôler |
| Durée | 6 heures |
| Niveau | Avancé |
| Pièce du dossier de l'apprenant | Fichiers IDS du projet, validés et testés |
| Fichiers associés | 04_IDS/IDS_Exemples (6 IDS IFC 4.3), 04_IDS/IDS_Exemples_IFC2X3 (6 IDS IFC2X3) et 04_IDS/Fichiers_IFC_Test (8 IFC) |

# Objectifs pédagogiques

1. Expliquer ce qu'est l'IDS (Information Delivery Specification) et ce qu'il ne fait pas.
2. Lire et écrire la structure d'un fichier IDS 1.0 : info, specification, applicability, requirements.
3. Utiliser les six facettes (entity, attribute, property, classification, material, partOf) et les restrictions de valeurs.
4. Maîtriser les cardinalités : required, optional, prohibited, et minOccurs/maxOccurs sur l'applicabilité.
5. Valider un IDS contre le schéma XSD officiel puis le tester sur un IFC conforme et un IFC fautif.

# Prérequis

Modules 4, 7 et 8 : exigences, classification, dictionnaire des propriétés. Notions de XML (balises, attributs).

# Explication théorique approfondie

## Ce qu'est l'IDS

L'IDS est un standard de buildingSMART, publié en version finale **1.0** en juin 2024. C'est un fichier XML qui décrit, de façon lisible par une machine, **quelles informations des objets IFC doivent porter**. Un logiciel de contrôle lit l'IDS et l'IFC, et dit pour chaque objet s'il est conforme.

> [Norme] IDS 1.0 (buildingSMART, juin 2024). Le schéma XSD officiel est publié dans le dépôt GitHub buildingSMART/IDS. Les fichiers de ce cours ont été validés contre ce schéma (version="1.0.0").

## Ce que l'IDS ne fait pas

- Il ne contrôle **pas la géométrie** : collisions, dimensions réelles, cohérence d'un plan.
- Il ne contrôle **pas les documents** liés (PV, notices) au-delà de leur référencement éventuel.
- Il ne remplace **pas l'EIR** : il en traduit la partie alphanumérique.
- Il ne corrige rien : il signale.

Une exigence non traduisible en IDS se contrôle par revue (module 11).

## Structure d'un fichier

Un fichier IDS contient :

- un en-tête **info** : titre (obligatoire), copyright, version, description, auteur, date, objet (purpose), jalon (milestone) ;
- une liste de **specifications** ; chacune porte un nom, une version IFC (IFC2X3, IFC4 ou IFC4X3_ADD2), et peut porter un identifiant et des instructions ;
- dans chaque specification, une **applicability** (à quels objets s'applique la règle) et des **requirements** (ce que ces objets doivent porter).

```
<ids:ids>
  <ids:info> titre, version, date, jalon... </ids:info>
  <ids:specifications>
    <ids:specification name="..." ifcVersion="IFC4X3_ADD2" identifier="...">
      <ids:applicability minOccurs="1" maxOccurs="unbounded"> facettes </ids:applicability>
      <ids:requirements> facettes avec cardinalité </ids:requirements>
    </ids:specification>
  </ids:specifications>
</ids:ids>
```

## Les six facettes

| Facette | Ce qu'elle teste | Exemple |
| --- | --- | --- |
| entity | La classe IFC et, optionnellement, le type prédéfini | IFCTRANSFORMER, VOLTAGE |
| attribute | Un attribut IFC (Name, Description, Tag...) | Name non vide |
| property | Une propriété dans un jeu, avec type de données | Pset_DoorCommon.FireRating, IFCLABEL |
| classification | Une référence de classification (système, code) | système CLASSIF_MOA_EXEMPLE, motif ARC-MUR-NN |
| material | Le matériau associé | motif « Acier.* » |
| partOf | L'appartenance à un autre objet (agrégation, groupe, contenance spatiale, imbrication...) | contenu dans un IfcBuildingStorey |

Dans l'applicabilité, la facette entity est obligatoire ; les autres facettes affinent la sélection. Dans les exigences, toutes les facettes sont possibles.

## Les cardinalités

Sur les **exigences** :

- **required** (valeur par défaut) : l'information doit être présente et conforme ;
- **optional** : si l'information est présente, elle doit être conforme ; son absence est admise ;
- **prohibited** : l'information ne doit pas être présente (ou ne doit pas avoir la valeur indiquée).

La facette partOf n'accepte que required et prohibited ; la facette entity n'a pas de cardinalité.

Sur l'**applicabilité**, minOccurs et maxOccurs disent combien d'objets applicables on attend dans le fichier :

- minOccurs="1" maxOccurs="unbounded" : au moins un objet attendu (la spécification échoue si aucun objet n'existe) ;
- minOccurs="0" maxOccurs="unbounded" : facultatif ;
- minOccurs="0" maxOccurs="0" : **interdit** — aucun objet de ce type ne doit exister.

> [Exemple pédagogique] La spécification EX-GEN-002 du fichier IDS-GEN-001 utilise minOccurs="0" maxOccurs="0" sur IFCBUILDINGELEMENTPROXY : elle échoue dès qu'un objet générique est présent.

## Valeurs simples et restrictions

Une valeur peut être **simple** (simpleValue : une seule valeur exacte) ou une **restriction** XML Schema :

- **enumeration** : liste fermée (SANS, EI 30, EI 60, EI 120) ;
- **pattern** : expression régulière (C[0-9]{2,3}/[0-9]{2,3} pour une classe de béton) ;
- **bornes** : minInclusive, maxInclusive, minExclusive, maxExclusive (puissance strictement positive) ;
- **longueur** : length, minLength, maxLength.

## Le type de données

La facette property porte un attribut **dataType** (IFCLABEL, IFCBOOLEAN, IFCELECTRICVOLTAGEMEASURE...). Un IFC qui porte la bonne valeur sous un mauvais type est non conforme. C'est pourquoi le dictionnaire du module 8 fixe le type de chaque propriété.

> [Pratique] Pour les grandeurs physiques, la valeur testée par IDS 1.0 est exprimée dans les unités SI de base. Une tension de 60 kV se teste donc comme 60000 (volts), quelles que soient les unités d'affichage du projet. Vérifier ce point avec l'outil de contrôle utilisé.

## Les six fichiers du cours

Les six fichiers du dossier 04_IDS/IDS_Exemples traduisent des exigences des modules 4 à 8. Tous ont été validés contre le schéma XSD officiel IDS 1.0, puis testés avec IfcTester 0.9.0 sur un IFC conforme et un IFC volontairement fautif.

| Fichier | Exigences | Facettes utilisées | IFC de test |
| --- | --- | --- | --- |
| IDS-ARC-001_Portes_coupe_feu | EX-ARC-001 | entity + predefinedType ; property avec enumeration | Cas A |
| IDS-STR-001_Elements_beton | EX-STR-001a et b | entity ; property booléenne ; property avec pattern | Cas A |
| IDS-CVC-001_Equipements_maintenables | EX-CVC-001 | entity + predefinedType ; attribute ; property (IFCIDENTIFIER, IFCDATE) | Cas A |
| IDS-GEN-001_Classification_et_objets_generiques | EX-GEN-001 et 002 | classification avec pattern ; applicabilité interdite (0..0) | Cas A |
| IDS-ELE-001_Transformateurs_HT_MT | EX-ELE-001 | property avec mesures électriques, bornes, enumeration, pattern | Cas B |
| IDS-STR-002_Fondations_et_charpente | EX-STR-010 et 011 | entity en exigence (predefinedType) ; material avec pattern ; property | Cas B |

## Variante IFC2x3

La référence du cours reste **IFC 4.3** (ISO 16739-1:2024). Beaucoup de logiciels et de projets échangent pourtant encore en **IFC2x3**. Un fichier IDS déclare sa version IFC dans chaque spécification (attribut ifcVersion) : un même IDS ne sert pas pour les deux versions. Le cours fournit donc une variante de ses six fichiers, dans le dossier 04_IDS/IDS_Exemples_IFC2X3.

> [Pratique] Constat fait avec IfcTester 0.9.0 : un IDS déclaré en IFC4X3_ADD2, appliqué à un fichier IFC2x3, est signalé non conforme pour version IFC incompatible. L'EIR doit fixer la version IFC des livraisons, et les IDS doivent être écrits pour cette version.

**Tableau des différences utiles au contrôle.** Classes, types prédéfinis et propriétés vérifiés dans les schémas IFC2X3 et IFC4X3_ADD2 et dans les gabarits de propriétés fournis avec IfcOpenShell 0.9.0 (13/12/2026).

| Sujet | IFC 4.3 (référence) | IFC2x3 (variante) | Traduction dans l'IDS IFC2X3 |
| --- | --- | --- | --- |
| Transformateur | IfcTransformer, type prédéfini VOLTAGE | Pas d'IfcTransformer : IfcEnergyConversionDevice typé par un IfcTransformerType VOLTAGE | entity IFCENERGYCONVERSIONDEVICE + predefinedType VOLTAGE (lu sur le type) |
| Centrale de traitement d'air | IfcUnitaryEquipment, AIRHANDLER | IfcEnergyConversionDevice typé par un IfcUnitaryEquipmentType AIRHANDLER | entity IFCENERGYCONVERSIONDEVICE + predefinedType AIRHANDLER |
| Disjoncteur | IfcProtectiveDevice, CIRCUITBREAKER | IfcFlowController typé par un IfcProtectiveDeviceType CIRCUITBREAKER | même principe, à partir de IFCFLOWCONTROLLER |
| Pompe | IfcPump | IfcFlowMovingDevice typé par un IfcPumpType | même principe |
| Sprinkleur | IfcFireSuppressionTerminal, SPRINKLER | IfcFlowTerminal typé par un IfcFireSuppressionTerminalType SPRINKLER | même principe |
| Tableau électrique | IfcElectricDistributionBoard | Pas de classe équivalente directe ; IfcElectricDistributionPoint | à définir avec les exportateurs utilisés |
| Portes, murs, poutres, poteaux, éléments de charpente | Type prédéfini sur l'occurrence (DOOR, STANDARD, BEAM, COLUMN, MEMBER) | Pas de type prédéfini sur l'occurrence | applicabilité sans predefinedType |
| Murs | IfcWall | IfcWall ou IfcWallStandardCase, très fréquent dans les exports | liste IFCWALL et IFCWALLSTANDARDCASE : la facette entity ne prend pas les sous-classes |
| Semelles | IfcFooting, PAD_FOOTING ; Pset_FootingCommon.LoadBearing | IfcFooting, PAD_FOOTING existe ; Pset_FootingCommon absent | contrôle du type seulement |
| Classe de résistance du béton | Pset_ConcreteElementGeneral.StrengthClass | Pset_ConcreteElementGeneral existe mais sans StrengthClass | jeu propre au MOA (MOA_Beton.ClasseResistance) |
| Date de mise en service | Pset_ConstructionOccurence.InstallationDate (IfcDate) | Ni ce jeu, ni le type IfcDate | jeu propre au MOA (MOA_Exploitation.DateMiseEnService), texte AAAA-MM-JJ |
| Identifiant d'actif | Pset_ConstructionOccurence.AssetIdentifier | Absent | jeu propre au MOA (MOA_Exploitation.IdentifiantActif) |
| Caractéristiques du transformateur | Pset_TransformerTypeCommon sur le type ou l'occurrence | Pset_TransformerTypeCommon sur le type seulement | propriétés portées par le type, héritées par l'occurrence lors du contrôle |
| Couplage du transformateur | Pset_TransformerTypeCommon.TransformerVectorGroup, liste fermée | Absent | non contrôlé dans la variante, ou jeu propre au MOA |
| Fabricant, référence, n° de série | Pset_ManufacturerTypeInformation, Pset_ManufacturerOccurrence | Mêmes jeux et mêmes noms | identique |
| Degré coupe-feu des portes | Pset_DoorCommon.FireRating | Identique | identique |

> [Norme] Les jeux MOA_Beton et MOA_Exploitation sont inventés pour les exemples du cours. Dans un projet réel, ils sont définis dans le dictionnaire du maître d'ouvrage (module 8), jamais avec le préfixe Pset_.

**Les six fichiers de la variante.** Mêmes identifiants et mêmes exigences que les fichiers IFC 4.3 ; chaque fichier explique en commentaire ce qui change. Tous ont été validés contre le schéma XSD IDS 1.0 et testés avec IfcTester 0.9.0 sur un IFC2x3 conforme et un IFC2x3 fautif.

| Fichier IFC2X3 | Changement principal par rapport à IFC 4.3 |
| --- | --- |
| IDS-ARC-001_IFC2X3_Portes_coupe_feu | Applicabilité sans type prédéfini |
| IDS-STR-001_IFC2X3_Elements_beton | Classe de résistance dans MOA_Beton |
| IDS-CVC-001_IFC2X3_Equipements_maintenables | IfcEnergyConversionDevice typé AIRHANDLER ; date dans MOA_Exploitation |
| IDS-GEN-001_IFC2X3_Classification_et_objets_generiques | Murs IFCWALL et IFCWALLSTANDARDCASE |
| IDS-ELE-001_IFC2X3_Transformateurs_HT_MT | IfcEnergyConversionDevice typé VOLTAGE ; identifiant d'actif dans MOA_Exploitation ; couplage non contrôlé |
| IDS-STR-002_IFC2X3_Fondations_et_charpente | Semelles : type seulement |

# Schémas explicatifs

![Structure d'un fichier IDS 1.0](schema:m10_structure_ids)

# Exemple simple

> [Exemple pédagogique] Extrait du fichier IDS-ARC-001 (exigence EX-ARC-001).

```
<ids:specification name="EX-ARC-001 Degré coupe-feu des portes"
                   ifcVersion="IFC4X3_ADD2" identifier="IDS-ARC-001">
  <ids:applicability minOccurs="1" maxOccurs="unbounded">
    <ids:entity>
      <ids:name><ids:simpleValue>IFCDOOR</ids:simpleValue></ids:name>
      <ids:predefinedType><ids:simpleValue>DOOR</ids:simpleValue></ids:predefinedType>
    </ids:entity>
  </ids:applicability>
  <ids:requirements>
    <ids:property dataType="IFCLABEL" cardinality="required">
      <ids:propertySet><ids:simpleValue>Pset_DoorCommon</ids:simpleValue></ids:propertySet>
      <ids:baseName><ids:simpleValue>FireRating</ids:simpleValue></ids:baseName>
      <ids:value>
        <xs:restriction base="xs:string">
          <xs:enumeration value="SANS"/>
          <xs:enumeration value="EI 30"/>
          <xs:enumeration value="EI 60"/>
          <xs:enumeration value="EI 120"/>
        </xs:restriction>
      </ids:value>
    </ids:property>
  </ids:requirements>
</ids:specification>
```

Lecture : « Toutes les portes de type DOOR (au moins une attendue) doivent porter Pset_DoorCommon.FireRating, de type IfcLabel, avec une valeur de la liste. » Résultat sur le fichier fautif : la porte qui porte « 60 minutes » est signalée non conforme.

# Exemple professionnel

> [Exemple pédagogique] Extrait du fichier IDS-ELE-001 (cas B, exigence EX-ELE-001). Les propriétés sont standard IFC 4.3 ; le motif d'identifiant est inventé pour l'exercice.

```
<ids:applicability minOccurs="1" maxOccurs="unbounded">
  <ids:entity>
    <ids:name><ids:simpleValue>IFCTRANSFORMER</ids:simpleValue></ids:name>
    <ids:predefinedType><ids:simpleValue>VOLTAGE</ids:simpleValue></ids:predefinedType>
  </ids:entity>
</ids:applicability>
<ids:requirements>
  <ids:property dataType="IFCELECTRICVOLTAGEMEASURE" cardinality="required">
    <ids:propertySet><ids:simpleValue>Pset_TransformerTypeCommon</ids:simpleValue></ids:propertySet>
    <ids:baseName><ids:simpleValue>PrimaryVoltage</ids:simpleValue></ids:baseName>
  </ids:property>
  <ids:property dataType="IFCPOWERMEASURE" cardinality="required">
    <ids:propertySet><ids:simpleValue>Pset_TransformerTypeCommon</ids:simpleValue></ids:propertySet>
    <ids:baseName><ids:simpleValue>MaximumApparentPower</ids:simpleValue></ids:baseName>
    <ids:value><xs:restriction base="xs:double"><xs:minExclusive value="0"/></xs:restriction></ids:value>
  </ids:property>
  <ids:property dataType="IFCLABEL" cardinality="required">
    <ids:propertySet><ids:simpleValue>Pset_ConstructionOccurence</ids:simpleValue></ids:propertySet>
    <ids:baseName><ids:simpleValue>AssetIdentifier</ids:simpleValue></ids:baseName>
    <ids:value><xs:restriction base="xs:string"><xs:pattern value="PS-[A-Z]{3}-TR-[0-9]{3}"/></xs:restriction></ids:value>
  </ids:property>
  <!-- + SecondaryVoltage, TransformerVectorGroup (liste IFC 4.3), Manufacturer, SerialNumber -->
</ids:requirements>
```

Résultats du contrôle (fichier 04_IDS/Rapports_Controle/Synthese_controles.md) :

| IFC | Transformateurs contrôlés | Conformes | Non conformes | Cause |
| --- | --- | --- | --- | --- |
| Cas_B_Poste_Source_conforme.ifc | 2 | 2 | 0 | — |
| Cas_B_Poste_Source_fautif.ifc | 2 | 1 | 1 | TR2 : identifiant « TR2 » hors motif ; couplage « YNd11 » hors liste IFC 4.3 |

**Même exigence, variante IFC2X3** (extrait de IDS-ELE-001_IFC2X3) : seule l'applicabilité et l'identifiant d'actif changent.

```
<ids:specification name="EX-ELE-001 Données des transformateurs" ifcVersion="IFC2X3" identifier="IDS-ELE-001">
  <ids:applicability minOccurs="1" maxOccurs="unbounded">
    <ids:entity>
      <ids:name><ids:simpleValue>IFCENERGYCONVERSIONDEVICE</ids:simpleValue></ids:name>
      <ids:predefinedType><ids:simpleValue>VOLTAGE</ids:simpleValue></ids:predefinedType>
    </ids:entity>
  </ids:applicability>
  <ids:requirements>
    <!-- PrimaryVoltage, SecondaryVoltage, MaximumApparentPower : portés par l'IfcTransformerType -->
    <ids:property dataType="IFCLABEL" cardinality="required">
      <ids:propertySet><ids:simpleValue>MOA_Exploitation</ids:simpleValue></ids:propertySet>
      <ids:baseName><ids:simpleValue>IdentifiantActif</ids:simpleValue></ids:baseName>
      <ids:value><xs:restriction base="xs:string"><xs:pattern value="PS-[A-Z]{3}-TR-[0-9]{3}"/></xs:restriction></ids:value>
    </ids:property>
  </ids:requirements>
</ids:specification>
```

Résultat sur Cas_B_Poste_Source_IFC2X3_fautif.ifc : TR2 non conforme (identifiant « TR2 » hors format). Le couplage n'étant pas contrôlé dans la variante, l'erreur « YNd11 » de la version IFC 4.3 n'a pas d'équivalent.

> [Pratique] La sélection d'un IfcEnergyConversionDevice par le type prédéfini de son type (VOLTAGE) a été vérifiée avec IfcTester. Avant d'utiliser un autre outil sur des fichiers IFC2x3, vérifiez qu'il fait la même résolution, avec les fichiers de test de la variante.

# Application sur un projet marocain

> [Exemple pédagogique]

Pour un maître d'ouvrage marocain, l'IDS présente un intérêt particulier : il permet de **contrôler objectivement** les livraisons, ce qui facilite la réception et réduit les discussions sur ce qui était « attendu ». Trois recommandations :

1. Annexer les fichiers IDS à l'EIR (chapitre 18) et les citer par identifiant dans les exigences (chapitre 7).
2. Publier les IDS **dès la consultation**, pour que les soumissionnaires mesurent l'effort demandé.
3. Rédiger les champs description et instructions en français : ils apparaissent dans les rapports de contrôle lus par les entreprises.

Pour le cas B, l'IDS-ELE-001 vérifie le format des identifiants d'actifs avant l'import en GMAO : une erreur détectée à la livraison coûte beaucoup moins cher qu'une erreur découverte à l'import.

# Procédure étape par étape

1. Choisir une exigence EX-xxx et ses propriétés PR-xxx dans le dictionnaire.
2. Écrire l'applicabilité : classe IFC, type prédéfini, et éventuellement classification ou appartenance.
3. Fixer minOccurs/maxOccurs : au moins un objet attendu, facultatif ou interdit.
4. Écrire une facette d'exigence par propriété : jeu, nom, dataType, cardinalité.
5. Ajouter les restrictions de valeurs (liste, motif, bornes).
6. Renseigner identifier et instructions avec l'identifiant de l'exigence.
7. **Valider le fichier contre le schéma XSD officiel IDS 1.0.**
8. **Tester sur un IFC conforme** : tout doit passer.
9. **Tester sur un IFC fautif** construit exprès : chaque défaut doit être détecté.
10. Versionner l'IDS et le citer dans l'EIR.

> [Pratique] Règle du cours : un fichier IDS qui n'a pas passé les étapes 7 à 9 n'est pas livré comme fichier fonctionnel.

# Tableau récapitulatif

| Élément | Rôle | Valeurs |
| --- | --- | --- |
| info | En-tête | title obligatoire ; version, date, milestone... |
| specification | Une règle | name, ifcVersion, identifier |
| applicability | Sélection des objets | facettes ; minOccurs/maxOccurs |
| requirements | Exigences | facettes avec cardinalité |
| cardinality | Présence | required, optional, prohibited |
| simpleValue | Valeur exacte | — |
| restriction | Valeurs admises | enumeration, pattern, bornes, longueur |

# Erreurs fréquentes

1. Écrire la classe IFC en casse mixte (IfcDoor) : IDS 1.0 attend des majuscules (IFCDOOR).
2. Oublier le dataType : la propriété est trouvée mais le type n'est pas vérifié.
3. Utiliser une version IFC différente de celle des livraisons.
4. Mettre minOccurs="1" sur une règle qui peut légitimement ne s'appliquer à aucun objet.
5. Livrer un IDS sans l'avoir validé contre le XSD.
6. Ne tester que sur un fichier conforme : on ne sait pas si la règle détecte les erreurs.
7. Tester une tension en kV alors que la valeur est comparée en unités SI.
8. Appliquer un IDS IFC 4.3 à une livraison IFC2x3, ou écrire IFCWALL seul pour des murs exportés en IfcWallStandardCase.

# Bonnes pratiques

1. Une spécification par exigence, identifiée comme elle.
2. Majuscules pour les classes IFC et les types de données.
3. Validation XSD, puis test conforme et test fautif.
4. Instructions en français, utiles à l'entreprise qui corrige.
5. Préférer les propriétés standard : elles sont connues des outils.
6. Versionner les IDS comme les autres annexes de l'EIR.
7. Si les livraisons sont en IFC2x3, fournir une variante IDS IFC2X3 testée, en gardant IFC 4.3 comme référence.

# Exercice d'application

Écrivez la spécification IDS de l'exigence suivante (cas B) : « Toutes les semelles isolées (IfcFooting, PAD_FOOTING) doivent porter Pset_FootingCommon.LoadBearing à VRAI. Au moins une semelle est attendue. » Puis décrivez le test fautif qui prouve que votre règle détecte une erreur.

# Corrigé détaillé

Deux écritures sont possibles. La première sélectionne toutes les semelles et exige le type : c'est celle du fichier IDS-STR-002, qui détecte aussi une semelle mal typée.

```
<ids:specification name="EX-STR-010 Semelles isolées" ifcVersion="IFC4X3_ADD2" identifier="IDS-STR-010">
  <ids:applicability minOccurs="1" maxOccurs="unbounded">
    <ids:entity><ids:name><ids:simpleValue>IFCFOOTING</ids:simpleValue></ids:name></ids:entity>
  </ids:applicability>
  <ids:requirements>
    <ids:entity>
      <ids:name><ids:simpleValue>IFCFOOTING</ids:simpleValue></ids:name>
      <ids:predefinedType><ids:simpleValue>PAD_FOOTING</ids:simpleValue></ids:predefinedType>
    </ids:entity>
    <ids:property dataType="IFCBOOLEAN" cardinality="required">
      <ids:propertySet><ids:simpleValue>Pset_FootingCommon</ids:simpleValue></ids:propertySet>
      <ids:baseName><ids:simpleValue>LoadBearing</ids:simpleValue></ids:baseName>
      <ids:value><ids:simpleValue>TRUE</ids:simpleValue></ids:value>
    </ids:property>
  </ids:requirements>
</ids:specification>
```

**Test fautif.** Le fichier Cas_B_Poste_Source_fautif.ifc contient une semelle de type STRIP_FOOTING : la règle la signale non conforme. Un second test consisterait à retirer LoadBearing d'une semelle PAD_FOOTING.

**Variante.** Mettre PAD_FOOTING dans l'applicabilité ne contrôle que les semelles déjà bien typées : une semelle mal typée échappe au contrôle. C'est une erreur de conception fréquente.

Barème sur 20 : structure (4), applicabilité et cardinalité (4), propriété et dataType (4), valeur booléenne (2), test fautif (4), analyse de la variante (2).

# Questions d'auto-évaluation

1. L'IDS contrôle-t-il les collisions géométriques ? a) Oui ; b) Non.
2. Citez les six facettes.
3. Que signifie minOccurs="0" maxOccurs="0" sur l'applicabilité ?
4. Quelle est la différence entre optional et required ?
5. Quelles sont les trois vérifications avant de livrer un IDS ?
6. En IFC2x3, quelle classe porte un transformateur ?

**Réponses.** 1 b ; 2 entity, attribute, property, classification, material, partOf ; 3 aucun objet de ce type ne doit exister ; 4 optional admet l'absence mais exige la conformité si présente ; 5 validation XSD, test conforme, test fautif ; 6 un IfcEnergyConversionDevice typé par un IfcTransformerType VOLTAGE.

# Résumé du module

- L'IDS 1.0 traduit la partie **alphanumérique** de l'EIR en règles lisibles par une machine.
- Une **spécification** = une applicabilité + des exigences, avec **six facettes** et des **cardinalités**.
- Les **restrictions** (liste, motif, bornes) rendent les valeurs contrôlables.
- Tout IDS est **validé contre le XSD** et **testé sur un IFC conforme et un IFC fautif** avant d'être livré.
- La **variante IFC2X3** traduit les mêmes exigences avec les classes et propriétés d'IFC2x3 ; certaines propriétés standard d'IFC 4.3 y deviennent des propriétés propres au maître d'ouvrage.

**Pièce à produire :** les fichiers IDS du projet de l'apprenant, avec leurs rapports de test.

#! Références citées dans ce module

| Référence | Usage | Statut au 13/12/2026 |
| --- | --- | --- |
| IDS 1.0 (buildingSMART) | Standard du module | Version finale, juin 2024 ; XSD version 1.0.0 |
| ISO 16739-1:2024 (IFC 4.3) | Classes, propriétés, types | En vigueur ; référence du cours |
| IFC2x3 (buildingSMART) | Variante des fichiers IDS | Version antérieure, encore très utilisée ; schéma IFC2X3 d'IfcOpenShell 0.9.0 |
| IfcTester 0.9.0 | Outil de test utilisé | Logiciel libre (IfcOpenShell) |
