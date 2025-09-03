import streamlit as st

st.title("👨‍⚕️ Conseiller Santé RH")

st.header("Calcul de l'IMC")
taille = st.number_input("Votre taille (en mètres)", min_value=1.0, max_value=2.5, step=0.01)
poids = st.number_input("Votre poids (en kg)", min_value=30, max_value=200)

if st.button("Calculer l'IMC"):
    imc = poids / (taille ** 2)
    st.success(f"Votre IMC est de {imc:.2f}")
    if imc < 18.5:
        st.info("Vous êtes en sous-poids.")
    elif imc < 25:
        st.success("Votre IMC est normal.")
    elif imc < 30:
        st.warning("Surpoids.")
    else:
        st.error("Obésité.")