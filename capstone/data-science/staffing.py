import math
import pandas as pd

# my guesses (change these if you have better numbers)
minutes_per_incident = 10   # hands-on minutes an agent spends on one incident
busy_share = 0.70           # agents only spend 70% of an hour on incidents
growth = 0.20               # the "what if volume grows 20%" case
work_hours = 9              # 8am to 5pm

df = pd.read_csv("capstone/data-science/data/incidents.csv", parse_dates=["created_at"])

# keep only the last 4 weeks (28 days)
last_day = df["created_at"].dt.normalize().max()
recent = df[df["created_at"] >= last_day - pd.Timedelta(days=27)]

# average incidents per weekday
days_with_data = recent["created_at"].dt.date.nunique()
per_day = len(recent) / days_with_data

# busiest hour of the day, and what share of the day's incidents land in it
hour_counts = recent["created_at"].dt.hour.value_counts()
busiest_hour = hour_counts.idxmax()
peak_share = hour_counts.max() / len(recent)

# agents needed = incidents per hour x hours of work each / share of the hour spent on incidents
def agents_needed(incidents_per_hour):
    return incidents_per_hour * minutes_per_incident / 60 / busy_share

avg_hour = per_day / work_hours
peak_hour = per_day * peak_share

lines = [
    f"Incidents per weekday (last 4 weeks): {per_day:.0f}",
    f"Busiest hour: {busiest_hour}:00 ({peak_share * 100:.0f}% of the day)",
    f"Assumptions: {minutes_per_incident} min per incident, agents busy {busy_share * 100:.0f}% of the hour",
    "",
    f"Agents needed in an average hour: {agents_needed(avg_hour):.1f} -> {math.ceil(agents_needed(avg_hour))}",
    f"Agents needed in the busiest hour: {agents_needed(peak_hour):.1f} -> {math.ceil(agents_needed(peak_hour))}",
    f"With {growth * 100:.0f}% growth, average hour: {math.ceil(agents_needed(avg_hour * (1 + growth)))}",
    f"With {growth * 100:.0f}% growth, busiest hour: {math.ceil(agents_needed(peak_hour * (1 + growth)))}",
]

text = "\n".join(lines)
file = open("capstone/data-science/output/staffing.txt", "w")
file.write(text + "\n")
file.close()
print(text)
