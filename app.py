import streamlit as st
import numpy as np
from data import load_data, get_scaler, scale_data
from model import train_model, predict
from sklearn.model_selection import train_test_split

def run_app():
    st.set_page_config(
        page_title="Prédiction Diabète 🩺",
        page_icon="🩺",
        layout="centered",
        initial_sidebar_state="expanded"
    )

    # ---------- Header ----------
    st.markdown(
        "<h1 style='text-align: center; color: darkblue;'>🩺 Prédiction du Diabète</h1>",
        unsafe_allow_html=True
    )
    st.markdown(
        "<p style='text-align: center;'>Ce modèle prédit si une personne est diabétique ou non selon ses données médicales.</p>",
        unsafe_allow_html=True
    )
    st.write("---")

    # ---------- Chargement des données ----------
    X, Y = load_data()
    X_train, X_test, Y_train, Y_test = train_test_split(
        X, Y, test_size=0.2, stratify=Y, random_state=2
    )
    scaler = get_scaler(X_train)
    X_train_scaled = scale_data(scaler, X_train)
    X_test_scaled  = scale_data(scaler, X_test)
    classifier = train_model(X_train_scaled, Y_train)

    # ---------- Inputs utilisateur ----------
    st.subheader("Veuillez saisir vos données médicales :")
    col1, col2 = st.columns(2)
    
    with col1:
        pregnancies = st.number_input('Grossesses', 0, 20, 1)
        glucose = st.number_input('Glucose (mg/dL)', 0, 200, 120)
        blood_pressure = st.number_input('Pression artérielle (mmHg)', 0, 140, 70)
        skin_thickness = st.number_input('Épaisseur de la peau (mm)', 0, 100, 20)
    
    with col2:
        insulin = st.number_input("Insuline (µU/mL)", 0, 900, 79)
        bmi = st.number_input("IMC", 0.0, 70.0, 25.0)
        dpf = st.number_input("Fonction héréditaire (DPF)", 0.0, 3.0, 0.5)
        age = st.number_input("Âge", 10, 120, 30)

    st.write("---")

    # ---------- Bouton de prédiction ----------
    if st.button("🔎 Prédire"):
        input_data = np.array([[pregnancies, glucose, blood_pressure,
                                skin_thickness, insulin, bmi, dpf, age]])
        pred, proba = predict(classifier, scaler, input_data)

        st.subheader("🔬 Résultat de la prédiction :")
        if pred == 0:
            st.success(f"✅ La personne **n'est pas diabétique** — confiance : **{proba:.2%}**")
        else:
            st.error(f"⚠️ La personne **est diabétique** — confiance : **{proba:.2%}**")
    
    # ---------- Bouton de réinitialisation ----------
    if st.button("🔄 Recommencer"):
        for key in st.session_state.keys():
            del st.session_state[key]
        st.rerun()
