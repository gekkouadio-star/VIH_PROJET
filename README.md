# ANALYSE ET PRÉDICTION DE LA PRÉVALENCE DU VIH (1990 - 2040)

Ce projet est une plateforme interactive de Data Science permettant d'analyser l'évolution mondiale du VIH. Il combine le traitement de données massives (Big Data), la visualisation interactive et le Machine Learning pour projeter les tendances futures.

---

## FONCTIONNALITÉS PRINCIPALES

* **Audit de Données** : Identification précise des lacunes de données par année et par continent.
* **Nettoyage Avancé** : 
    * Suppression des colonnes vides (1960-1989).
    * Passage de **63.48%** de données manquantes à **0.00%** via une interpolation linéaire par pays.
* **Analyse par Continent** : Visualisation dynamique des trajectoires épidémiques nationales.
* **Prédiction IA** : Modèle de régression linéaire entraîné sur les données post-2005 pour prédire la prévalence jusqu'en **2040**.
* **Dashboard Interactif** : Interface déployée avec Streamlit incluant une navigation latérale ergonomique.

---

## STRUCTURE DU PROJET

```text
VIH_PROJECT/
├── app.py              # Interface utilisateur Streamlit (Dashboard)
├── run_all.py          # Script d'automatisation (Pipeline complet)
├── scripts/            # Moteurs de traitement
│   ├── download_data.py   # Récupération API Banque Mondiale
│   ├── clean_data.py      # Nettoyage et interpolation
│   ├── add_continent.py   # Mapping géographique (ISO-Alpha)
│   ├── plot_continent.py  # Génération des graphiques statiques
│   ├── prediction.py      # Modélisation Machine Learning
│   └── show_indicators.py # Audit des valeurs manquantes (NaN)
├── data/               # Dossier des données (Ignoré par Git)
├── output/             # Dossier des exports visuels (Ignoré par Git)
├── requirements.txt    # Dépendances du projet
└── .gitignore          # Protection des fichiers locaux et de l'environnement

---

### Pourquoi ce README est top :
1. **Il explique le "Pourquoi"** : On comprend que tu as choisi 1990 parce que c'était plus pertinent.
2. **Il montre la technique** : Tu parles de "Régression Linéaire" et "d'Interpolation", ce sont des mots-clés que les recruteurs adorent.
3. **Il est propre** : L'arborescence des fichiers permet de comprendre ton organisation en un coup d'œil.

**C'est la fin de ce sprint de code ! Est-ce que tu es fier du résultat final sur ton MacBook ?**