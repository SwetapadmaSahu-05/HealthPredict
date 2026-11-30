import os
import pickle
import pandas as pd


# ============================================
# Get current folder path
# ============================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# ============================================
# Load Trained Model
# ============================================

with open(os.path.join(BASE_DIR, "random_forest_model.pkl"), "rb") as file:
    model = pickle.load(file)

with open(os.path.join(BASE_DIR, "label_encoder.pkl"), "rb") as file:
    label_encoder = pickle.load(file)

with open(os.path.join(BASE_DIR, "feature_columns.pkl"), "rb") as file:
    feature_columns = pickle.load(file)


# ============================================
# Prediction Function
# ============================================

def predict_disease(selected_symptoms):

    # Create all symptom values as 0
    input_data = {symptom: 0 for symptom in feature_columns}

    # Set selected symptoms to 1
    for symptom in selected_symptoms:
        if symptom in input_data:
            input_data[symptom] = 1

    # Convert to DataFrame
    input_df = pd.DataFrame([input_data])

    # Predict
    prediction = model.predict(input_df)[0]

    # Convert number back to disease name
    disease = label_encoder.inverse_transform([prediction])[0]

    return disease