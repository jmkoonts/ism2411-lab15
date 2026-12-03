from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns 

# Exercise 1: Make sure chart directory exists
Path("charts").mkdir(parents=True, exist_ok=True)

#Load dataset
df = pd.read_csv("data/cleaned_sales.csv")

#Revenue by Region
region_revenue = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)

)

print(region_revenue)

fig, ax = plt.subplots(figsize=(8, 5))
ax.bar(region_revenue["region"], region_revenue["revenue"], color="#2a6f97")
ax.set_title("Total Revenue by Region")
ax.set_xlabel("Region")
ax.set_ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=300)
plt.close()

# Exercise 2: Revenue trend
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

monthly_revenue = (
    df.groupby("month")["revenue"]
    .sum()
    .reindex(range(1, 13), fill_value=0)
    .reset_index()
)

print("\nMonthly Revenue:")
print(monthly_revenue)

avg_monthly = monthly_revenue["revenue"].mean()
peak_row = monthly_revenue.loc[monthly_revenue["revenue"].idxmax()]
pct_above_avg = ((peak_row["revenue"] - avg_monthly) /avg_monthly) * 100

print(
    f"Peak Month: {int(peak_row['month'])} | Revenue: ${peak_row['revenue']:,.2f} | "
    f"Monthly Average: ${avg_monthly:,.2f} | {pct_above_avg:.1f}% above average"
)

fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(
    monthly_revenue["month"], 
    monthly_revenue["revenue"],
    marker = "o",
    linewidth = 2, 
    color = "#1f77b4"
)

ax.set_title("Monthly Revenue Trend")
ax.set_xlabel("Month")
ax.set_ylabel("Total Revenue ($)")
ax.set_xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_revenue_trend.png", dpi = 300)
plt.close()

#Exercise 3: Order Size Distribution
median_order = df["revenue"].median()
mean_order = df["revenue"].mean()

print(f"\nMedian order size: ${median_order:,.2f}")
print(f"\nMean order size: ${mean_order:,.2f}")

fig, ax = plt.subplots(figsize = (8, 5))
ax.hist(df["revenue"], bins = 20, color = "#4a7c59", edgecolor = "white")
ax.set_title("Order Size Distribution (Revenue per Order)")
ax.set_xlabel("Order Revenue ($)")
ax.set_ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi = 300)
plt.close()

print("Question: The revenue is skewed to the right because some large orders let the data trail a bit to the right of the mean.")

#Exercise 4: Your own business question
print("\nWhat days of the week generate the most revenue?")

days_order = [
    "Monday", 
    "Tuesday", 
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday", 
]

df["day_of_week"] = df["order_date"].dt.day_name()
dow_revenue = (
    df.groupby("day_of_week")["revenue"]
    .sum()
    .reindex(days_order, fill_value = 0)
    .reset_index()
)

print("\nTotal Revenue by Day of the Week:")
print(dow_revenue)

fig, ax = plt.subplots(figsize = (9, 5))
ax.bar(dow_revenue["day_of_week"], dow_revenue["revenue"], color = "#6a4c93")
ax.set_title("Total Revenue by Day of Week")
ax.set_xlabel("Day of Week")
ax.set_ylabel("Total Revenue ($)")
plt.xticks(rotation = 30, ha = "right")
plt.tight_layout()
plt.savefig("charts/q4_revenue_by_DOW.png", dpi = 300)
plt.close()

print("-------------")
print("Thursday generates the most revenue")

#Exercise 5: Replacing Chart
region_revenue = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending = False)
)

print(region_revenue)

fig, ax = plt.subplots(figsize = (8, 5))
sns.barplot(
    data = region_revenue,
    x = "region", 
    y = "revenue", 
    hue = "region", 
    palette = "Blues_d", 
    legend = False, 
    ax = ax
)

ax.set_title("Total Revenue by Region")
ax.set_xlabel("Region")
ax.set_ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_seaborn_revenue_by_region.png", dpi = 300)
plt.close()

#Explanation
print("-------------")
print("The only visual diference is the color grading of the bars is not one color it is at a gradient. Looks a little more appealing because of the variety and diferences in the bars")
print("-------------")

#Exercise 6: Multiple aggregations
region_summary = (
    df.groupby("region")
    .agg(
        total_revenue = ("revenue", "sum"), 
        order_count = ("revenue", "count"), 
    )
    .reset_index()
)

region_summary["avg_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)

print("\nRegion Summary (Total Revenue, Order Count, Average Order Value):")
print(region_summary.sort_values("total_revenue", ascending = False))

#Exercise 6 Written Answers ->>
print("-------------")
print("The South has the most orders: 1465 Orders")
print("Highest avg order value is the North: $453.99")
print("-------------")


