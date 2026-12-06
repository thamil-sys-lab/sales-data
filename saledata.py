# SALES DATA ANALYSIS
# Developed by Thamilarasi

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import glob

# Load CSV files
files = glob.glob("*.csv")

data_list = []

for file in files:
    df = pd.read_csv(file)
    data_list.append(df)

data = pd.concat(data_list, ignore_index=True)

print("Sales Dataset Loaded Successfully!")
print("\nFirst 5 Records:")
print(data.head())

# Clean the data
print("\nMissing Values:")
print(data.isnull().sum())

data = data.dropna()

# Convert date column
data["Date"] = pd.to_datetime(data["Date"])

# Calculate total sales
data["Total Sales"] = data["Quantity"] * data["Price"]

print("\nTotal Sales:", data["Total Sales"].sum())

# Monthly Sales Analysis
data["Month"] = data["Date"].dt.month_name()

monthly_sales = data.groupby("Month")["Total Sales"].sum()

print("\nMonthly Sales:")
print(monthly_sales)

# Top Selling Products
product_sales = data.groupby("Product")["Quantity"].sum()

top_products = product_sales.sort_values(ascending=False)

print("\nTop Selling Products:")
print(top_products.head(5))

# Sales by City
city_sales = data.groupby("City")["Total Sales"].sum()

print("\nSales by City:")
print(city_sales.sort_values(ascending=False))

# Best Performing City
best_city = city_sales.idxmax()

print("\nBest Performing City:", best_city)

# Total Revenue
total_revenue = data["Total Sales"].sum()

print("\nTotal Revenue:", total_revenue)

# Chart 1: Monthly Sales
plt.figure(figsize=(10, 5))
monthly_sales.plot(kind="bar")
plt.title("Monthly Sales Analysis")
plt.xlabel("Month")
plt.ylabel("Sales Amount")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Chart 2: Top 5 Products
plt.figure(figsize=(10, 5))
top_products.head(5).plot(kind="bar")
plt.title("Top 5 Selling Products")
plt.xlabel("Product")
plt.ylabel("Quantity Sold")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Chart 3: Sales by City
plt.figure(figsize=(10, 5))
city_sales.plot(kind="bar")
plt.title("Sales by City")
plt.xlabel("City")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Final Business Insights
print("\nSALES BUSINESS REPORT")

print("Total Revenue:", total_revenue)
print("Best Performing City:", best_city)
print("Best Selling Product:", top_products.idxmax())

print("\nSales Analysis Completed Successfully!")
