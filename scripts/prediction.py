import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt
import os

def predict_hiv_trend(input_file, target_continent="Africa"):
    path = os.path.join('data', input_file)
    df = pd.read_csv(path)

    # 1. Filtrer pour le continent cible et préparer les données
    df_cont = df[df['Continent'] == target_continent]
    year_cols = [col for col in df.columns if col.isdigit()]
    
    # Calcul de la moyenne annuelle pour le continent
    yearly_mean = df_cont[year_cols].mean()
    
    X = np.array([int(y) for y in yearly_mean.index]).reshape(-1, 1) # Années (ex: 1990, 1991...)
    y = yearly_mean.values # Taux de prévalence

    # On ne prend que les données à partir de 2005 pour la prédiction (tendance actuelle descendante)
    # Prédire sur toute la courbe (montée + descente) fausserait le modèle linéaire
    mask = X.flatten() >= 2005
    X_recent = X[mask]
    y_recent = y[mask]

    # 2. Entraîner le modèle
    model = LinearRegression()
    model.fit(X_recent, y_recent)

    # 3. Prédire le futur (jusqu'en 2035)
    future_years = np.array(range(2024, 2036)).reshape(-1, 1)
    predictions = model.predict(future_years)

    # 4. Visualisation
    plt.figure(figsize=(10, 5))
    plt.scatter(X, y, color='orange', label='Données réelles (Moyenne Afrique)')
    plt.plot(future_years, predictions, color='red', linestyle='--', label='Prédiction (2024-2035)')
    
    plt.title(f'Prédiction de la prévalence du VIH : {target_continent}', fontsize=14)
    plt.xlabel('Année')
    plt.ylabel('Prévalence (%)')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Sauvegarde
    output_path = os.path.join('output', f'prediction_{target_continent}.png')
    plt.savefig(output_path)
    print(f"🔮 Prédiction générée : {output_path}")
    plt.show()

if __name__ == "__main__":
    predict_hiv_trend("hiv_data_with_continents.csv")