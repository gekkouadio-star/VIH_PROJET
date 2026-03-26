import subprocess
import sys

def execute(script_name):
    print(f"\n[RUNNING] {script_name}...")
    # On utilise sys.executable pour être sûr d'utiliser le Python de ton 'env'
    process = subprocess.run([sys.executable, f"scripts/{script_name}"])
    if process.returncode != 0:
        print(f"❌ Erreur dans {script_name}. Arrêt du pipeline.")
        sys.exit(1)

if __name__ == "__main__":
    print("🚀 DÉMARRAGE DU PIPELINE VIH_PROJECT")
    
    # L'ordre exact des scripts à lancer
    scripts = [
        "download_data.py",
        "clean_data.py",
        "add_continent.py",
        "plot_continent.py",
        "prediction.py"
    ]
    
    for s in scripts:
        execute(s)
        
    print("\n✅ TOUT EST TERMINÉ ! Tes graphiques sont dans le dossier 'output/'.")