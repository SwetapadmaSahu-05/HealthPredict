import pandas as pd

training_data = pd.read_csv("dataset/Training.csv")
testing_data = pd.read_csv("dataset/Testing.csv")

print("Training Dataset:")
print(training_data.head())

print("\nTraining Shape:")
print(training_data.shape)

print("\nTraining Columns:")
print(training_data.columns)

print("\nTesting Dataset:")
print(testing_data.head())

print("\nTesting Shape:")
print(testing_data.shape)

print("\nTesting Columns:")
print(testing_data.columns)