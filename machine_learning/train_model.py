import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib


training_data = pd.read_csv(
    "dataset/Training.csv"
)

testing_data = pd.read_csv(
    "dataset/Testing.csv"
)


training_data = training_data.loc[
    :,
    ~training_data.columns.str.contains("^Unnamed")
]


testing_data = testing_data.loc[
    :,
    ~testing_data.columns.str.contains("^Unnamed")
]


X_train = training_data.drop(
    "prognosis",
    axis=1
)

y_train = training_data["prognosis"]


X_test = testing_data.drop(
    "prognosis",
    axis=1
)

y_test = testing_data["prognosis"]


X_test = X_test[
    X_train.columns
]


model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)


model.fit(
    X_train,
    y_train
)


print(
    "Model training completed."
)


y_pred = model.predict(
    X_test
)


accuracy = accuracy_score(
    y_test,
    y_pred
)


print(
    "\nModel Accuracy:",
    accuracy
)


print(
    "Accuracy Percentage:",
    accuracy * 100
)


print(
    "\nClassification Report:"
)


print(
    classification_report(
        y_test,
        y_pred
    )
)


print(
    "\nConfusion Matrix:"
)


print(
    confusion_matrix(
        y_test,
        y_pred
    )
)


joblib.dump(
    model,
    "disease_model.pkl"
)


joblib.dump(
    list(X_train.columns),
    "symptom_columns.pkl"
)


print(
    "\nModel saved successfully!"
)