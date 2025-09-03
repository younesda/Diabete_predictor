import pandas as pd
from sklearn.preprocessing import StandardScaler
import streamlit as st

@st.cache_data
def load_data(csv_path="diabetes.csv"):
    df = pd.read_csv(csv_path)
    for col in ['BloodPressure', 'Glucose', 'BMI', 'Insulin', 'SkinThickness']:
        df[col] = df[col].replace(0, df[col].median())
    X = df.drop('Outcome', axis=1)
    Y = df['Outcome']
    return X, Y

@st.cache_resource
def get_scaler(X_train):
    scaler = StandardScaler()
    scaler.fit(X_train)  
    return scaler

def scale_data(scaler, X):
    return scaler.transform(X)
