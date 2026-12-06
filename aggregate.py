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


# ── Q2: How does revenue change month by month? ───────────────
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