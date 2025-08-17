"""
pandas_basics.py
Week 1 - Pandas Practice
"""

import pandas as pd

# TODO: Load Titanic dataset
file_path = "week1/data/titanic.csv"
df = pd.read_csv(file_path)

print("First 10 rows:")
print(df.head(10))

print("\nDataset Info:")
print(df.info())

print("\nSurvival Count:")
print(df["Survived"].value_counts())

print("\nSurvival by Gender:")
print(df.groupby("Sex")["Survived"].mean())
