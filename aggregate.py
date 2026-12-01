#Exercise 1

import matplotlib
matplotlib.use("Agg")

import pandas as pd
import matplotlib.pyplot as plt

import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")

# Exercise 1: Revenue by region
# Which region generates the most revenue?

region_revenue = df.groupby("region")["revenue"].sum().reset_index()

region_revenue = region_revenue.sort_values("revenue", ascending=False)

plt.figure(figsize=(8, 5))
plt.bar(region_revenue["region"], region_revenue["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

print(region_revenue)
# The South region generated the highest total revenue at $605,454.95.

#Exercise 2: Monthly Revenue Trend

df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

monthly = df.groupby("month")["revenue"].sum()
monthly = monthly.reindex(range(1, 13), fill_value=0)

plt.figure(figsize=(10, 6))
plt.plot(monthly.index, monthly.values, marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.close()

peak_month = monthly.idxmax()
average = monthly.mean()
percent_above = (monthly.max() - average) / average * 100

print("Peak month:", peak_month)
print("Percentage above average:", round(percent_above, 2))

# December had the highest revenue, which was 26.48% above the monthly average.

# Exercise 3: Order Size Distribution

plt.figure(figsize=(10, 6))
sns.histplot(data=df, x="revenue", bins=20, color="skyblue")
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()

print("Mean order size:", round(df["revenue"].mean(), 2))
print("Median order size:", round(df["revenue"].median(), 2))

# The distribution is right-skewed because the mean of $409.32 is higher than the median of $144.99, making the median a better representation of a typical order size.

# Exercise 4: Your own Buisness Question
# Question: Which region has the highest average order value?
# A bar chart makes it easy to compare average order values across regions.

avg_order = df.groupby("region")["revenue"].mean()
avg_order = avg_order.sort_values(ascending=False)

plt.figure(figsize=(10, 6))
plt.bar(avg_order.index, avg_order.values, color="teal")
plt.title("Average Order Value by Region")
plt.xlabel("Region")
plt.ylabel("Average Order Value ($)")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

print("Average order value by region:")
print(avg_order.round(2))

# The North region had the highest average order value at $454.00.

# Exercise 5
# The Seaborn histogram has less prominent bar outlines
# compared to the original Matplotlib histogram.

# Exercise 6: Multiple Aggregations

summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "count")
)

summary["average_order_value"] = (
    summary["total_revenue"] / summary["order_count"]
)

print(summary.round(2))

print("Region with most orders:", summary["order_count"].idxmax())

print("Region with highest average order value:",
      summary["average_order_value"].idxmax())

# The South region had the most orders, while the North
# region had the highest average order value of $454.00.

# Reflection

# 1. I think someone who has never seen the dataset could
# understand the main findings because each chart has
# a clear title and labeled axes.

# 2. The South region generated the highest revenue at
# $605,454.95. December had the highest monthly revenue,
# which was 26.48% above average. The mean order size was
# $409.32 compared to the median of $144.99.

# 3. The most difficult part of this lab was getting the
# Python libraries to work correctly. Once I fixed the
# error, creating and saving the charts became easier.