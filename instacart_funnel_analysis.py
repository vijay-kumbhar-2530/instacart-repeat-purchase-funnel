"""
Instacart Repeat-Purchase Funnel Analysis

Business question:
    How many customers keep ordering, where do they stop coming back,
    and do customers who reorder quickly stay longer?

Data:
    Instacart Market Basket Analysis (Kaggle). Download orders.csv and
    put it in the same folder as this file.

How to run:
    pip install pandas matplotlib
    python instacart_funnel_analysis.py
"""

import pandas as pd
import matplotlib.pyplot as plt


# ---------------------------------------------------------------
# STEP 1: Load the data
# ---------------------------------------------------------------
orders = pd.read_csv("orders.csv")
print("Rows in file:", len(orders))
print(orders.head())


# ---------------------------------------------------------------
# STEP 2: Count how many orders each customer placed
# ---------------------------------------------------------------
# The highest order_number of a customer = their total number of orders
total_orders = orders.groupby("user_id")["order_number"].max()


# ---------------------------------------------------------------
# STEP 3: Build the funnel
# Every customer in this dataset has at least 4 orders,
# so the funnel starts at order 4.
# ---------------------------------------------------------------
milestones = [4, 5, 6, 8, 10, 15, 20, 30]

user_counts = []
for m in milestones:
    # Count customers who placed at least m orders
    how_many = (total_orders >= m).sum()
    user_counts.append(how_many)

funnel = pd.DataFrame({"milestone": milestones, "users": user_counts})

# Percent of the starting customers still ordering at each milestone
first_number = funnel["users"][0]
funnel["percent_left"] = (funnel["users"] / first_number * 100).round(1)

print("\n--- FUNNEL ---")
print(funnel)


# ---------------------------------------------------------------
# STEP 4: Draw the funnel chart
# ---------------------------------------------------------------
plt.figure(figsize=(8, 5))
plt.bar(funnel["milestone"].astype(str), funnel["users"], color="steelblue")
plt.title("How many customers reach each order number")
plt.xlabel("Order number")
plt.ylabel("Customers")
plt.tight_layout()
plt.savefig("funnel.png", dpi=150)
plt.show()


# ---------------------------------------------------------------
# STEP 5: Do customers who reorder quickly stay longer?
# ---------------------------------------------------------------
# Look only at each customer's 2nd order
second_orders = orders[orders["order_number"] == 2]

# Fast = 2nd order within 7 days of the 1st. Slow = after more than 7 days.
fast_users = second_orders[second_orders["days_since_prior_order"] <= 7]["user_id"]
slow_users = second_orders[second_orders["days_since_prior_order"] > 7]["user_id"]

# Of each group, what percent went on to place 10 or more orders?
fast_percent = (total_orders[fast_users] >= 10).mean() * 100
slow_percent = (total_orders[slow_users] >= 10).mean() * 100

print("\n--- FAST VS SLOW REORDER ---")
print("Fast reorder customers who reached 10 orders:", round(fast_percent, 1), "%")
print("Slow reorder customers who reached 10 orders:", round(slow_percent, 1), "%")

plt.figure(figsize=(6, 5))
plt.bar(["Fast (within 7 days)", "Slow (after 7 days)"],
        [fast_percent, slow_percent], color="steelblue")
plt.title("% of customers reaching 10 orders")
plt.ylabel("%")
plt.tight_layout()
plt.savefig("fast_vs_slow.png", dpi=150)
plt.show()


# ---------------------------------------------------------------
# STEP 6: Summary in plain words
# ---------------------------------------------------------------
print("\n--- SUMMARY ---")
print(f"{funnel['percent_left'].iloc[4]}% of customers who reached order 4 also reached order 10.")
print(f"Fast reorderers reached 10 orders {round(fast_percent, 1)}% of the time, "
      f"slow reorderers {round(slow_percent, 1)}%.")
