#reflection questions
#One: I think someone who has never seen this dataset could
# understand the main findings of my charts within 10 seconds.
# I used clear titles, axis labels, and appropriate chart types.
# One improvement I could make would be adding dollar amounts
# above the bars so the audience can see the exact values.

# The South region generated $605,454.95 in total revenue,
# which was approximately 28.61% above the regional average.
# December generated $199,684.11 in revenue, which was
# 26.48% above the average monthly revenue.


# The most difficult part of this lab was debugging my code.
# I experienced errors with file paths, column names, and
# importing Seaborn. After fixing these errors, I became
# more comfortable using Pandas to group data and create
# charts. This lab helped me better understand how to
# turn business data into meaningful visualizations.

#exercise 1

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

print(df.groupby("region")["revenue"].sum())

df["month"] = df["order_date"].dt.month

print(df.info())

by_region = df.groupby("region").agg({"revenue": "sum" , "order_id": "count"}).reset_index()

print(by_region.sort_values("revenue", ascending=False))


by_region = (df.groupby("region")["revenue"].sum().reset_index()
             .sort_values("revenue", ascending=False))

print(by_region)

import matplotlib.pyplot as plt

plt.figure(figsize=(10, 5))
sns.barplot(data=by_region, x="region", y="revenue", color="#FFB3F9")
plt.title('total revenue by region')
plt.xlabel("Region")
plt.ylabel('revenue ($)')
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.show()

# Exercise 2

# Exercise 2: Monthly Revenue Trend
# Which month generates the most revenue?

df["order_date"] = pd.to_datetime(df["order_date"])

df["month"] = df["order_date"].dt.month

by_month = df.groupby("month")["revenue"].sum().reset_index()

print(by_month)

plt.figure(figsize=(10, 5))
plt.plot(by_month["month"], by_month["revenue"],
         color="#8FE3FF", marker="o")

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.show()

peak = by_month.loc[by_month["revenue"].idxmax()]
average = by_month["revenue"].mean()

percent_above = ((peak["revenue"] - average) / average) * 100

print("Peak month:", int(peak["month"]))
print("Percentage above average:", round(percent_above, 2))

# Exercise 3 

plt.figure(figsize=(10, 5))
plt.hist(df["revenue"], bins=20, color="#FFD8B3",
         edgecolor="black")

plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.show()

print("Mean order size:", round(df["revenue"].mean(), 2))
print("Median order size:", round(df["revenue"].median(), 2))

# Exercise 4
# i choose to make a bar chart

by_category = df.groupby("product_category")["revenue"].sum().reset_index()

by_category = by_category.sort_values("revenue", ascending=False)

print(by_category)

plt.figure(figsize=(10, 5))
plt.bar(by_category["product_category"],
        by_category["revenue"], color="#B3C6FF")

plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.show()

# exercise 5

import seaborn as sns

# Exercise 6 

region_summary = df.groupby("region").agg({
    "revenue": "sum",
    "order_id": "count"
}).reset_index()

region_summary["aov"] = (
    region_summary["revenue"] / region_summary["order_id"]
)

print(region_summary)

print("Region with most orders:")
print(region_summary.sort_values("order_id", ascending=False))

print("Region with highest average order value:")
print(region_summary.sort_values("aov", ascending=False))

# Exercise 7




