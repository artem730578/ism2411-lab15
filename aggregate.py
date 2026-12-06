# Reflection
# 1. Yes, all four charts have a clear title and labeled axes, so the key
#    finding is visible in 10 seconds. The Q3 histogram is the hardest to read
#    because of the long right tail; adding the median as a line would help.
#
# 2. Findings as numbers with context:
#    - Q1: South drove $605,454.95 in revenue, about 32% of the total and
#      almost double the East ($308,161.67).
#    - Q2: December brought $199,684.11, which is 26.5% above the monthly
#      average of $157,883.43.
#    - Q3: The median order is $144.99 while the mean is $409.32, so the
#      distribution is right-skewed and the median is the better "typical" order.
#
# 3. The hardest part was choosing the right chart type and making sure
#    savefig runs before the chart is closed. For the capstone I will start
#    with the question first and then pick the chart that answers it.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

# Q1: Which region brings in the most revenue? 
print("-- Exercise 1 --")
q1 = df.groupby("region")["revenue"].sum().reset_index()
q1 = q1.sort_values("revenue", ascending=False)
print(q1)

plt.figure(figsize=(8, 5))
plt.bar(q1["region"], q1["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150, bbox_inches="tight")
plt.close()
# Finding: South is the top region with $605,454.95 in revenue,
# about 32% of total revenue, almost double the East ($308,161.67).


# Q2: How does revenue change month by month?
print("-- Exercise 2 --")
df["month"] = df["order_date"].dt.month
q2 = df.groupby("month")["revenue"].sum().reset_index()
print(q2)

peak = q2.loc[q2["revenue"].idxmax()]
avg = q2["revenue"].mean()
pct_above = (peak["revenue"] - avg) / avg * 100
print("Peak month:", int(peak["month"]), "Revenue:", round(peak["revenue"], 2))
print("Average month:", round(avg, 2))
print("Percent above average:", round(pct_above, 1))

plt.figure(figsize=(9, 5))
plt.plot(q2["month"], q2["revenue"], marker="o", color="steelblue")
plt.xticks(range(1, 13))
plt.title("Monthly Revenue Trend")
plt.xlabel("Month (1 = January, 12 = December)")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150, bbox_inches="tight")
plt.close()
# Finding: December is the peak month with $199,684.11 in revenue,
# 26.5% above the monthly average of $157,883.43.


# Q3: What does the typical order size look like?
print("-- Exercise 3 --")
print("Median order:", round(df["revenue"].median(), 2))
print("Mean order:", round(df["revenue"].mean(), 2))

plt.figure(figsize=(9, 5))
plt.hist(df["revenue"], bins=20, color="steelblue", edgecolor="white")
plt.title("Distribution of Order Revenue")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150, bbox_inches="tight")
plt.close()
# Finding: the distribution is right-skewed. The median order is $144.99
# but the mean is $409.32, because a few very large orders pull the mean up.
# A business analyst should use the median to describe a typical order.

# Q4: Which product category brings in the most revenue?
# A horizontal bar chart is the best choice here: it compares one number
# across several categories, and long category names stay readable.
print("-- Exercise 4 --")
q4 = df.groupby("product_category")["revenue"].sum().sort_values()
print(q4)

plt.figure(figsize=(9, 5))
plt.barh(q4.index, q4.values, color="steelblue")
plt.title("Total Revenue by Product Category")
plt.xlabel("Total Revenue ($)")
plt.ylabel("Product Category")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150, bbox_inches="tight")
plt.close()
# Finding: Electronics is the top category with $622,376.87 in revenue,
# about 32% of category revenue and 5 times more than Paper ($123,157.69).



# ── Q5: Seaborn version of the Q1 chart ───────────────────────
print("-- Exercise 5 --")
plt.figure(figsize=(8, 5))
sns.barplot(data=q1, x="region", y="revenue", color="steelblue")
plt.title("Total Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region_seaborn.png", dpi=150, bbox_inches="tight")
plt.close()
# Difference: seaborn takes the DataFrame and column names directly
# (data=q1, x="region", y="revenue"), so I do not pass two separate lists.
# The chart looks almost the same, but the code is shorter and easier to read.

# ── Q6: Total revenue and order count per region ──────────────
print("-- Exercise 6 --")
q6 = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "count"),
)
q6["avg_order_value"] = (q6["total_revenue"] / q6["order_count"]).round(2)
print(q6)
# Answer: South has the most orders (1,465), which is why it leads in total
# revenue. North has the highest average order value ($454.00), so North
# customers place fewer but bigger orders than customers in other regions.

