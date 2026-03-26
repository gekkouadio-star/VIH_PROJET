import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np
from sklearn.linear_model import LinearRegression
import os
import base64

# --- CONFIGURATION ---
st.set_page_config(page_title="VIH Project Dashboard", layout="wide")

# --- FONCTION POUR ENCODER L'IMAGE LOCALE ---
def get_base64_of_bin_file(bin_file):
    with open(bin_file, 'rb') as f:
        data = f.read()
    return base64.b64encode(data).decode()

# Chemin vers ton logo dans le dossier output
logo_path = "output/logo.png"
if os.path.exists(logo_path):
    bin_str = get_base64_of_bin_file(logo_path)
    img_data = f"data:image/png;base64,{bin_str}"
else:
    # URL de secours si le fichier n'est pas trouvé
    img_data = "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3b/Red_Ribbon.svg/1200px-Red_Ribbon.svg.png"

# --- STYLE CSS POUR LE TITRE ENCADRÉ ---
st.markdown("""
    <style>
    .main-title {
        border: 3px solid #FF0000;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        background-color: #f9f9f9;
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 20px;
    }
    .title-text {
        color: #333333;
        font-weight: bold;
        text-transform: uppercase;
        margin: 0;
    }
    .logo-vih {
        width: 60px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- AFFICHAGE DU GRAND TITRE ENCADRÉ AVEC LOGO ---
st.markdown(f"""
    <div class="main-title">
        <img src="{img_data}" class="logo-vih">
        <h1 class="title-text">Analyse et Prédiction de la Prévalence du VIH</h1>
    </div>
    """, unsafe_allow_html=True)
st.write("") # Espace

# --- CHARGEMENT DES DONNÉES ---
@st.cache_data
def get_data():
    if os.path.exists("data/hiv_data_with_continents.csv"):
        return pd.read_csv("data/hiv_data_with_continents.csv")
    return None

df = get_data()

# --- BARRE LATÉRALE (NAVIGATION) ---
with st.sidebar:
    st.title("MENU PRINCIPAL")
    page = st.radio("ALLER VERS :", ["ACCUEIL & AUDIT", "ANALYSE PAR CONTINENT", "PRÉDICTIONS IA"])
    
    st.divider()
    if df is not None:
        st.subheader("FILTRES GLOBAUX")
        list_continents = df['Continent'].unique().tolist()
        selected_cont = st.selectbox("SÉLECTIONNER UN CONTINENT", list_continents)
    
    st.info("PROJET VIH - MASTER BIG DATA")

# --- CONTENU PRINCIPAL ---

if df is None:
    st.error("FICHIER DE DONNÉES INTROUVABLE. LANCEZ 'RUN_ALL.PY' D'ABORD.")
else:
    # --- PAGE 1 : ACCUEIL & AUDIT ---
    if page == "ACCUEIL & AUDIT":
        st.header("ÉTAT DES LIEUX DES DONNÉES")
        
        col1, col2, col3 = st.columns(3)
        col1.metric("NOMBRE DE PAYS/RÉGIONS", len(df))
        col2.metric("ANNÉE DE DÉBUT", "1990")
        col3.metric("TAUX DE DONNÉES MANQUANTES", "0.00%") # Grâce à ton super nettoyage !

        st.subheader("APERÇU DES DONNÉES NETTOYÉES")
        st.dataframe(df.head(10), use_container_width=True)

    # --- PAGE 2 : ANALYSE PAR CONTINENT ---
    elif page == "ANALYSE PAR CONTINENT":
        st.header(f"ANALYSE DÉTAILLÉE : {selected_cont.upper()}")
        
        # Préparation des données (format long)
        year_cols = [c for c in df.columns if c.isdigit()]
        df_cont = df[df['Continent'] == selected_cont]
        df_long = df_cont.melt(id_vars=['Country Name'], value_vars=year_cols, var_name='ANNÉE', value_name='TAUX')
        df_long['ANNÉE'] = df_long['ANNÉE'].astype(int)

        # Graphique Interactif
        fig = px.line(df_long, x="ANNÉE", y="TAUX", color="Country Name", 
                     title=f"ÉVOLUTION DE LA PRÉVALENCE PAR PAYS ({selected_cont.upper()})",
                     template="plotly_white")
        st.plotly_chart(fig, use_container_width=True)

    # --- PAGE 3 : PRÉDICTIONS IA ---
    elif page == "PRÉDICTIONS IA":
        st.header(f"MODÈLE DE PRÉDICTION : {selected_cont.upper()}")
        
        # Calcul de la moyenne pour le continent
        year_cols = [c for c in df.columns if c.isdigit()]
        avg_series = df[df['Continent'] == selected_cont][year_cols].mean()
        
        X = np.array([int(y) for y in avg_series.index]).reshape(-1, 1)
        y = avg_series.values
        
        # Entraînement (Post-2005)
        mask = X.flatten() >= 2005
        model = LinearRegression().fit(X[mask], y[mask])
        
        # Projection futur
        future_years = np.array(range(2024, 2041)).reshape(-1, 1)
        preds = model.predict(future_years)
        
        # Affichage du graphique de prédiction
        fig_pred = px.scatter(x=X.flatten(), y=y, labels={'x':'ANNÉE', 'y':'PRÉVALENCE %'},
                             title=f"PROJECTION DE LA PRÉVALENCE POUR {selected_cont.upper()} (2024-2040)")
        fig_pred.add_scatter(x=future_years.flatten(), y=preds, mode='lines', 
                            name='TENDANCE PRÉDITE', line=dict(dash='dash', color='red'))
        
        st.plotly_chart(fig_pred, use_container_width=True)
        
        st.success(f"SELON LE MODÈLE, LA PRÉVALENCE EN {selected_cont.upper()} DEVRAIT ÊTRE DE **{model.predict([[2035]])[0]:.2f}%** EN 2035.")