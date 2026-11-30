import pandas as pd

from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import GaussianNB

from sklearn.metrics import accuracy_score


# ==============================
# LOAD DATA
# ==============================

training_data = pd.read_csv("dataset/Training.csv")
testing_data = pd.read_csv("dataset/Testing.csv")


# Remove unwanted columns
training_data = training_data.loc[
    :, ~training_data.columns.str.contains("^Unnamed")
]

testing_data = testing_data.loc[
    :, ~testing_data.columns.str.contains("^Unnamed")
]


# ==============================
# SPLIT FEATURES AND TARGET
# ==============================

X_train = training_data.drop("prognosis", axis=1)
y_train = training_data["prognosis"]

X_test = testing_data.drop("prognosis", axis=1)
y_test = testing_data["prognosis"]


# Make sure test columns match training columns
X_test = X_test[X_train.columns]


# ==============================
# DEFINE MODELS
# ==============================

models = {

    "Random Forest":
        RandomForestClassifier(
            n_estimators=100,
            random_state=42
        ),

    "Decision Tree":
        DecisionTreeClassifier(
            random_state=42
        ),

    "KNN":
        KNeighborsClassifier(
            n_neighbors=5
        ),

    "SVM":
        SVC(
            kernel="linear",
            random_state=42
        ),

    "Logistic Regression":
        LogisticRegression(
            max_iter=2000,
            random_state=42
        ),

    "Naive Bayes":
        GaussianNB(),

    "Gradient Boosting":
        GradientBoostingClassifier(
            random_state=42
        )
}


# ==============================
# TRAIN AND TEST MODELS
# ==============================

results = []

for name, model in models.items():

    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)

    results.append({
        "Model": name,
        "Accuracy": accuracy * 100
    })


# ==============================
# DISPLAY RESULTS
# ==============================

results_df = pd.DataFrame(results)

results_df = results_df.sort_values(
    by="Accuracy",
    ascending=False
)

print("\n==============================")
print("MODEL ACCURACY COMPARISON")
print("==============================\n")

for index, row in results_df.iterrows():

    print(
        f"{row['Model']}: "
        f"{row['Accuracy']:.2f}%"
    )

print("\n==============================")
print("BEST MODEL")
print("==============================")

best_model = results_df.iloc[0]

print(
    f"{best_model['Model']} "
    f"with {best_model['Accuracy']:.2f}% accuracy"
)