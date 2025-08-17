"""
eda_titanic.py
Week 1 - Mini Project: Titanic EDA
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
file_path = "week1/data/titanic.csv"
df = pd.read_csv(file_path)

# TODO: Data cleaning
print("Missing values:\n", df.isnull().sum())
df["Age"].fillna(df["Age"].mean(), inplace=True)

# TODO: Visualization - survival by gender
sns.countplot(x="Survived", hue="Sex", data=df)
plt.title("Survival Count by Gender")
plt.show()
