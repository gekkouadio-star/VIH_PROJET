import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def generate_plots(input_file):
    path = os.path.join('data', input_file)
    df = pd.read_csv(path)

    # 1. Préparation des données pour le graphique
    # On filtre pour ne garder que les vrais continents (on exclut 'Other/Region')
    df_continents = df[df['Continent'] != 'Other/Region']

    # On transforme le format "large" (une colonne par année) en format "long" (une colonne 'Année' et une 'Valeur')
    # Les années à la Banque Mondiale vont souvent de 1960 à 2023
    year_cols = [col for col in df.columns if col.isdigit()]
    df_long = df_continents.melt(id_vars=['Continent', 'Country Name'], 
                                 value_vars=year_cols, 
                                 var_name='Year', 
                                 value_name='Prevalence')

    # Conversion de l'année en nombre entier
    df_long['Year'] = pd.to_numeric(df_long['Year'])
    # Suppression des lignes sans données (NaN)
    df_long = df_long.dropna(subset=['Prevalence'])

    # 2. Création du graphique
    plt.figure(figsize=(12, 6))
    sns.set_style("whitegrid")
    
    # On trace la moyenne par continent au fil du temps
    sns.lineplot(data=df_long, x='Year', y='Prevalence', hue='Continent', marker='o')

    plt.title('Évolution de la prévalence du VIH par Continent (%)', fontsize=15)
    plt.xlabel('Année', fontsize=12)
    plt.ylabel('Taux de prévalence (%)', fontsize=12)
    plt.legend(title='Continent', bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()

    # 3. Sauvegarde
    if not os.path.exists('output'):
        os.makedirs('output')
    
    output_path = os.path.join('output', 'hiv_trends_by_continent.png')
    plt.savefig(output_path)
    print(f"📊 Graphique généré avec succès : {output_path}")
    plt.show() # Cela ouvrira une fenêtre sur ton Mac avec le graphique

if __name__ == "__main__":
    generate_plots("hiv_data_with_continents.csv")