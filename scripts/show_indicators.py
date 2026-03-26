import pandas as pd
import os

def audit_missing_data(file_path):
    if not os.path.exists(file_path):
        print(f"❌ Fichier introuvable : {file_path}")
        return

    df = pd.read_csv(file_path)
    
    # 1. Total global
    total_cells = df.size
    total_missing = df.isnull().sum().sum()
    percent_missing = (total_missing / total_cells) * 100
    
    print("-" * 30)
    print(f"📊 AUDIT DES DONNÉES : {file_path}")
    print(f"Total de données manquantes : {total_missing} ({percent_missing:.2f}%)")
    print("-" * 30)

    # 2. Top 5 des années les plus vides
    # On ne regarde que les colonnes numériques (les années)
    year_cols = [col for col in df.columns if col.isdigit()]
    missing_per_year = df[year_cols].isnull().sum().sort_values(ascending=False)
    
    print("\n📅 Top 5 des années avec le plus de données manquantes :")
    print(missing_per_year.head(5))

    # 3. Manquants par Continent (si la colonne existe)
    if 'Continent' in df.columns:
        print("\n🌍 Données manquantes par Continent :")
        print(df.groupby('Continent')[year_cols].apply(lambda x: x.isnull().sum().sum()))

if __name__ == "__main__":
    # On vérifie d'abord sur le fichier nettoyé (avant l'ajout des continents)
    audit_missing_data("data/hiv_prevalence_clean.csv")