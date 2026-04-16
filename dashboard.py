import streamlit as st
import pandas as pd
import plotly.express as px
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
import xgboost as xgb
from sklearn.metrics import accuracy_score

# ------------------ PAGE CONFIG ------------------
st.set_page_config(page_title="Malicious URL Detector", layout="wide")

st.title("🛡️ Malicious URL Detector Dashboard")
st.markdown("### 🔍 AI-based system to detect malicious URLs using Machine Learning models")

# ------------------ LOAD DATA ------------------
df = pd.read_csv("malicious_phish.csv")
df = df.sample(n=5000, random_state=42)
# Convert labels
df['label'] = df['type'].apply(lambda x: 0 if x == 'benign' else 1)

# ------------------ FEATURE EXTRACTION ------------------
def extract_features(url):
    return [
        len(url),
        url.count('.'),
        url.count('-'),
        url.count('@'),
        url.count('?'),
        url.count('='),
        sum(c.isdigit() for c in url),
        1 if "login" in url else 0,
        1 if "secure" in url else 0
    ]

# Prepare dataset
X = df['url'].apply(extract_features).tolist()
y = df['label']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# ------------------ TABS ------------------
tabs = st.tabs(["📊 Dashboard", "🤖 ML Models", "⚖️ Comparison", "🔮 Predictor"])

# ------------------ DASHBOARD ------------------
with tabs[0]:
    st.subheader("Dataset Overview")

    counts = df['type'].value_counts()
    fig = px.pie(values=counts.values, names=counts.index, title="URL Type Distribution")
    st.plotly_chart(fig)

# ------------------ ML MODELS ------------------
with tabs[1]:
    st.subheader("Train Models")

    st.write("ML tab loaded ✅")

    try:
        models = {
            "Random Forest": RandomForestClassifier(),
            "SVM": SVC(probability=True)
        }

        results = {}

        for name, model in models.items():
            model.fit(X_train, y_train)
            pred = model.predict(X_test)
            acc = accuracy_score(y_test, pred)
            results[name] = acc

        res_df = pd.DataFrame(list(results.items()), columns=["Model", "Accuracy"])

        st.dataframe(res_df)

        best_model = res_df.loc[res_df['Accuracy'].idxmax()]
        st.success(f"Best Model: {best_model['Model']} ({best_model['Accuracy']*100:.2f}%)")

    except Exception as e:
        st.error(f"Error: {e}")

# ------------------ COMPARISON ------------------
with tabs[2]:
    st.subheader("Model Comparison")

    try:
        models = {
            "Random Forest": RandomForestClassifier(),
            "SVM": SVC(probability=True)
        }

        results = {}

        for name, model in models.items():
            model.fit(X_train, y_train)
            pred = model.predict(X_test)
            acc = accuracy_score(y_test, pred)
            results[name] = acc

        res_df = pd.DataFrame(list(results.items()), columns=["Model", "Accuracy"])

        fig = px.bar(res_df, x="Model", y="Accuracy", color="Model")
        st.plotly_chart(fig)

    except Exception as e:
        st.error(f"Error: {e}")

# ------------------ PREDICTOR ------------------
import time

with tabs[3]:
    st.subheader("🔍 URL Checker")

    url = st.text_input("Enter URL")

    if st.button("Check URL"):

        if url:
            with st.spinner("Analyzing URL..."):
                time.sleep(1)

                features = [extract_features(url)]

                model = RandomForestClassifier()
                model.fit(X_train, y_train)

                prediction = model.predict(features)[0]
                confidence = model.predict_proba(features)[0][prediction]
                model_used = "Random Forest"
                st.success(f"Prediction by: {model_used}")

            if prediction == 1:
                st.error(f"⚠️ Malicious URL ({confidence*100:.2f}%)")
                st.write("### 🚨 Reasons:")
                st.write("- Contains suspicious keywords")
                st.write("- Unusual URL structure")
                st.write("- High number of special characters")
            else:
                st.success(f"✅ Safe URL ({confidence*100:.2f}%)")
        else:
            st.warning("Please enter a URL")
        if "history" not in st.session_state:
            st.session_state.history = []

            st.session_state.history.append({
            "url": url_input,
            "result": "Malicious" if prediction == 1 else "Benign"
})

            st.subheader("📜 Scan History")
            st.table(st.session_state.history)
