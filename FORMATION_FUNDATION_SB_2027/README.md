# FORMATION FUNDATION SB 2027 — Construire un EIR de A à Z

Cours professionnel en 17 modules sur la construction des exigences d'échange d'information (EIR) par le maître d'ouvrage, selon l'ISO 19650, l'ISO 7817-1 (LOIN), IFC 4.3 et IDS 1.0.

Le cours est produit par étapes validées une à une (voir le programme). Les fichiers Word et Excel sont **générés** à partir des sources : on corrige la source, puis on relance le script.

## Arborescence

| Dossier | Contenu | État |
| --- | --- | --- |
| `00_GUIDE_GENERAL/` | Programme de formation, guide complet | Programme livré (étape 1) |
| `01_MODULES/` | Les fascicules (un .docx par module) | 17 fascicules. Modules 1 à 15 mis à jour le 01/01/2027 (version 1.1, ou 1.2 pour les modules 10 et 11), en relecture ; modules 16 et 17 en version 1.0 |
| `02_TEMPLATES/` | Questionnaire MOA, modèle d'EIR, matrices Excel | Livré (étape 7) : 5 classeurs Excel avec contrôles, questionnaire MOA et modèle d'EIR Word, en attente de validation |
| `03_EXEMPLES/` | Cas A bâtiment tertiaire, cas B poste source HT/MT, cas CHU, export IFC depuis Revit (`Export_Revit`), classeurs COBie (`COBie_CHU`), chaîne de données (`Chaine_Donnees_CHU`) | Cas CHU, exemples d'export Revit, classeurs COBie et chaîne de données livrés ; cas A et B à produire |
| `04_IDS/` | Fichiers IDS, IFC de test, rapports de contrôle | 6 IDS IFC 4.3 (référence) + variante IFC2X3, validés (XSD) et testés sur 8 IFC ; rapports HTML, JSON et BCF |
| `05_EVALUATION/` | Exercices, corrigés, évaluation finale | À produire |
| `06_REFERENCES/` | Bibliographie, sources et glossaire FR/EN | Livré (étape 2) |
| `_sources/` | Textes Markdown et données YAML (source unique) | |
| `_scripts/` | Générateurs DOCX/XLSX | |
| `_tests/` | Contrôles automatiques (pytest) | |

## Régénérer les documents

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r FORMATION_FUNDATION_SB_2027/requirements.txt
cd FORMATION_FUNDATION_SB_2027/_scripts
python generer_programme.py
python generer_bibliographie.py
cd .. && python -m pytest -q _tests
```

Les fascicules sont produits par `python generer_module.py 1 2 3` (numéros au choix). La table des matières est remplie d'avance par `_scripts/sommaire.py`, qui demande LibreOffice ; dans Word, un clic droit puis « Mettre à jour le champ » la recalcule.

## Règles de fiabilité

- Une norme, un standard ou un texte n'est cité dans un module que s'il figure dans `_sources/references.yaml`, avec son niveau de vérification.
- Aucun code Uniclass, code BPU ou propriété IFC n'est inventé. Les colonnes BPU portent « à renseigner depuis le BPU du marché ».
- Toute valeur technique fictive porte la mention « exemple pédagogique ».
- Un fichier IDS n'est livré comme fonctionnel qu'après validation contre le schéma XSD officiel et exécution sur un IFC.
