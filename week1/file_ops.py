"""
file_ops.py
Week 1 - File Handling
"""

import csv

# TODO: Read Titanic dataset
def read_csv(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        for i, row in enumerate(reader):
            print(row)
            if i >= 4:  # print first 5 rows
                break

if __name__ == "__main__":
    read_csv("week1/data/titanic.csv")
