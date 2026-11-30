import pandas as pd

training_data = pd.read_csv("dataset/Training.csv")

diseases = training_data["prognosis"].dropna().unique()

print("Disease Names:")
print("-------------------------")

for disease in diseases:
    print(disease)

print("-------------------------")
print("Total diseases:", len(diseases))