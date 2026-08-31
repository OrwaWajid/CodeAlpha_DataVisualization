import pandas as pd

df = pd.read_csv("covid_data.csv")

print(df.shape)
print(df.columns.tolist())
print(df.head())

df["Date"] = pd.to_datetime(df["Date"])
print(df["Date"].min(), df["Date"].max())
countries = ["US", "India", "Brazil", "Pakistan", "United Kingdom"]
subset = df[df["Country/Region"].isin(countries)]

import matplotlib.pyplot as plt
import seaborn as sns

plt.figure(figsize=(10,6))
sns.lineplot(data=subset, x="Date", y="Confirmed", hue="Country/Region")
plt.title("COVID-19 Confirmed Cases Over Time")
plt.xlabel("Date")
plt.ylabel("Confirmed Cases")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("confirmed_cases_trend.png")
plt.show()

latest_date = df["Date"].max()
latest = df[df["Date"] == latest_date]

top10 = latest.groupby("Country/Region")["Confirmed"].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,6))
sns.barplot(x=top10.values, y=top10.index)
plt.title(f"Top 10 Countries by Confirmed Cases (as of {latest_date.date()})")
plt.xlabel("Confirmed Cases")
plt.tight_layout()
plt.savefig("top10_countries.png")
plt.show()

region_totals = latest.groupby("WHO Region")["Confirmed"].sum().sort_values(ascending=False)

plt.figure(figsize=(8,8))
plt.pie(region_totals.values, labels=region_totals.index, autopct="%1.1f%%", startangle=90)
plt.title(f"Global Confirmed Cases by WHO Region (as of {latest_date.date()})")
plt.tight_layout()
plt.savefig("region_distribution_pie.png")
plt.show()
