import streamlit as st
import pandas as pd
import numpy as np
import pickle
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Cancer Predictor", layout="wide")

# Load model
model = pickle.load(open("../models/model.pkl", "rb"))

# Load data
data = pd.read_csv("../data/data.csv")
data = data.drop(columns=['id','Unnamed: 32'], errors='ignore')
data['diagnosis'] = data['diagnosis'].map({'M':0, 'B':1})

# Sidebar
st.sidebar.title("Menu")
page = st.sidebar.radio("Go to", ["Home", "Analysis", "Prediction"])

# HOME
if page == "Home":
    st.title("🧬 Breast Cancer Prediction System")
    st.write("AI-powered healthcare prediction using Machine Learning")

# ANALYSIS
elif page == "Analysis":
    st.title("📊 Data Analysis")

    col1, col2 = st.columns(2)

    # Count plot
    with col1:
        fig, ax = plt.subplots()
        sns.countplot(x=data['diagnosis'], ax=ax)
        st.pyplot(fig)

    # Heatmap
    with col2:
        fig, ax = plt.subplots(figsize=(8,6))
        sns.heatmap(data.corr(), cmap='coolwarm', ax=ax)
        st.pyplot(fig)

# PREDICTION
elif page == "Prediction":
    st.title("🔬 Predict Cancer")

    features = data.drop('diagnosis', axis=1).columns

    inputs = []

    col1, col2 = st.columns(2)

    for i, feature in enumerate(features):
        if i % 2 == 0:
            val = col1.number_input(feature, value=0.0)
        else:
            val = col2.number_input(feature, value=0.0)
        inputs.append(val)

    if st.button("Predict"):
        result = model.predict([inputs])

        if result[0] == 0:
            st.error("⚠️ Malignant (Cancer Detected)")
        else:
            st.success("✅ Benign (No Cancer)")