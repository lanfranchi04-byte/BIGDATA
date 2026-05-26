# L'objectif est de publier sur internet notre propre application Streamlit
#pour visualiser des données 

# Instruction pour éxécuter l'application :
# conda activate ESTP-TNC
# streamlit run Rendu.py

# rappel pour déploiement de l'application sur streamlit cloud :
# uploader dans un repo github 
# creer l'app dans streamlit 

#STEP 1 : importer les bibliothèques nécessaires
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import plotly.express as px
import time 

# STEP 2 : Demander le nom de l'utilisateur et le saluer 
st.set_page_config(page_title="Data Visualizer") # On utilise l'ensemble de la page 
st.markdown("""<style>[data-testid="stSidebar"]{background: linear-gradient(180deg,#0f0f0f,#1a1a1a)}</style>""", unsafe_allow_html=True) # Personnalisation du fond de la sidebar
st.title("Page WEB") # Titre de la page
st.write("Bienvenue sur mon application Streamlit !") # Message de bienvenue

st.sidebar.header(" Options") # Titre de la sidebar
nom = st.sidebar.text_input("Entrez votre nom") # Champ de saisie pour le nom de l'utilisateur
if nom:
    st.sidebar.success(f"Bonjour, {nom} !") # Message de bienvenue personnalisé dans la sidebar


# STEP 3 : chargement d'un fichier
uploaded_file = st.file_uploader("Téléversez un fichier Excel (.csv)", type="csv") # Champ de téléchargement de fichier, accepte les fichiers CSV

if uploaded_file is not None:
    st.write("Fichier chargé avec succès !") # Message de confirmation de chargement du fichier

# STEP 4 : Choix du modèle 

st.subheader("Choix du mode de visualisation : 2D ou 3D") # Sous-titre pour la section de choix du mode de visualisation

mode = st.selectbox("Choisir le type de graphique :",options=["2D", "3D"], index=0)  # index=0 pour sélectionner "2D" par défaut

st.markdown(f"Mode sélectionné : **{mode}**") # Affichage du mode sélectionné avec mise en forme en gras
st.markdown("""<hr style="height:8px;border:none;background-color:black;border-radius:10px;">""", unsafe_allow_html=True) # Ligne de séparation personnalisée avec du CSS

# Si un fichier est chargé
if uploaded_file is not None:
    # Charger le fichier dans un DataFrame
    df = pd.read_csv(uploaded_file)
    st.write("Aperçu des données :")
    st.dataframe(df.head())  # Afficher les premières lignes du DataFrame

    # Si mode 2D sélectionné
    if mode == "2D":
        # Sélectionner deux colonnes numériques
        numeric_cols = df.select_dtypes(include=np.number).columns.tolist()
        if len(numeric_cols) >= 2:  # Vérifier qu'il y a au moins deux colonnes numériques
            col1 = st.selectbox("Sélectionnez la première colonne :", numeric_cols, key="col1") 
            col2 = st.selectbox("Sélectionnez la deuxième colonne :", numeric_cols, key="col2")
            if col1 and col2: # Vérifier que les colonnes ont été sélectionnées
                st.write(f"Graphique 2D entre {col1} et {col2} :")
                st.line_chart(df[[col1, col2]]) # Afficher un graphique linéaire avec les deux colonnes sélectionnées
        else:
            st.warning("Le fichier doit contenir au moins deux colonnes numériques.")
    else:
        # Sélectionner trois colonnes numériques
        numeric_cols = df.select_dtypes(include=np.number).columns.tolist() # Sélectionner les colonnes numériques du DataFrame
        if len(numeric_cols) >= 3: # Vérifier qu'il y a au moins trois colonnes numériques
            col1 = st.selectbox("Sélectionnez la première colonne :", numeric_cols, key="col1_3d")
            col2 = st.selectbox("Sélectionnez la deuxième colonne :", numeric_cols, key="col2_3d")
            col3 = st.selectbox("Sélectionnez la troisième colonne :", numeric_cols, key="col3_3d")
            if col1 and col2 and col3: # Vérifier que les trois colonnes ont été sélectionnées
                st.write(f"Graphique 3D :")
                fig = px.scatter_3d(df, x=col1, y=col2, z=col3) # Créer un graphique de dispersion 3D avec les trois colonnes sélectionnées
                fig.update_layout(template="plotly_dark")
                st.plotly_chart(fig) 
        else:
            st.warning("Le fichier doit contenir au moins trois colonnes numériques.")


   


