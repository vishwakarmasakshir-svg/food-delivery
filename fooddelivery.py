
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# --------------------------------
# CREATE DATASET
# --------------------------------

np.random.seed(42)

n = 1000

cities = ["Mumbai", "Pune", "Delhi", "Bengaluru", "Chennai"]
restaurants = ["Spice Hub", "Pizza Point", "Food Palace",
               "South Meals", "Burger House"]
categories = ["Indian", "Chinese", "Italian",
              "South Indian", "Fast Food"]
payment_methods = ["UPI", "Cash", "Credit Card", "Debit Card"]
statuses = ["Delivered", "Cancelled"]

df = pd.DataFrame({
    "Order_ID": range(1001, 1001 + n),
    "Customer_ID": np.random.randint(1, 301, n),
    "Restaurant": np.random.choice(restaurants, n),
    "City": np.random.choice(cities, n),
    "Food_Category": np.random.choice(categories, n),
    "Order_Date": pd.to_datetime(
        np.random.choice(
            pd.date_range("2026-01-01", "2026-11-30"), n
        )
    ),
    "Amount": np.random.randint(100, 1501, n),
    "Delivery_Time_Min": np.random.randint(15, 91, n),
    "Rating": np.random.randint(1, 6, n),
    "Payment_Method": np.random.choice(payment_methods, n),
    "Order_Status": np.random.choice(
        statuses, n, p=[0.9, 0.1]
    )
})

# --------------------------------
#  SAVE DATASET
# --------------------------------

os.makedirs("output", exist_ok=True)

df.to_csv("food_delivery.csv", index=False)

print("\nDATASET CREATED SUCCESSFULLY")
print(df.head())

# --------------------------------
# DATA CLEANING
# --------------------------------

print("\nMISSING VALUES:")
print(df.isnull().sum())

df = df.drop_duplicates()

df = df.dropna()

print("\nDATA CLEANING COMPLETED")

# --------------------------------
#  BASIC ANALYSIS
# --------------------------------

total_orders = len(df)

total_sales = df.loc[
    df["Order_Status"] == "Delivered", "Amount"
].sum()

average_rating = df["Rating"].mean()

average_delivery = df.loc[
    df["Order_Status"] == "Delivered",
    "Delivery_Time_Min"
].mean()

print("\n----- BUSINESS ANALYSIS -----")
print("Total Orders:", total_orders)
print("Total Sales: Rs.", total_sales)
print("Average Rating:", round(average_rating, 2))
print("Average Delivery Time:",
      round(average_delivery, 2), "minutes")

# --------------------------------
#  CITY-WISE SALES
# --------------------------------

city_sales = (
    df[df["Order_Status"] == "Delivered"]
    .groupby("City")["Amount"]
    .sum()
    .sort_values(ascending=False)
)

print("\nCITY-WISE SALES:")
print(city_sales)

# --------------------------------
#  RESTAURANT-WISE ORDERS
# --------------------------------

restaurant_orders = (
    df[df["Order_Status"] == "Delivered"]
    .groupby("Restaurant")["Order_ID"]
    .count()
    .sort_values(ascending=False)
)

print("\nRESTAURANT-WISE ORDERS:")
print(restaurant_orders)

# --------------------------------
#  MONTHLY SALES
# --------------------------------

delivered = df[df["Order_Status"] == "Delivered"].copy()

delivered["Month"] = delivered["Order_Date"].dt.to_period("M")

monthly_sales = delivered.groupby("Month")["Amount"].sum()

print("\nMONTHLY SALES:")
print(monthly_sales)

# --------------------------------
#  FOOD CATEGORY ANALYSIS
# --------------------------------

category_orders = (
    delivered.groupby("Food_Category")["Order_ID"]
    .count()
    .sort_values(ascending=False)
)

print("\nFOOD CATEGORY ORDERS:")
print(category_orders)

# --------------------------------
#  PAYMENT METHOD ANALYSIS
# --------------------------------

payment_analysis = df["Payment_Method"].value_counts()

print("\nPAYMENT METHOD ANALYSIS:")
print(payment_analysis)

# --------------------------------
#  CUSTOMER RATING ANALYSIS
# --------------------------------

print("\nAVERAGE RATING BY CITY:")
print(df.groupby("City")["Rating"].mean().round(2))

# --------------------------------
#  CREATE CHARTS
# --------------------------------

sns.set_theme(style="whitegrid")

# Chart : City-wise sales
plt.figure(figsize=(9, 5))
city_sales.plot(kind="bar")
plt.title("City-Wise Food Delivery Sales")
plt.xlabel("City")
plt.ylabel("Sales (Rs.)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("output/city_sales.png")
plt.show()

# Chart : Restaurant orders
plt.figure(figsize=(9, 5))
restaurant_orders.plot(kind="bar", color="orange")
plt.title("Restaurant-Wise Orders")
plt.xlabel("Restaurant")
plt.ylabel("Total Orders")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("output/restaurant_orders.png")
plt.show()

# Chart : Monthly sales
plt.figure(figsize=(10, 5))
monthly_sales.astype(float).plot(
    kind="line", marker="o"
)
plt.title("Monthly Sales Analysis")
plt.xlabel("Month")
plt.ylabel("Sales (Rs.)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("output/monthly_sales.png")
plt.show()

# Chart : Food category
plt.figure(figsize=(8, 6))
category_orders.plot(
    kind="pie", autopct="%1.1f%%"
)
plt.title("Food Category Analysis")
plt.ylabel("")
plt.tight_layout()
plt.savefig("output/food_category.png")
plt.show()

# Chart : Payment method
plt.figure(figsize=(8, 5))
payment_analysis.plot(kind="bar", color="green")
plt.title("Payment Method Analysis")
plt.xlabel("Payment Method")
plt.ylabel("Number of Orders")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("output/payment_analysis.png")
plt.show()

# --------------------------------
#  SAVE ANALYSIS RESULTS
# --------------------------------

city_sales.to_csv("output/city_sales.csv")
monthly_sales.to_csv("output/monthly_sales.csv")

print("\n================================")
print("PROJECT COMPLETED SUCCESSFULLY")
print("================================")
print("Dataset: food_delivery.csv")
print("Charts saved inside output folder")
