---
titre: Contrôle automatique des maquettes IFC
sous_titre: Obtenir un IFC propre depuis Revit, puis monter la chaîne EIR, IDS, IFC, rapport, correction et validation
version: "1.2 — repère commun, suivi des anomalies, traçabilité des refus"
fichier: Module_11_Controle_IFC.docx
---

#! Fiche du module

| Rubrique | Contenu |
| --- | --- |
| Bloc | E. Contrôler |
| Durée | 10 heures (partie A : 4 h ; partie B : 6 h) |
| Niveau | Avancé |
| Pièce du dossier de l'apprenant | Configuration d'export et table de correspondance (partie A) ; protocole de contrôle et rapport de conformité (partie B) |
| Fichiers associés | _scripts/diagnostic_export_ifc.py ; _scripts/generer_psets_revit.py ; 03_EXEMPLES/Export_Revit (tables de correspondance, nœud Dynamo, fichiers de jeux utilisateur) ; _scripts/controler_ids.py ; 04_IDS/Rapports_Controle (HTML, JSON, BCF), y compris le sous-dossier IFC2X3 |

# Objectifs pédagogiques

1. Installer ou mettre à jour l'exportateur IFC de Revit, et contrôler un export dans une visionneuse gratuite.
2. Régler chaque onglet de la configuration d'export pour une livraison d'exploitation, et justifier chaque réglage.
3. Réduire les IfcBuildingElementProxy, à la main ou avec Dynamo à partir d'un tableau de correspondance.
4. Produire un arbre spatial complet, espaces et zones compris.
5. Exporter les jeux de propriétés standard et ceux de l'organisation, à partir d'une table de correspondance unique.
6. Décrire la chaîne complète de contrôle, de l'EIR à la validation d'une livraison.
7. Exécuter un contrôle IDS avec IfcTester (Python) et lire le rapport.
8. Connaître les outils du marché qui lisent l'IDS et la façon de vérifier ce qu'ils supportent.
9. Transmettre les anomalies au format BCF et suivre leur correction.
10. Rédiger un protocole de contrôle et un rapport de conformité opposables.

# Prérequis

Module 8 : dictionnaire des propriétés. Module 10 : fichiers IDS. Pratique courante de Revit pour la partie A (familles, paramètres partagés, nomenclatures) ; Dynamo apprécié. Notions de base de Python appréciées, non indispensables.

# Explication théorique approfondie

## Deux parties : produire un IFC propre, puis le contrôler

Ce module couvre toute la chaîne qui va du logiciel de production au rapport de conformité. La **partie A** (sections A1 à A9) montre comment le titulaire obtient depuis Revit un fichier IFC propre, destiné à l'exploitation : exportateur à jour, configuration d'export réglée onglet par onglet, classes IFC justes, arbre spatial complet, jeux de propriétés standard et de l'organisation. La **partie B** (sections suivantes) montre comment le maître d'ouvrage contrôle ce fichier.

Le maître d'ouvrage n'exporte pas lui-même, mais il doit connaître la partie A : c'est elle qui explique la plupart des non-conformités qu'il trouvera au contrôle, et c'est elle qu'il exige dans l'EIR et le BEP (version de l'exportateur, configuration d'export livrée avec la maquette).

> [Pratique] Les menus, onglets et options de Revit cités ici ont été relevés dans l'aide en ligne d'Autodesk (Revit 2025 à 2027) et dans la documentation de l'exportateur IFC open source, consultées le 14/12/2026. **Ils n'ont pas été rejoués dans Revit par le cours.** Les libellés sont donnés en anglais, langue de la documentation ; relevez le libellé français sur votre poste. L'interface de l'exportateur change souvent : la règle est de vérifier le résultat dans le fichier IFC, jamais de se fier au seul nom d'une option.

## A1. L'export IFC est un acte de production, pas un clic

Un IFC ne contient que ce que la maquette Revit contient, traduit par l'exportateur selon une configuration. Trois sources d'erreur se combinent :

- **la maquette** : catégories mal choisies, familles génériques, niveaux non déclarés comme étages, pièces non placées, paramètres vides ;
- **l'exportateur** : sa version (les corrections sont nombreuses d'une version à l'autre) ;
- **la configuration d'export** : schéma, contenu, jeux de propriétés, coordonnées.

Un « IFC propre » pour l'exploitation répond à cinq critères vérifiables :

1. le **schéma** demandé par l'EIR (IFC 4.3 en référence du cours ; IFC2x3 si l'EIR l'accepte) ;
2. un **arbre spatial complet** : projet, site, bâtiment, étages, espaces, et les zones demandées ;
3. des **classes IFC justes** : pas, ou très peu, d'IfcBuildingElementProxy ;
4. les **jeux de propriétés exigés**, standard (Pset_) et de l'organisation (MOA_), et rien d'inutile ;
5. des **identifiants stables** (GlobalId) d'une livraison à l'autre, et une **localisation** juste.

La configuration d'export est un livrable : elle est nommée, versionnée, enregistrée dans le CDE et déclarée dans le BEP. Deux exports d'une même maquette avec la même configuration et la même version d'exportateur doivent donner le même résultat.

> [Exemple pédagogique] **La même CTA, trois causes d'échec différentes (cas A).**

| Ce que montre l'IFC | Cause | Où corriger |
| --- | --- | --- |
| Le numéro de série est vide | Le paramètre n'a pas été rempli | La maquette |
| Le numéro de série n'existe pas dans l'IFC, alors qu'il est dans Revit | Le jeu de propriétés n'est pas dans la configuration | La configuration d'export |
| La CTA est un IfcBuildingElementProxy | La famille n'est associée à aucune classe IFC | La famille ou la table de correspondance |

Renvoyer seulement « CTA non conforme » fait perdre une journée à chercher. Dire laquelle des trois causes est probable fait gagner ce temps.

## A2. Installer ou mettre à jour l'exportateur IFC de Revit

L'export IFC de Revit est réalisé par une extension (« IFC for Revit ») développée par Autodesk en open source, sur le dépôt GitHub Autodesk/revit-ifc. Une version de Revit est livrée avec une version de l'exportateur ; des versions correctives sortent ensuite plusieurs fois par an. Le dépôt indique que l'année en cours et les deux précédentes reçoivent des corrections.

**Dernières versions publiées, relevées sur la page des versions du dépôt (copie consultée en septembre 2026 ; à revérifier le jour de la formation) :**

| Revit | Dernière version de l'exportateur relevée | Remarque |
| --- | --- | --- |
| 2027 | IFC_v27.3.0.12 (13 août 2026) | Corrections, dont l'export vers un dossier réseau |
| 2026 | IFC v26.4.1 | Ajoute les exigences d'échange IFC 4.3 Reference View |
| 2025 | IFC_v25.4.40 | Ajoute les exigences d'échange IFC 4.3 Reference View |

**Procédure de mise à jour.**

1. Noter la version installée : liste des applications installées de Windows (entrée de l'extension IFC pour votre année de Revit), ou en-tête d'un IFC déjà exporté (section A4).
2. Récupérer la version la plus récente pour **votre année de Revit** : soit par l'application de mise à jour d'Autodesk (le dépôt indique que les versions 2023 et suivantes y sont proposées selon les droits de l'utilisateur), soit sur la page « Releases » du dépôt GitHub Autodesk/revit-ifc (installateur du type « IFC.25.4.0.for.Revit.2025.exe », exemple relevé sur le forum Autodesk).
3. Fermer Revit, lancer l'installateur avec les droits administrateur, relancer Revit.
4. Vérifier : exporter un petit fichier test et lire la version dans son en-tête.
5. Noter la version dans le BEP et dans chaque bordereau de livraison.

> [Pratique] Toute l'équipe de production d'un même projet utilise la même version de l'exportateur. Changer de version en cours de projet est une décision tracée : on refait un export de test et on compare les GlobalId avec l'export précédent avant de livrer.

> [Attention] N'installez pas un exportateur prévu pour une autre année de Revit, et ne mélangez pas plusieurs installations. Sur un poste géré par un service informatique, la mise à jour passe par lui.

> [Exemple pédagogique] **Deux bureaux, deux versions (situation imaginée, cas A).** Le BET CVC met son exportateur à jour en cours de projet, l'architecte non. À la livraison suivante, une propriété apparaît dans un modèle et pas dans l'autre. On cherche deux jours dans les maquettes, alors que la réponse est dans l'en-tête des deux fichiers : les versions d'exportateur diffèrent. La ligne « exportateur et version » du bordereau de livraison aurait donné la réponse tout de suite.

## A3. Contrôler l'export dans une visionneuse gratuite

Avant de livrer, le producteur ouvre son IFC dans un logiciel **autre que Revit**. C'est le seul moyen de voir ce que verra le destinataire. Quatre visionneuses gratuites couvrent le besoin ; aucune n'a été testée par le cours, leurs capacités sont celles annoncées par l'éditeur :

| Visionneuse | Ce que l'éditeur annonce | Usage conseillé |
| --- | --- | --- |
| BIMcollab Zoom (mode gratuit) | Visualisation IFC4, propriétés, mesures, coupes, Smart Views locales (filtres et couleurs par propriété), création d'anomalies BCF. Le contrôle IDS et la détection de collisions demandent une licence | Visionneuse principale de revue |
| KITModelViewer (KIT, successeur de FZKViewer) | Version 7.5 du 19/12/2025 ; prise en charge d'IFC 4x3 depuis la version 7.1 | Vérifier un IFC 4.3 et son arbre spatial |
| BIMvision | Lecture des fichiers IFC 4.3 depuis la version 2.27.0 (2022) | Alternative légère sous Windows |
| Open IFC Viewer (Open Design Alliance) | Visionneuse IFC gratuite | Alternative |

Le contrôle de schéma se fait en complément avec le **service de validation de buildingSMART** (validate.buildingsmart.org), gratuit, qui vérifie la conformité du fichier au schéma et aux règles normatives d'IFC. Il ne vérifie pas les exigences du projet : c'est le rôle de l'IDS (partie B).

**Les dix points d'une revue en visionneuse.**

1. Le fichier s'ouvre sans erreur, dans un temps raisonnable.
2. L'arbre spatial : un site, un bâtiment, les étages attendus, dans l'ordre, avec leurs altitudes.
3. Les espaces sont présents, nommés et numérotés, rattachés au bon étage.
4. Les zones attendues existent (si l'EIR les demande).
5. Aucun objet n'est rangé dans une mauvaise classe : filtrer IfcBuildingElementProxy et regarder ce qu'il reste.
6. Sur un échantillon d'équipements (une CTA, un groupe électrogène, une porte coupe-feu), les jeux de propriétés exigés sont présents et remplis.
7. Aucun jeu de propriétés Revit inutile (les jeux nommés comme les groupes de paramètres Revit) si la configuration ne doit pas les produire.
8. La position : le modèle se superpose aux autres disciplines (coordonnées partagées).
9. Les unités et les surfaces sont plausibles (un local de 20 m² n'affiche pas 20 000 000).
10. La géométrie n'est ni trouée ni démesurément lourde (huisseries, éléments courbes).

> [Exemple pédagogique] **Une revue de dix minutes sur la maquette du CHU (résultats fictifs).** Point 2 : neuf niveaux attendus (deux sous-sols, rez-de-chaussée, six étages), dix trouvés ; un niveau « repère » a été exporté comme étage. Point 5 : douze objets génériques, tous des supports de tuyauterie. Point 6 : le groupe électrogène a un fabricant mais pas de numéro de série. Point 9 : un bloc opératoire affiche 42 000 000 ; la surface est en millimètres carrés. Quatre corrections, toutes trouvées avant la livraison, sans aucun IDS.

## A4. Lire l'en-tête du fichier IFC

Un fichier IFC (format STEP) commence par un en-tête lisible dans un éditeur de texte. Trois lignes suffisent à identifier une livraison :

```
FILE_DESCRIPTION(('ViewDefinition[...]'),'2;1');
FILE_NAME('nom.ifc','2026-12-14T10:00:00',('auteur'),('organisation'),'préprocesseur','système d''origine','autorisation');
FILE_SCHEMA(('IFC4X3_ADD2'));
```

- **FILE_SCHEMA** : la version du schéma (IFC4X3_ADD2, IFC4, IFC2X3). C'est le premier contrôle de la partie B.
- **FILE_DESCRIPTION** : la vue de modèle (Model View Definition) ou l'exigence d'échange déclarée.
- **FILE_NAME** : la date d'export et les champs « préprocesseur » et « système d'origine », où l'exportateur inscrit son nom et sa version.

Le script _scripts/diagnostic_export_ifc.py du cours lit ces champs automatiquement (section A9).

> [Exemple pédagogique] **Un refus en trente secondes.** L'EIR du cas B demande IFC 4.3. L'en-tête du fichier reçu indique FILE_SCHEMA(('IFC2X3')). Il est inutile de lancer les IDS : ils signaleraient une version incompatible, sans rien dire des données. On renvoie le fichier avec une seule phrase : « schéma livré IFC2X3, schéma demandé IFC4X3_ADD2, chapitre 11 de l'EIR ».

## A5. Régler chaque onglet de la configuration d'export pour une livraison d'exploitation

On part toujours d'une **configuration nommée** (par exemple « MOA_Exploitation_IFC4X3_v01 »), jamais de la configuration de session : l'aide Autodesk précise que les modifications de l'« In-Session Setup » ne sont pas enregistrées. La fenêtre s'ouvre par Fichier > Exporter > IFC > Modifier la configuration. Selon la version, les options se répartissent en onglets **General**, **Additional Content**, **Property Sets**, **Level of Detail**, **Advanced** et **Geographic Reference** (l'aide 2027 cite cinq onglets ; les jeux de propriétés y sont gérés par une fenêtre de correspondance dédiée, section A8). Le tableau donne le réglage recommandé **pour une livraison destinée à l'exploitation et à la GMAO**, et la raison. Les réglages sont des recommandations du cours, à adapter à l'EIR.

**Onglet General.**

| Option | Réglage exploitation | Raison |
| --- | --- | --- |
| IFC version | IFC 4.3 (IFC4X3) ; IFC2x3 Coordination View 2.0 si l'EIR l'accepte | Référence du cours. Vérifier que la GMAO du maître d'ouvrage lit le schéma choisi avant de l'exiger |
| Exchange requirement | L'exigence de la discipline (architecture, structure, équipements techniques) quand elle est proposée | Filtre les objets et propriétés attendus pour la discipline |
| File type | IFC (texte STEP) pour la livraison contractuelle ; IFCZIP seulement pour le transfert si l'EIR l'admet | Le fichier texte se lit et se contrôle directement |
| Phase to export | La phase finale (état livré) | Exclut les éléments démolis ou provisoires |
| Space boundaries | None, sauf usage énergétique demandé | Les limites d'espace alourdissent le fichier et ne servent pas à la GMAO |
| Facility type (IFC 4.3) | Bâtiment | Option propre à IFC 4.3 (infrastructures) |
| Split walls, columns, ducts by level | À décider une fois pour tout le projet ; activer si l'EIR exige que chaque objet appartienne à un étage | Un objet scindé devient plusieurs objets IFC : changer d'avis en cours de projet casse la continuité des GlobalId |
| File Header Information | Renseigner auteur, organisation, autorisation | Traçabilité de la livraison |
| Project Address | Renseigner, affecter au site et au bâtiment | Adresse de l'actif pour le patrimoine |

**Onglet Additional Content.**

| Option | Réglage exploitation | Raison |
| --- | --- | --- |
| Export 2D plan view elements | Non | Annotations sans usage en exploitation |
| Export linked files as separate IFCs | Oui | Un IFC par modèle (conteneur ISO 19650), jamais un IFC fusionné |
| Export only elements visible in view | Oui, depuis une vue 3D dédiée « IFC_EXPORT » | La vue et ses filtres décident du contenu : c'est le principal levier pour exclure le superflu |
| Export rooms, areas and spaces in 3D views | Oui | Indispensable dès que l'option précédente est cochée, sinon les espaces disparaissent |
| Include steel elements | Seulement pour la charpente métallique | Sinon inutile |
| Export ceiling grids | Non | Sans usage en exploitation |

**Onglet Property Sets.**

| Option | Réglage exploitation | Raison |
| --- | --- | --- |
| Export Revit property sets | Non | Option prévue pour les tests selon le manuel Autodesk ; elle exporte tous les paramètres Revit, alourdit le fichier et noie l'information |
| Export IFC common property sets | Oui | Produit les jeux standard Pset_...Common |
| Export base quantities | Oui si l'EIR demande des quantités (surfaces des espaces notamment) | Quantités de base Qto_ |
| Export schedules as property sets | Non, sauf méthode retenue par le projet | Méthode concurrente du fichier utilisateur : n'en garder qu'une |
| Export user defined property sets | Oui, avec le fichier de l'organisation (section A8) | Produit les jeux MOA_ |
| Export parameter mapping table | Oui si des propriétés standard sont portées par des paramètres Revit de nom différent | Voir la table de correspondance, section A8 |
| Classification settings | Nom, source, édition et paramètre Revit qui porte le code (par exemple Uniclass 2015) | Le code part dans IfcClassificationReference |

**Onglet Level of Detail.**

| Option | Réglage exploitation | Raison |
| --- | --- | --- |
| Level of detail (tessellation) | Low | Suffisant pour repérer un équipement ; « High » multiplie les facettes sans gain pour la GMAO |

**Onglet Advanced.**

| Option | Réglage exploitation | Raison |
| --- | --- | --- |
| Export parts as building elements | Non | Sauf si le projet modélise en pièces (parts) |
| Allow use of mixed "Solid Model" representation | Non par défaut | Allège le fichier mais peut sortir de la vue de modèle stricte : à tester avec le destinataire |
| Use active view when creating geometry | Non | Réservé à des cas particuliers |
| Use family and type name for reference | Oui | Le type exporté reste identifiable dans la GMAO |
| Use 2D room boundaries for room volume | Oui | Volumes des espaces plus simples et plus robustes |
| Include IFCSITE elevation in the site local placement origin | Oui | Altitudes justes en coordination |
| Store the IFC GUID in an element parameter after export | **Oui** | Indispensable pour l'exploitation : le GlobalId reste lié à l'élément Revit et stable d'une livraison à l'autre |
| Export bounding box | Non | Géométrie de substitution inutile |
| Keep Tessellated Geometry as Triangulation | Non, sauf objets courbes mal affichés | Alourdit fortement le fichier |
| Use Type name only for IFCType name | Oui si les noms de types suivent la convention du projet | Noms de types propres dans la GMAO |
| Use visible Revit name as the IFCEntity name | Non | Le nom d'occurrence doit rester celui fixé par la convention (repère) |
| Always export faceted floors and roofs as a single IFC entity | Oui | Un plancher = un objet |
| Set "Last Modified" user to the Author in Project Information | Oui | Traçabilité |

**Onglet Geographic Reference.**

| Option | Réglage exploitation | Raison |
| --- | --- | --- |
| Coordinate base | Shared coordinates (coordonnées partagées) | Toutes les disciplines se superposent ; même choix pour tous les modèles du projet |
| Projected coordinate system | Code du système de projection fixé par l'EIR | En IFC 4 et 4.3, l'exportateur écrit IfcMapConversion. IFC2x3 n'a pas d'entité de géoréférencement native |

> [Attention] Le système de coordonnées projeté (code EPSG) est donné par le géomètre ou par l'EIR. Ne le choisissez pas de mémoire : un mauvais code décale tout le modèle.

> [Pratique] Exportez la configuration réglée (bouton d'export de la fenêtre) et déposez le fichier dans le CDE à côté de la maquette. Le maître d'ouvrage peut ainsi rejouer l'export ou comparer deux configurations.

## A6. Réduire les IfcBuildingElementProxy

IfcBuildingElementProxy est la classe « par défaut » : un objet dont l'exportateur ne connaît pas la nature. Pour l'exploitation, un proxy est presque toujours une non-conformité : une GMAO ne crée pas d'actif à partir d'un objet sans classe, et les IDS, qui sélectionnent les objets par classe, ne le trouvent pas.

**D'où viennent les proxys.** Le plus souvent, d'éléments placés dans la catégorie « Modèles génériques », de familles d'éditeurs mal catégorisées, de familles in situ, ou de catégories dont la correspondance n'est pas définie.

**Ordre de décision de l'exportateur.** La classe IFC d'un élément est décidée, du plus prioritaire au moins prioritaire, par : le paramètre d'occurrence « Export to IFC As », puis le paramètre de type « Export Type to IFC As », puis la table de correspondance des catégories. (Ordre décrit par le wiki OSArch ; à vérifier sur un export test.) Depuis Revit 2023, ces paramètres sont **intégrés** à Revit ; les anciens paramètres partagés IfcExportAs et IfcExportType ne sont plus lus (signalé par des utilisateurs sur le forum Autodesk, Revit 2023.1).

**Méthode 1 : à la main.**

1. Corriger d'abord la **catégorie** de la famille quand elle est fausse : c'est la correction la plus durable.
2. Sinon, dans les propriétés du **type** : « Export Type to IFC As », bouton « ... », choisir la classe et le type prédéfini dans la fenêtre de sélection d'entité (on peut y choisir le schéma), puis régler « Export Type to IFC » sur Default ou Yes.
3. Pour une exception isolée seulement, les mêmes réglages sur l'**occurrence** (« Export to IFC As », « IFC Predefined Type »).
4. Pour une catégorie entière : la **table de correspondance des catégories** (fenêtre « Manage IFC Export Mapping Settings » depuis Revit 2025 : modèles de correspondance, case « Include » par catégorie, classe et type prédéfini par catégorie ; anciennement le fichier texte des options IFC).
5. Pour un objet qui ne doit pas sortir : « Export Type to IFC » = No.

**Méthode 2 : avec Dynamo, à partir d'un tableau.** Quand les familles sont nombreuses, on tient un tableau de correspondance (catégorie, famille, classe IFC 4.3 et IFC2x3, type prédéfini) et un script l'applique. Le cours fournit :

- 03_EXEMPLES/Export_Revit/Correspondance_Classes_IFC.csv : le tableau (exemples du cas CHU) ;
- 03_EXEMPLES/Export_Revit/Dynamo_Affecter_Classes_IFC.py : le code d'un nœud Python Dynamo qui lit le tableau et renseigne les paramètres de type.

Le nœud a trois entrées : le chemin du tableau, la variante (« IFC4X3 » ou « IFC2X3 ») et un booléen d'écriture. Avec False, il ne modifie rien et liste ce qu'il ferait : c'est le premier lancement obligatoire. Il signale « paramètre introuvable » si votre version de Revit nomme autrement les paramètres.

```
for type_revit in types_du_tableau:                  # cœur du nœud, simplifié
    p = trouver_parametre(type_revit, "classe")      # Export Type to IFC As
    p_type = trouver_parametre(type_revit, "type_predefini")
    if ecrire:
        p.Set("IfcUnitaryEquipment")                 # classe lue dans le tableau
        p_type.Set("AIRHANDLER")                     # type prédéfini lu dans le tableau
```

> [Attention] Le script n'a pas été exécuté dans Revit par le cours. Lancez-le en simulation, puis en écriture sur une copie du modèle, puis contrôlez l'export avec le diagnostic (section A9) avant de l'utiliser en production.

**Mesurer.** L'objectif se fixe dans l'EIR, par exemple « aucun IfcBuildingElementProxy » (règle EX-GEN-002 des IDS du cours) ou un seuil. Le diagnostic du cours compte les proxys et bloque au-delà de 5 % (seuil pédagogique).

## A7. Produire un arbre spatial complet, espaces et zones compris

L'arbre spatial est la colonne vertébrale de la GMAO : chaque équipement y est localisé par site, bâtiment, étage et local. En IFC : IfcProject > IfcSite > IfcBuilding > IfcBuildingStorey > IfcSpace, et des IfcZone qui regroupent des espaces.

| Niveau IFC | D'où il vient dans Revit | Point de vigilance |
| --- | --- | --- |
| IfcProject | Informations sur le projet | Nom du projet selon la convention |
| IfcSite | Informations sur le projet (paramètres SiteName, SiteLongName...) ou la topographie | Un seul site par fichier ; adresse affectée au site |
| IfcBuilding | Champ « nom du bâtiment » des informations sur le projet (et BuildingLongName...) | Un seul bâtiment par fichier Revit |
| IfcBuildingStorey | Niveaux dont la case « Building Story » est cochée dans les propriétés | Un niveau non coché n'est pas exporté : ses éléments partent sur l'étage inférieur (manuel Autodesk). Décocher les niveaux de référence (dessus de dalle, faux plafond) |
| IfcSpace | Pièces (rooms) en architecture, espaces (spaces) MEP | Nom IFC = numéro, LongName = nom (OSArch) ; une pièce non placée ou non fermée n'est pas exportée |
| IfcZone | Paramètres partagés sur les pièces : ZoneName, ZoneName 2, ZoneName 3 (trois regroupements indépendants), ZoneDescription, ZoneObjectType, ZoneClassificationCode ; ou zones CVC (HVAC zones) | Chaque valeur distincte de ZoneName crée une zone. Le GlobalId de ces zones n'est pas stable d'un export à l'autre (OSArch) |

**Procédure.**

1. Déclarer les étages : cocher « Building Story » sur les seuls niveaux d'étage, avec les noms de la convention (code niveau).
2. Placer et fermer toutes les pièces (ou espaces MEP) ; nomenclature des pièces « non placées » et « non fermées » vide.
3. Ajouter les paramètres partagés de zone aux pièces et les remplir depuis une nomenclature : par exemple ZoneName = unité fonctionnelle (« UF-1001 Réanimation »), ZoneName 2 = compartiment de sécurité incendie, ZoneName 3 = zone de traitement d'air.
4. Exporter avec « Export rooms, areas and spaces in 3D views » coché.
5. Vérifier l'arbre dans la visionneuse et avec le diagnostic : il affiche l'arbre, le nombre de zones et les espaces sans zone.

> [Exemple pédagogique] Au CHU fictif, la GMAO a besoin de trois regroupements : l'unité fonctionnelle (facturation interne et planning), la zone de traitement d'air (maintenance CVC des blocs) et le compartiment incendie (exercices et contrôles). Les trois sont exportés par ZoneName, ZoneName 2 et ZoneName 3 sur les mêmes pièces.

## A8. Exporter les jeux de propriétés standard et ceux de l'organisation

La règle du cours (module 8) est « le standard d'abord » : une information qui a une propriété IFC standard est livrée dans son jeu Pset_ ; seule l'information propre au maître d'ouvrage va dans un jeu préfixé MOA_. Le préfixe Pset_ est réservé à buildingSMART, et le manuel Autodesk demande de ne pas l'utiliser pour les jeux utilisateur.

**Trois mécanismes de l'exportateur, à combiner.**

1. **Jeux communs IFC** (option « Export IFC common property sets ») : une propriété standard est remplie automatiquement par un paramètre Revit qui porte **le même nom et le même type de donnée** que la propriété IFC (par exemple un paramètre partagé SerialNumber). Les paramètres de type portent le suffixe [Type], retiré à l'export. Les propriétés vides ne sont pas exportées. (Manuel openBIM Autodesk pour Revit, 2022.)
2. **Table de correspondance des paramètres** : quand le paramètre Revit a un autre nom (MOA_IdentifiantActif doit remplir Pset_ConstructionOccurence.AssetIdentifier), on le déclare dans la table. Depuis Revit 2026.3, la fenêtre « Manage Property Sets » permet de rechercher, modifier et ajouter des propriétés ; Revit 2027 ajoute une interface de correspondance des paramètres vers les jeux IFC, sans fichier texte.
3. **Fichier de jeux utilisateur** (option « Export user defined property sets ») : un fichier texte qui déclare les jeux MOA_.

**Format du fichier de jeux utilisateur** (texte UTF-8, champs séparés par des tabulations) :

```
PropertySet:	MOA_Exploitation	I	IfcEnergyConversionDevice,IfcTransportElement
	DateMiseEnService	Text	MOA_DateMiseEnService
	IdentifiantActif	Text	MOA_IdentifiantActif
```

La première ligne déclare le jeu (nom, I ou T, classes IFC concernées) ; chaque ligne suivante, commençant par une tabulation, donne le nom de la propriété IFC, son type de donnée (Text, Integer, Real, Length, Area, Volume, Boolean... la liste complète est dans le modèle livré avec l'exportateur) et le paramètre Revit qui la remplit s'il porte un autre nom.

**La table de correspondance** est la pièce maîtresse : un tableau unique, tenu par le BIM manager, qui relie chaque exigence à la propriété IFC (4.3 et 2x3), au paramètre Revit, au niveau (occurrence ou type) et au mécanisme d'export. Le cours en fournit un exemple pour le cas CHU :

- 03_EXEMPLES/Export_Revit/Correspondance_Psets_Revit_IFC.csv : la table ;
- _scripts/generer_psets_revit.py : génère depuis la table les fichiers de jeux utilisateur MOA_Psets_IFC4X3.txt et MOA_Psets_IFC2X3.txt ; il refuse tout jeu d'organisation qui ne commence pas par MOA_.

Ainsi, le fichier de l'exportateur n'est jamais modifié à la main : on modifie la table, on régénère, et la table sert aussi à écrire les IDS et le dictionnaire des propriétés.

> [Attention] Ne redéclarez pas un jeu standard (Pset_...) dans le fichier utilisateur alors que les jeux communs sont aussi exportés : le diagnostic signale les jeux exportés deux fois sur un même objet.

## A9. Diagnostiquer l'export avant de livrer

Le script _scripts/diagnostic_export_ifc.py (IfcOpenShell) donne en quelques secondes une fiche d'identité du fichier : schéma, vue, exportateur, nombre d'éléments par classe, arbre spatial, zones, jeux de propriétés standard et de l'organisation, géoréférencement, unités. Il sépare des **points bloquants** (GlobalId en double, plus de 5 % de proxys, éléments hors étage, jeu de propriétés exporté deux fois) et des **alertes** (pas d'espace, pas de zone, pas de jeu MOA_, pas de géoréférencement). Il renvoie le code 1 s'il trouve un point bloquant, ce qui permet de l'enchaîner avant le contrôle IDS.

```
python _scripts/diagnostic_export_ifc.py maquette.ifc --json diagnostic.json
```

Le diagnostic ne remplace ni la revue en visionneuse ni le contrôle IDS : il dit si le fichier vaut la peine d'être contrôlé.

> [Exemple pédagogique] **Lire la fiche et décider (cas A, résultats fictifs).** « 1 240 éléments, 96 proxys » : 7,7 %, au-dessus de la limite de 5 %, donc point bloquant. On ne livre pas, on cherche quelles familles sont concernées. « Aucune zone » : simple alerte. L'EIR du cas A ne demande pas de zones, on continue. La même alerte serait à corriger sur un projet où les zones sont exigées.

## B1. La chaîne de contrôle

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

> [Exemple pédagogique] **La chaîne suivie pour la porte P02 (cas A).** EIR : les portes portent leur degré coupe-feu. Matrice : EX-ARC-001. LOIN : LOIN-ARC-01, au DOE. IDS : IDS-ARC-001, liste fermée. IFC livré : P02 porte « 60 minutes ». Contrôle : refusée. Rapport : une porte, une propriété, une valeur. Correction : le lot menuiseries vérifie le procès-verbal, puis saisit « EI 60 ». Nouvelle livraison, nouvelle révision, tout le contrôle repasse. Validation : 100 %. La correction commence par le procès-verbal : remplacer le texte sans vérifier rendrait le fichier conforme et l'information peut-être fausse.

## B2. Contrôle automatique et revue

Tout ne se contrôle pas par IDS (module 10). Un protocole de contrôle combine :

- le **contrôle automatique IDS** : présence, type et valeur des informations alphanumériques ;
- le **contrôle géométrique** (collisions, tolérances) par les outils de coordination, si l'EIR l'exige ;
- la **revue** humaine : cohérence d'ensemble, documents liés, lisibilité.

> [Pratique] Le protocole dit, pour chaque exigence, laquelle de ces trois méthodes s'applique. Une exigence sans méthode n'est pas contrôlée.

**Avant tout le reste : les modèles se superposent-ils ?** Un contrôle IDS parfait ne dit rien de la position du bâtiment. Au premier échange, superposez les modèles dans une visionneuse et vérifiez deux points connus éloignés, comme le demande le chapitre 11 de l'EIR (module 9). Un écart constant montre une origine différente ; un écart qui grandit avec la distance montre une erreur d'angle ou d'unité. Ce contrôle prend quelques minutes et évite de détecter ensuite des centaines de faux conflits.

> [Exemple pédagogique] **Le protocole du cas B, en quatre lignes.**

| Exigence | Méthode | Ce que fait le contrôleur |
| --- | --- | --- |
| EX-ELE-001, données des transformateurs | IDS | Lance IDS-ELE-001 et lit le rapport |
| EX-STR-011, charpente des portiques | IDS | Contrôle la portée et le matériau |
| Position des massifs et des portiques | Géométrique | Superpose les modèles et vérifie deux points éloignés |
| EX-DOC-001, procès-verbaux d'essais | Revue | Ouvre chaque PDF et compare le numéro de série à celui de l'IFC |

La dernière ligne montre pourquoi la revue reste nécessaire : un lien vers un document peut exister et mener au procès-verbal d'un autre appareil.

## B3. IfcTester : l'outil de référence du cours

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

> [Exemple pédagogique] **Ce que rend le contrôle du cas B.** Sur le fichier fautif, le rapport compte 2 transformateurs, 7 propriétés exigées, donc 14 vérifications : 12 réussies, 2 refusées, toutes deux sur TR2. Retenez la différence : « 86 % des vérifications réussies » semble bon, mais un transformateur sur deux est refusé, et l'exigence demande 100 %.

## B4. Les autres outils

| Outil | Rôle vis-à-vis de l'IDS | Statut de la vérification |
| --- | --- | --- |
| IfcTester (IfcOpenShell) | Contrôle IDS en ligne de commande et en Python | Testé dans ce cours |
| Bonsai (extension libre de Blender, ex-BlenderBIM) | Interface graphique s'appuyant sur IfcOpenShell | Non testé ; capacités IDS à vérifier |
| Solibri | Règle de contrôle IDS | Documentation éditeur : IDS 0.9.6, 0.9.7 et 1.0 ; non testé |
| BIMcollab Nexus / Zoom | Création d'IDS (Nexus), contrôle (Zoom) | Documentation éditeur ; non testé |
| Plannerly | Import IDS et contrôle (Verify) | Documentation éditeur ; voir module 12, non testé |

> [Pratique] Avant d'imposer un outil ou d'accepter le rapport d'un outil tiers, faites passer au même outil l'IFC conforme et l'IFC fautif du cours : les résultats doivent être les mêmes que ceux d'IfcTester. Les implémentations de l'IDS ne sont pas toutes au même niveau.

> [Exemple pédagogique] **Éprouver l'outil d'un prestataire.** Un prestataire propose de contrôler les livraisons avec son logiciel. On lui remet les deux fichiers du cas B et IDS-ELE-001, sans donner la réponse. Résultat attendu : le fichier conforme passe ; le fichier fautif est refusé sur TR2, pour le couplage et pour l'identifiant. S'il annonce un seul écart ou aucun, son outil ne lit pas l'IDS comme prévu, et ses rapports ne peuvent pas servir à accepter une livraison.

## B5. Le BCF : transmettre les anomalies

Le BCF (BIM Collaboration Format, buildingSMART) transporte des anomalies rattachées à des objets IFC, avec un titre, une description et un point de vue. IfcTester crée un sujet BCF par exigence échouée et par objet. Le titulaire ouvre le fichier BCF dans son logiciel, retrouve l'objet, corrige, et répond dans le même sujet.

> [Exemple pédagogique] Le fichier 04_IDS/Rapports_Controle/IDS-ELE-001__Cas_B_Poste_Source_fautif.bcf contient deux sujets pour le transformateur TR2 : couplage « YNd11 » hors liste et identifiant « TR2 » hors format. IfcTester 0.9.0 produit du BCF version 2.1.

**De l'anomalie à la clôture.** Une anomalie est utile si quelqu'un la suit jusqu'au bout. Quatre règles à écrire dans le protocole :

1. **Trier avant de transmettre.** Cinquante conflits entre une même gaine et cinquante solives font une seule anomalie. Envoyer la liste brute noie l'équipe.
2. **Nommer un responsable et une date** pour chaque anomalie.
3. **Vérifier la correction sur la nouvelle livraison**, pas sur la réponse écrite.
4. **Faire clore par une autre personne** que celle qui a corrigé. Si la correction ne suffit pas, l'anomalie est rouverte avec le même numéro, pour garder son histoire.

## B6. Lire un rapport de conformité

Un rapport utile donne, pour chaque spécification :

- le nombre d'objets applicables, conformes et non conformes ;
- pour chaque objet non conforme, son identifiant (GlobalId), son nom et la raison précise ;
- le statut global : conforme ou non conforme.

Les rapports HTML et JSON du dossier Rapports_Controle sont des exemples réels de ce que produit IfcTester.

## B7. Le cas des règles « interdites »

Pour une spécification d'interdiction (minOccurs="0" maxOccurs="0", par exemple aucun objet générique), le rapport peut afficher un objet « applicable » qui « passe » les exigences, alors que la spécification est non conforme : c'est la **présence même** de l'objet qui fait échouer la règle. Il faut lire le statut de la spécification, pas seulement les compteurs d'objets.

## B8. Protocole et opposabilité

Pour qu'un rapport soit opposable, le protocole doit fixer : la version des IDS, l'outil et sa version, la version de l'IFC contrôlé (nom et date dans le CDE), la date du contrôle et la personne qui l'a lancé. Le rapport est archivé avec la livraison.

**Un refus est une décision, il laisse donc une trace.** La livraison refusée retourne à l'état « en cours » et revient sous une nouvelle révision ; on ne remplace jamais le fichier en gardant le même numéro. Le registre des livraisons note la révision examinée, la date, la décision, le motif et la personne qui a décidé. Ce registre répond à la question qui se pose toujours plus tard : sur quelle version avons-nous décidé ?

> [Exemple pédagogique] Registre fictif.

| Conteneur | Révision | Examen | Décision | Motif | Suite |
| --- | --- | --- | --- | --- | --- |
| Maquette CVC, bâtiment A | P03 | 14/06/2027 | Refusée | EX-CVC-001 : 4 CTA sur 12 sans numéro de série | Correction attendue en P04 |
| Maquette CVC, bâtiment A | P04 | 28/06/2027 | Acceptée | Seuils atteints, documents présents | Publication en C01 |

## B9. Contrôler une livraison IFC2x3

Si l'EIR accepte des livraisons en IFC2x3 (la référence du cours reste IFC 4.3), le protocole doit le prévoir :

- **un jeu d'IDS par version** : les fichiers IFC 4.3 ne s'appliquent pas à un IFC2x3. Avec IfcTester 0.9.0, un IDS IFC4X3_ADD2 appliqué à un fichier IFC2x3 est signalé non conforme pour version incompatible ; le rapport ne dit donc rien de la qualité des données ;
- **un contrôle préalable de la version** du fichier livré (en-tête du fichier IFC) ;
- **des propriétés propres au maître d'ouvrage** là où IFC2x3 n'a pas d'équivalent standard (identifiant d'actif, date de mise en service, classe de résistance du béton) : elles doivent figurer dans le dictionnaire et être connues des titulaires dès la consultation ;
- **une vérification de l'outil** : en IFC2x3, un transformateur ou une CTA est sélectionné par le type prédéfini de son objet type ; un outil qui ne lit pas le type ne les trouvera pas.

Le script _scripts/controler_ids.py contrôle les deux variantes : IFC 4.3 (rapports dans 04_IDS/Rapports_Controle) et IFC2X3 (rapports dans 04_IDS/Rapports_Controle/IFC2X3).

> [Exemple pédagogique] **Le même transformateur, deux questions différentes.** En IFC 4.3, l'IDS demande : « les IfcTransformer de type VOLTAGE portent-ils l'identifiant d'actif dans Pset_ConstructionOccurence ? ». En IFC2x3, il demande : « les IfcEnergyConversionDevice dont le type est un transformateur VOLTAGE portent-ils MOA_Exploitation.IdentifiantActif ? ». L'information est la même ; l'objet cherché et la propriété changent. D'où deux jeux d'IDS, et deux essais.

# Schémas explicatifs

![De la maquette Revit au fichier livré : la chaîne d'export](schema:m11_export_revit)

![L'arbre spatial attendu par la GMAO](schema:m11_arbre)

![La chaîne de contrôle des livraisons IFC](schema:m11_chaine)

# Exemple simple

> [Exemple pédagogique] Partie A : diagnostic réel du fichier Cas_CHU_IFC4X3_fautif.ifc par _scripts/diagnostic_export_ifc.py (14/12/2026). Le fichier a été produit par IfcOpenShell pour le cours, pas par Revit : il imite les défauts d'un export mal réglé.

```
Schéma       : IFC4X3_ADD2  |  vue : ViewDefinition[DesignTransferView]
Contenu      : 9 éléments, 1 étages, 3 espaces, 0 zones, 118 entités au total
Psets organisation : MOA_Hopital
Classes      : IfcDoor 2, IfcElectricGenerator 2, IfcUnitaryEquipment 2, IfcTransportElement 2, IfcBuildingElementProxy 1
Bloquants    : 1 IfcBuildingElementProxy sur 9 éléments (11%) : revoir le mappage des catégories
Alertes      : aucun IfcZone ; aucun IfcMapConversion : géoréférencement absent ; 1 éléments sans aucun jeu de propriétés
```

Lecture : l'objet « Equipement non classe » est un proxy sans propriété, typiquement une famille générique d'éditeur. Correction côté Revit : affecter la classe par « Export Type to IFC As » (section A6). Les zones et le géoréférencement manquent : si l'EIR les demande, ce sont des réserves à lever avant le contrôle IDS.

Partie B : contrôle de la livraison DOE du cas A avec IDS-ARC-001 (portes coupe-feu) :

| Fichier | Portes applicables | Conformes | Non conformes | Statut |
| --- | --- | --- | --- | --- |
| Cas_A_Batiment_conforme.ifc | 3 | 3 | 0 | Conforme |
| Cas_A_Batiment_fautif.ifc | 3 | 2 | 1 | Non conforme |

Raison donnée par IfcTester pour la porte P02 : « The property value "60 minutes" does not match the requirements » (la valeur ne fait pas partie de la liste). Action : anomalie BCF transmise à l'entreprise de menuiserie, qui corrige en « EI 60 ».

# Exemple professionnel

> [Exemple pédagogique] Partie A : extrait de la table de correspondance du cas CHU (03_EXEMPLES/Export_Revit/Correspondance_Psets_Revit_IFC.csv). Les noms de paramètres Revit sont des exemples à adapter au gabarit du projet.

| Exigence | Propriété | Jeu et propriété IFC 4.3 | Jeu et propriété IFC2x3 | Paramètre Revit | Mécanisme d'export |
| --- | --- | --- | --- | --- | --- |
| EX-ARC-101 | Code d'unité fonctionnelle | MOA_Hopital.CodeUF | MOA_Hopital.CodeUF | MOA_CodeUF | Fichier utilisateur |
| EX-ARC-102 | Degré coupe-feu | Pset_DoorCommon.FireRating | Pset_DoorCommon.FireRating | FireRating[Type] | Jeux communs (même nom) |
| EX-CVC-101 | Numéro de série | Pset_ManufacturerOccurrence.SerialNumber | idem | SerialNumber | Jeux communs (même nom) |
| EX-CVC-101 | Identifiant d'actif | Pset_ConstructionOccurence.AssetIdentifier | MOA_Exploitation.IdentifiantActif | MOA_IdentifiantActif | Table de correspondance (4.3) ; fichier utilisateur (2x3) |
| EX-ELE-101 | Puissance maximale | Pset_ElectricGeneratorTypeCommon.MaximumPowerOutput | idem | MaximumPowerOutput[Type] | Jeux communs (même nom) |

Fichier de jeux utilisateur généré pour la variante IFC2x3 (MOA_Psets_IFC2X3.txt) :

```
PropertySet:	MOA_Hopital	I	IfcSpace
	CodeUF	Text	MOA_CodeUF
PropertySet:	MOA_Exploitation	I	IfcEnergyConversionDevice,IfcTransportElement
	DateMiseEnService	Text	MOA_DateMiseEnService
	IdentifiantActif	Text	MOA_IdentifiantActif
```

Partie B : synthèse des contrôles.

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

**Exiger la partie A dans l'EIR.** Un maître d'ouvrage public marocain qui veut alimenter sa GMAO à la réception peut écrire dans l'EIR, en plus des IDS : la version IFC (4.3, ou 2x3 si sa GMAO l'impose), la livraison de la configuration d'export et de la table de correspondance avec chaque maquette, l'option de stockage des GlobalId dans Revit, le système de coordonnées projeté fourni par le géomètre du projet, les regroupements de zones attendus (par exemple unités fonctionnelles et compartiments incendie pour un hôpital), et le seuil d'IfcBuildingElementProxy (zéro pour les équipements maintenables). Ces points sont vérifiables par le diagnostic et par les IDS.

**Bureaux d'études locaux.** Beaucoup de BET travaillent avec des gabarits Revit hérités et des familles d'éditeurs. La première livraison de test (jalon APD par exemple) sert à caler la configuration et la table : on la diagnostique, on corrige, et la configuration validée devient celle du projet jusqu'au DOE.

Partie B :

Un maître d'ouvrage public qui ne dispose pas encore de licences d'outils commerciaux peut démarrer avec IfcTester : gratuit, il fonctionne sur un poste standard et produit des rapports HTML lisibles par tous. L'assistant à maîtrise d'ouvrage peut lancer les contrôles et archiver les rapports dans le CDE.

Pour le cas B, le contrôle de l'IDS-ELE-001 est placé **avant** l'import en GMAO : un identifiant d'actif hors format bloquerait l'import ou créerait un doublon.

> [Pratique] Les délais de contrôle et de correction (par exemple cinq jours ouvrés pour le contrôle, dix pour la correction) doivent figurer dans l'EIR et être cohérents avec les délais du marché. Les valeurs données ici sont des exemples.

# Procédure étape par étape

**Partie A : produire l'IFC (titulaire).**

1. Vérifier la version de l'exportateur IFC et la mettre à jour pour l'année de Revit du projet ; la noter dans le BEP.
2. Charger la configuration d'export nommée du projet (ou la créer en suivant les tableaux de la section A5) et l'exporter dans le CDE.
3. Créer la vue 3D « IFC_EXPORT » et ses filtres ; n'y laisser que ce qui doit être livré.
4. Cocher « Building Story » sur les seuls niveaux d'étage ; placer et fermer toutes les pièces ; remplir ZoneName, ZoneName 2, ZoneName 3.
5. Affecter les classes IFC : catégories, puis « Export Type to IFC As » à la main ou par le nœud Dynamo en simulation puis en écriture.
6. Mettre à jour la table de correspondance des propriétés ; régénérer les fichiers de jeux utilisateur ; renseigner les paramètres.
7. Exporter un IFC par modèle.
8. Lancer le diagnostic : aucun point bloquant, alertes justifiées.
9. Revoir le fichier dans une visionneuse gratuite (les dix points de la section A3) ; si besoin, valider le schéma sur le service de buildingSMART.
10. Livrer l'IFC, la configuration d'export et la table de correspondance dans le CDE.

**Partie B : contrôler la livraison (maître d'ouvrage ou AMO).**

1. Recevoir la livraison IFC dans l'état « partagé » du CDE.
2. Vérifier l'identification du fichier (nom, révision, jalon) et sa version IFC (4.3 ou 2x3). Au premier échange, superposer les modèles et contrôler deux points connus.
3. Charger les IDS de la version en vigueur et de la même version IFC que le fichier (annexe de l'EIR).
4. Lancer le contrôle (IfcTester ou outil équivalent dont les résultats ont été comparés).
5. Produire les rapports HTML ou PDF, et le fichier BCF des anomalies.
6. Compléter par la revue manuelle des exigences non couvertes par IDS.
7. Rédiger le rapport de conformité et la décision.
8. Transmettre au titulaire (rapport + BCF).
9. Recevoir la livraison corrigée et recommencer à l'étape 2.
10. Noter la décision et son motif dans le registre des livraisons ; archiver rapports et décision avec la livraison.

# Tableau récapitulatif

**Partie A : réglages clés pour une livraison d'exploitation.**

| Onglet | Réglage clé | Ce qu'on vérifie dans l'IFC |
| --- | --- | --- |
| General | IFC 4.3 (ou 2x3 admis), phase finale, en-tête renseigné | FILE_SCHEMA, FILE_NAME |
| Additional Content | Vue 3D dédiée, éléments visibles seulement, espaces exportés, liens séparés | Contenu et IfcSpace présents |
| Property Sets | Jeux communs oui, jeux Revit non, jeux utilisateur MOA_ oui, classification réglée | Pset_ et MOA_ présents, aucun doublon |
| Level of Detail | Low | Taille du fichier |
| Advanced | GUID stocké dans Revit, élévation du site incluse, noms de types propres | GlobalId stables entre deux exports |
| Geographic Reference | Coordonnées partagées, système projeté de l'EIR | IfcMapConversion (IFC 4 et 4.3) |

**Partie B : étapes du contrôle.**

| Étape | Entrée | Sortie | Responsable |
| --- | --- | --- | --- |
| Dépôt | IFC du titulaire | Fichier dans le CDE | Titulaire |
| Contrôle IDS | IFC + IDS | Rapport HTML/JSON + BCF | MOA ou AMO |
| Revue | IFC + documents | Constats | MOA ou AMO |
| Décision | Rapports | Accepté / réserves / refusé | MOA |
| Correction | BCF | Nouvelle livraison | Titulaire |
| Archivage | Tout | Dossier de livraison | MOA |

# Erreurs fréquentes

**Partie A.**

1. Exporter avec la configuration de session, jamais enregistrée : l'export n'est pas reproductible.
2. Changer de version d'exportateur ou d'option « Split by level » en cours de projet sans comparer les GlobalId.
3. Cocher « Export Revit property sets » « pour être sûr » : fichier lourd et illisible.
4. Laisser des familles en « Modèles génériques » : autant de proxys introuvables par les IDS et la GMAO.
5. Utiliser encore les paramètres partagés IfcExportAs / IfcExportType avec Revit 2023 ou plus récent.
6. Cocher « Building Story » sur des niveaux de référence : étages fantômes dans la GMAO.
7. Oublier « Export rooms in 3D views » avec l'export de la vue : plus aucun espace.
8. Créer des jeux d'organisation préfixés Pset_, ou redéclarer un jeu standard dans le fichier utilisateur.
9. Modifier le fichier de jeux utilisateur à la main au lieu de la table de correspondance.
10. Contrôler l'export dans Revit (en le réimportant) au lieu d'une visionneuse tierce.

**Partie B.**

1. Contrôler sans figer la version des IDS.
2. Accepter le rapport d'un outil non comparé à IfcTester sur les fichiers de test.
3. Ne lire que les compteurs d'objets et ignorer le statut des spécifications.
4. Envoyer des anomalies par courriel sans lien avec les objets (au lieu du BCF).
5. Oublier la revue manuelle des exigences non couvertes par IDS.
6. Ne pas archiver le rapport avec la livraison.
7. Contrôler un IFC2x3 avec des IDS écrits pour IFC 4.3.
8. Laisser la personne qui corrige clore sa propre anomalie.
9. Remplacer un fichier refusé sans changer sa révision.

# Bonnes pratiques

**Partie A.**

1. Une configuration d'export nommée, versionnée et livrée avec la maquette.
2. Une version d'exportateur unique pour l'équipe, notée dans le BEP.
3. Une vue 3D d'export dédiée, avec ses filtres.
4. La catégorie juste d'abord, « Export Type to IFC As » ensuite, l'occurrence en dernier recours.
5. Une seule table de correspondance pour les propriétés, qui sert aussi aux IDS et au dictionnaire.
6. Le diagnostic et la visionneuse avant chaque livraison.

**Partie B.**

1. Un protocole écrit : quoi, comment, qui, quand.
2. Versions figées et notées : IDS, outil, IFC.
3. Rapport lisible + BCF pour la correction.
4. Contrôle avant tout import en GMAO.
5. Tester tout nouvel outil sur l'IFC conforme et l'IFC fautif du cours.
6. Archiver chaque contrôle dans le CDE.
7. Contrôler la superposition des modèles avant la détection des conflits.
8. Regrouper les conflits de même cause en une seule anomalie.

# Exercice d'application

**Exercice A (partie A).** (a) Lancez _scripts/diagnostic_export_ifc.py sur les quatre fichiers de 03_EXEMPLES/Cas_CHU/IFC_Test et relevez, pour chacun, les points bloquants et les alertes. (b) Pour l'objet en proxy du fichier fautif, indiquez la correction à faire dans Revit et la ligne à ajouter au tableau Correspondance_Classes_IFC.csv, en supposant qu'il s'agit d'une deuxième CTA d'un autre fabricant. (c) Le maître d'ouvrage veut connaître la fin de garantie des CTA. Ajoutez la ou les propriétés nécessaires à la table Correspondance_Psets_Revit_IFC.csv en appliquant la règle « le standard d'abord », pour IFC 4.3 et IFC2x3 ; régénérez les fichiers de jeux utilisateur et commentez le résultat. (d) Remplissez pour votre projet le tableau des réglages de la section A5 et justifiez trois réglages qui diffèrent des recommandations du cours.

**Exercice B (partie B).** À partir du rapport JSON 04_IDS/Rapports_Controle/IDS-STR-002__Cas_B_Poste_Source_fautif.json (ou de sa version HTML) : (a) identifiez les objets non conformes et la raison ; (b) rédigez les deux anomalies à transmettre au titulaire ; (c) rédigez la décision.

# Corrigé détaillé

**Exercice A.**

a) Résultats réels du 14/12/2026 :

| Fichier | Bloquants | Alertes |
| --- | --- | --- |
| Cas_CHU_IFC2X3_conforme.ifc | Aucun | Aucun IfcZone |
| Cas_CHU_IFC2X3_fautif.ifc | 1 IfcBuildingElementProxy sur 9 éléments (11 %) | Aucun IfcZone ; 1 élément sans jeu de propriétés |
| Cas_CHU_IFC4X3_conforme.ifc | Aucun | Aucun IfcZone ; pas de géoréférencement |
| Cas_CHU_IFC4X3_fautif.ifc | 1 IfcBuildingElementProxy sur 9 éléments (11 %) | Aucun IfcZone ; pas de géoréférencement ; 1 élément sans jeu de propriétés |

En IFC2x3, l'absence d'IfcMapConversion n'est pas signalée : ce schéma n'a pas d'entité de géoréférencement native.

b) Dans Revit, ouvrir les propriétés du type de la famille, « Export Type to IFC As » = IfcUnitaryEquipment, type prédéfini AIRHANDLER (variante IFC2x3 : IfcUnitaryEquipmentType, AIRHANDLER). Mieux encore, si la famille est en « Modèles génériques », la passer en « Équipement mécanique ». Ligne du tableau : « Équipement mécanique;<mot du nom de famille>;;IfcUnitaryEquipment;AIRHANDLER;IfcUnitaryEquipmentType;AIRHANDLER;Deuxième fabricant de CTA ».

c) Piège volontaire. Le jeu standard Pset_Warranty existe dans les deux schémas, mais pas avec les mêmes propriétés (gabarits IfcOpenShell 0.9.0 vérifiés le 14/12/2026) : en IFC2x3, il contient WarrantyEndDate ; en IFC 4.3, il ne la contient plus et propose WarrantyStartDate et WarrantyPeriod (durée). On ajoute donc deux lignes standard : Pset_Warranty.WarrantyStartDate (dans les deux schémas) et Pset_Warranty.WarrantyPeriod (IFC 4.3 ; en IFC2x3, le projet peut retenir WarrantyEndDate ou WarrantyPeriod, qui existe aussi). La date de fin se calcule dans la GMAO. Aucune de ces propriétés ne va dans un jeu MOA_ : les fichiers MOA_Psets_*.txt régénérés ne changent pas. Ce cas montre pourquoi la table porte une colonne par schéma.

d) Réponse libre ; on attend une justification par l'usage (par exemple « Space boundaries 2nd level : le MOA a demandé une simulation énergétique »).

Barème sur 20 : diagnostic lu correctement (5), correction de classe juste et durable (5), règle « le standard d'abord » appliquée (5), réglages justifiés (5).

**Exercice B.**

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

**Partie A.**

1. Où lire la version de l'exportateur qui a produit un IFC ?
2. Pourquoi faut-il cocher « Export rooms, areas and spaces in 3D views » quand on exporte les seuls éléments visibles ?
3. Quel paramètre Revit fixe la classe IFC d'un type depuis Revit 2023 ?
4. Comment exporter trois regroupements de zones indépendants depuis les pièces ?
5. Un jeu de propriétés propre au maître d'ouvrage peut-il s'appeler Pset_Hopital ?
6. Quelle option de l'onglet Advanced garantit des GlobalId stables d'une livraison à l'autre ?

**Réponses A.** 1 dans l'en-tête, champs du FILE_NAME ; 2 sinon les espaces ne sont pas exportés ; 3 « Export Type to IFC As » (et « Type IFC Predefined Type ») ; 4 ZoneName, ZoneName 2 et ZoneName 3 ; 5 non, le préfixe Pset_ est réservé à buildingSMART, on utilise MOA_ ; 6 « Store the IFC GUID in an element parameter after export ».

**Partie B.**

1. L'IDS remplace-t-il la revue manuelle ? a) Oui ; b) Non.
2. Quel format transmet les anomalies rattachées aux objets ?
3. Pourquoi tester un outil tiers sur les fichiers de test du cours ?
4. Une règle « aucun objet générique » peut-elle échouer alors que tous les objets « passent » ?
5. Que doit noter un rapport opposable ?
6. Deux modèles présentent un écart qui grandit avec la distance à l'origine. Quelle cause chercher ?
7. Qui clôt une anomalie corrigée ?

**Réponses.** 1 b ; 2 BCF ; 3 pour vérifier que son implémentation donne les mêmes résultats ; 4 oui, c'est la présence de l'objet qui fait échouer la règle ; 5 versions des IDS, de l'outil et de l'IFC, date, opérateur ; 6 une erreur d'angle ou d'unité ; 7 une autre personne que celle qui a corrigé, après vérification sur la nouvelle livraison.

# Résumé du module

- Un IFC propre se **produit** : exportateur à jour et unique, configuration nommée et livrée, vue 3D dédiée.
- Pour l'exploitation : classes justes (**pas d'IfcBuildingElementProxy**), **arbre spatial complet** avec espaces et zones, jeux **Pset_ d'abord** puis **MOA_**, **GlobalId stockés** et coordonnées partagées.
- Les classes se corrigent à la main ou **avec Dynamo** à partir d'un tableau ; les propriétés se gèrent par **une table de correspondance unique**.
- Avant de livrer : **diagnostic** puis **visionneuse gratuite**.
- Le contrôle est le dernier maillon de la chaîne **EIR → exigences → LOIN → IDS → IFC → contrôle → rapport → correction → validation**.
- **IfcTester** (libre) suffit pour démarrer ; tout autre outil est comparé sur les fichiers de test.
- Les anomalies circulent en **BCF**, rattachées aux objets.
- Un rapport opposable note **versions, date et opérateur**, et se termine par une **décision**, inscrite avec son motif dans le registre des livraisons.
- Une livraison **IFC2x3** se contrôle avec la **variante IFC2X3** des IDS, jamais avec les IDS IFC 4.3.

**Pièce à produire :** le protocole de contrôle et un rapport de conformité du projet de l'apprenant.

#! Références citées dans ce module

| Référence | Usage | Statut au 14/12/2026 |
| --- | --- | --- |
| IDS 1.0 | Règles contrôlées | Version finale, juin 2024 |
| IfcTester / IfcOpenShell 0.9.0 | Outil utilisé | Testé dans ce cours |
| BCF (buildingSMART) | Anomalies | Version 2.1 produite par IfcTester ; dernière édition à vérifier |
| Solibri, BIMcollab, Plannerly, Bonsai | Outils cités | Documentation éditeur, non testés |
| Exportateur IFC pour Revit (Autodesk/revit-ifc, GitHub) | Versions et installation (partie A) | Page des versions consultée (copie de septembre 2026) ; à revérifier |
| Aide Autodesk Revit 2025 à 2027 : IFC Export Setup Options, Manage IFC Export Mapping Settings, Specify IFC Entities for Families, Export User Defined Properties, IFC Parameter Mapping | Onglets et options d'export | Consultée le 14/12/2026 ; non rejouée dans Revit |
| Autodesk, Revit IFC open BIM manual (2022) | Jeux communs, fichier utilisateur, zones, Building Story | Consulté le 14/12/2026 ; certaines interfaces ont changé depuis |
| Wiki OSArch : Revit setup for OpenBIM | Arbre spatial, ordre de décision des classes | Documentation communautaire, consultée le 14/12/2026 |
| Visionneuses : BIMcollab Zoom, KITModelViewer, BIMvision, Open IFC Viewer ; service de validation buildingSMART | Revue de l'export | Pages éditeurs consultées le 14/12/2026 ; non testées |
