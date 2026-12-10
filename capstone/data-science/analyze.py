import os
import pandas as pd

# read the fake data (parse_dates turns the date text into real dates)
df = pd.read_csv("capstone/data-science/data/incidents.csv", parse_dates=["created_at"])

# make sure the output folder exists
os.makedirs("capstone/data-science/output", exist_ok=True)

# ---- CSV 1: weekly incident volume ----
# give each incident the Monday of its week, then count incidents per week
df["week_start"] = df["created_at"].dt.to_period("W").dt.start_time.dt.date
weekly = df.groupby("week_start").size().reset_index(name="incidents")
weekly.to_csv("capstone/data-science/output/weekly_volume.csv", index=False)
print(weekly)

# ---- CSV 2: time to resolve per category (closed incidents only) ----
closed = df[df["status"] == "closed"]
resolve = closed.groupby("category")["resolution_hours"].agg(
    median_hours="median",
    p90_hours=lambda x: x.quantile(0.9),
).round(1).reset_index()
resolve.to_csv("capstone/data-science/output/resolution_by_category.csv", index=False)
print(resolve)

# ---- CSV 3: incident count per category, highest first ----
counts = df.groupby("category").size().reset_index(name="incidents")
counts = counts.sort_values("incidents", ascending=False)
counts.to_csv("capstone/data-science/output/incidents_by_category.csv", index=False)
print(counts)

# ---- CHARTS ----
import matplotlib
matplotlib.use("Agg")   # lets charts save to a file with no screen
import matplotlib.pyplot as plt

# Chart 1: weekly volume (skip the first week, it only has one day)
full_weeks = weekly.iloc[1:]
plt.figure(figsize=(9, 5))
plt.plot(full_weeks["week_start"].astype(str), full_weeks["incidents"], marker="o")
plt.title("Incidents per Week")
plt.xlabel("Week starting (Monday)")
plt.ylabel("Number of incidents")
plt.xticks(rotation=60)
plt.tight_layout()
plt.savefig("capstone/data-science/output/chart_weekly_volume.png")
plt.close()

# Chart 2: how long incidents take to resolve (closed ones, up to 48 hours)
plt.figure(figsize=(9, 5))
plt.hist(closed["resolution_hours"], bins=48, range=(0, 48))
plt.title("Time to Resolve (closed incidents, up to 48 hours)")
plt.xlabel("Hours to resolve")
plt.ylabel("Number of incidents")
plt.tight_layout()
plt.savefig("capstone/data-science/output/chart_resolution_time.png")
plt.close()

# Chart 3: busiest categories
plt.figure(figsize=(9, 5))
plt.bar(counts["category"], counts["incidents"])
plt.title("Incidents by Category")
plt.xlabel("Category")
plt.ylabel("Number of incidents")
plt.tight_layout()
plt.savefig("capstone/data-science/output/chart_busiest_categories.png")
plt.close()

print("Saved 3 charts")

# ---- STATS CHECK: is weekly volume really growing? ----
from scipy import stats

x = list(range(len(full_weeks)))   # week 0, 1, 2, ...
result = stats.linregress(x, full_weeks["incidents"])

text = (
    f"Trend slope: {result.slope:.1f} more incidents each week\n"
    f"p-value: {result.pvalue:.4g}\n"
    "Plain English: Weekly incidents are growing by about "
    f"{result.slope:.0f} per week, and a p-value this small means this is very "
    "unlikely to be chance. It does not tell us why volume is growing."
)
with open("capstone/data-science/output/stats.txt", "w") as f:
    f.write(text + "\n")
print(text)
