# ===============================================
# Employee Data Cleaning & Preprocessing Project
# ===============================================

# Step 1: Import Libraries

import pandas as pd
import numpy as np

# Step 2: Load Dataset

df = pd.read_csv("data/Employee_120_Records.csv")

print("=" * 60)
print("EMPLOYEE DATASET")
print("=" * 60)

# Step 3: Display First 5 Rows

print("\nFirst 5 Records\n")
print(df.head())

# Step 4: Display Last 5 Rows

print("\nLast 5 Records\n")
print(df.tail())

# Step 5: Dataset Shape

print("\nDataset Shape")
print(df.shape)

# Step 6: Column Names

print("\nColumn Names")
print(df.columns)

# Step 7: Data Types

print("\nData Types")
print(df.dtypes)

# Step 8: Dataset Information

print("\nDataset Information")
df.info()

# Step 9: Statistical Summary

print("\nStatistical Summary")
print(df.describe())

# Missing Values
print(df.isnull().sum)

# Fill Missing Salary

df["Salary"] = df["Salary"].fillna(0)  

# Remove Duplicate Rows
print(df.duplicated().sum())
df = df.drop_duplicates()

# Rename Columns
df.rename(columns={
    "Emp_ID":"Employee_ID",
    "Joining_Date":"JoiningDate"
}, inplace=True)

# Convert Data Types
df["Employee_ID"] = df["Employee_ID"].astype(str)
df["JoiningDate"] = pd.to_datetime(df["JoiningDate"], format="mixed")

# Replace Values
df["Department"] = df["Department"].replace("IT","Information Technology")

# Display Result
print(df.head())

# Save Cleaned Data
df.to_csv("output/Employee_Cleaned.csv", index=False)
