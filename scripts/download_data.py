import os
import requests

def setup_data_folder():
    """Crée le dossier data s'il n'existe pas encore."""
    if not os.path.exists('data'):
        os.makedirs('data')
        print("✅ Dossier 'data' créé.")

def download_file(url, filename):
    """Télécharge un fichier depuis une URL et l'enregistre dans data/."""
    path = os.path.join('data', filename)
    print(f"⏳ Téléchargement de {filename}...")
    
    try:
        response = requests.get(url)
        response.raise_for_status() # Vérifie si le téléchargement a réussi
        
        with open(path, 'wb') as f:
            f.write(response.content)
        print(f"👍 Fichier sauvegardé sous : {path}")
        
    except Exception as e:
        print(f"❌ Erreur lors du téléchargement : {e}")

if __name__ == "__main__":
    setup_data_folder()
    
    # REMPLACE CES URLS par les liens directs vers tes fichiers de l'OMS ou de la Banque Mondiale
    # Exemple fictif :
    # Utilisons des vrais liens de la Banque Mondiale pour le test
    datasets = {
        "prevalence_hiv.zip": "https://api.worldbank.org/v2/en/indicator/SH.DYN.AIDS.ZS?downloadformat=csv",
        "mortality_hiv.zip": "https://api.worldbank.org/v2/en/indicator/SH.DYN.MORT?downloadformat=csv"
    }
    
    for name, url in datasets.items():
        download_file(url, name)