import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
dataset_path = os.path.join(BASE_DIR, "..", "dataset", "Training.csv")

df = pd.read_csv(dataset_path)

# All columns except the last one (prognosis)
symptoms = list(df.columns[:-1])

print("\nTotal Symptoms:", len(symptoms))
print("-" * 50)

for symptom in symptoms:
    print(symptom)