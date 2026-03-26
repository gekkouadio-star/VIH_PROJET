import os
import zipfile
import pandas as pd

def clean_hiv_data(csv_filename, output_name):
    path = os.path.join('data', csv_filename)
    df = pd.read_csv(path, skiprows=4)
    
    # 1. Suppression des colonnes de métadonnées inutiles
    cols_to_drop = ['Indicator Name', 'Indicator Code', 'Unnamed: 68']
    df = df.drop(columns=[c for c in cols_to_drop if c in df.columns])
    
    # 2. Suppression des années "fantômes" (1960 à 1989)
    # On ne garde que 'Country Name', 'Country Code' et les années >= 1990
    years_to_keep = [col for col in df.columns if col.isdigit() and int(col) >= 1990]
    columns_to_keep = ['Country Name', 'Country Code'] + years_to_keep
    df = df[columns_to_keep]
    
    # 3. Interpolation pour boucher les petits trous après 1990
    # On interpole horizontalement (par pays) pour suivre la logique temporelle
    df[years_to_keep] = df[years_to_keep].interpolate(axis=1, limit_direction='both')
    
    # 4. Dernier recours : si un pays n'a VRAIMENT aucune donnée du tout, on met 0
    df = df.fillna(0)
    
    output_path = os.path.join('data', output_name)
    df.to_csv(output_path, index=False)
    
    print(f"✂️  Années avant 1990 supprimées.")
    print(f"📈 Interpolation terminée.")
    print(f"✅ Fichier final propre : {output_path}")

if __name__ == "__main__":
    # On suppose que le ZIP est déjà extrait, sinon décommente la ligne suivante :
    # extract_zip("prevalence_hiv.zip")
    
    files = os.listdir('data')
    hiv_csv = [f for f in files if f.startswith('API_SH.DYN.AIDS') and f.endswith('.csv')][0]
    clean_hiv_data(hiv_csv, "hiv_prevalence_clean.csv")