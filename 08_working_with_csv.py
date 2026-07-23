## 08 - Working with files - reading a CSV

import csv

# ---------------------------
# 8.1 Read and print the rows
# ---------------------------
with open("sample_data.csv", newline="") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)


# ---------------------------
# 8.2 Read as dictionaries
# ---------------------------
with open("sample_data.csv", newline="") as file:
    reader = csv.DictReader(file)
    people = list(reader)   # keep the rows so 8.3 can reuse them

    for row in people:
        print(f"{row['name']} is a {row['age']}-year-old {row['role']} from {row['city']}")


# ---------------------------
# 8.3 Answer a question about the data
# ---------------------------
# a) How many people are Engineers?
engineer_count = sum(1 for row in people if row["role"] == "Engineer")
print(f"Number of Engineers: {engineer_count}")

# b) What is the average age of everyone in the file?
ages = [int(row["age"]) for row in people]
average_age = sum(ages) / len(ages)
print(f"Average age: {average_age:.2f}")


# ---------------------------
# 8.4 (Stretch) Using Pandas
# ---------------------------
import pandas as pd

df = pd.read_csv("sample_data.csv")
print(df.head())          # first few rows
print(df["age"].mean())   # average age in one call

# Comparison:
# The pandas version reads the whole file, previews it, and computes the
# average age in just 3 lines - no manual loops, no manual int() conversion,
# and no manual counting. csv/DictReader needs explicit loops and type
# conversion to get the same answers that pandas gives with df["age"].mean().
