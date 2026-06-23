import pandas as pd
import matplotlib.pyplot as plt
import time

df = pd.read_csv("US_Accidents.csv", nrows=50000)

print("=" * 50)
print("TRAFFIC ACCIDENT DATA ANALYSIS")
print("=" * 50)

print("\nDataset Information")
print("-" * 30)
print("Total Records :", len(df))
print("Total Columns :", len(df.columns))

top_cities = df["City"].value_counts().head(10)

print("\nTop 10 Accident Hotspot Cities")
print("-" * 30)
print(top_cities)

top_weather = df["Weather_Condition"].value_counts().head(10)

print("\nTop Weather Conditions")
print("-" * 30)
print(top_weather)

df["Start_Time"] = pd.to_datetime(
    df["Start_Time"],
    format="mixed",
    errors="coerce"
)

df = df.dropna(subset=["Start_Time"])

df["Hour"] = df["Start_Time"].dt.hour

hourly_accidents = df["Hour"].value_counts().sort_index()

peak_hour = hourly_accidents.idxmax()

print("\nPeak Accident Hour :", peak_hour)
print("Maximum Accidents :", hourly_accidents.max())

print("\nAnalysis Completed Successfully!")
print("Generating visualizations...")
print("=" * 50)

time.sleep(8)

plt.figure(figsize=(10, 6))
top_cities.plot(kind="bar")
plt.title("Top 10 Accident Hotspot Cities",fontsize=14, fontweight="bold")
plt.xlabel("City")
plt.ylabel("Number of Accidents")
plt.tight_layout()
plt.savefig("hotspot_cities.png", dpi=300)
plt.show()

plt.figure(figsize=(10, 6))
top_weather.plot(kind="bar")
plt.title("Accidents by Weather Condition")
plt.xlabel("Weather Condition")
plt.ylabel("Number of Accidents")
plt.ylabel("Number of Accidents")
plt.tight_layout()
plt.savefig("weather_conditions.png", dpi=300)
plt.show()

plt.figure(figsize=(10, 6))
hourly_accidents.plot(kind="line", marker="o")
plt.title("Accidents by Hour of Day")
plt.xlabel("Hour")
plt.ylabel("Number of Accidents")
plt.grid(True)
plt.tight_layout()
plt.savefig("hourly_accidents.png", dpi=300)
plt.show()
