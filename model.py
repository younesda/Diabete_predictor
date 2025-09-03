from xgboost import XGBClassifier
import streamlit as st

@st.cache_resource
def train_model(X_train, Y_train):
    clf = XGBClassifier(
        objective='binary:logistic',
        eval_metric='logloss',
        use_label_encoder=False,
        n_estimators=100,
        max_depth=3,
        learning_rate=0.1,
        random_state=42
    )
    clf.fit(X_train, Y_train)
    return clf

def predict(classifier, scaler, input_data):
    input_scaled = scaler.transform(input_data)
    prediction = classifier.predict(input_scaled)
    proba = classifier.predict_proba(input_scaled)[0][prediction[0]]
    return prediction[0], proba
