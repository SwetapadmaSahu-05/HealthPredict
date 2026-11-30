import pandas as pd
from sklearn.preprocessing import LabelEncoder


def load_and_preprocess_data(file_path):
    """
    Load and preprocess the disease prediction dataset.
    """

    # Load dataset
    df = pd.read_csv(file_path)

    # Remove empty column if present
    if "Unnamed: 133" in df.columns:
        df.drop(columns=["Unnamed: 133"], inplace=True)

    # Separate features and target
    X = df.drop("prognosis", axis=1)
    y = df["prognosis"]

    # Encode disease names
    label_encoder = LabelEncoder()
    y_encoded = label_encoder.fit_transform(y)

    # Store feature names
    feature_columns = X.columns.tolist()

    return X, y_encoded, label_encoder, feature_columns