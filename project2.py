import pandas as pd

df = pd.read_excel("Cleaned_Dataset.xlsx")

print("===== DATASET OVERVIEW =====")
print(df.shape)

print("\n===== BASIC STATISTICS =====")
print(df.describe())

print("\n===== TOTAL SALES =====")
print(df["TotalPrice"].sum())

print("\n===== AVERAGE ORDER VALUE =====")
print(df["TotalPrice"].mean())

print("\n===== MEDIAN ORDER VALUE =====")
print(df["TotalPrice"].median())

print("\n===== MOST SOLD PRODUCTS =====")
print(df["Product"].value_counts().head())

print("\n===== PAYMENT METHODS =====")
print(df["PaymentMethod"].value_counts())

print("\n===== ORDER STATUS =====")
print(df["OrderStatus"].value_counts())