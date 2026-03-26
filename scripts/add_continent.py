import pandas as pd
import os
from pycountry_convert import country_alpha3_to_country_alpha2, country_alpha2_to_continent_code

def get_continent(attr):
    """Convertit un code pays ISO3 en nom de continent complet."""
    try:
        # 1. ISO3 (ex: FRA) -> ISO2 (ex: FR)
        cn_a2_code = country_alpha3_to_country_alpha2(attr)
        # 2. ISO2 -> Code Continent (ex: EU)
        continent_code = country_alpha2_to_continent_code(cn_a2_code)
        # 3. Code Continent -> Nom complet
        continents = {
            'AF': 'Africa', 'AS': 'Asia', 'EU': 'Europe', 
            'NA': 'North America', 'SA': 'South America', 'OC': 'Oceania', 'AN': 'Antarctica'
        }
        return continents.get(continent_code, "Unknown")
    except:
        return "Other/Region" # Pour les groupes comme "World" ou "Low income"

def add_continents(input_file, output_file):
    path = os.path.join('data', input_file)
    df = pd.read_csv(path)
    
    print("🌍 Attribution des continents via les codes ISO...")
    # 'Country Code' est la colonne de la Banque Mondiale (ex: ABW, AFG...)
    df['Continent'] = df['Country Code'].apply(get_continent)
    
    output_path = os.path.join('data', output_file)
    df.to_csv(output_path, index=False)
    print(f"✅ Terminé ! Fichier enrichi : {output_path}")

if __name__ == "__main__":
    add_continents("hiv_prevalence_clean.csv", "hiv_data_with_continents.csv")