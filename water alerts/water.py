# SMART WATER MANAGENT # these are the key library for the projection  
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import sqlite3
from datetime import datetime

print("=" * 50)
print("     SMART WATER MANAGEMENT SYSTEM")
print("=" * 50)

#  WATER RESOURCE INFORMATION

available_water = 500000
daily_consumption = 80000
daily_supply = 20000

# water avalability calculator

def calculate_water_days(water, consumption, supply=0):
    net_consumption = consumption - supply

    if net_consumption <= 0:
        return float("inf")

    return water / net_consumption


days_remaining = calculate_water_days(
    available_water,
    daily_consumption,
    daily_supply
)

print("\nWATER STATUS")
print("-" * 40)

print("Available Water:", available_water, "litres")
print("Daily Consumption:", daily_consumption, "litres")
print("Daily Supply:", daily_supply, "litres")
print("Estimated Days Remaining:", round(days_remaining, 2))


#  shortage detector

def shortage_alert(days):

    if days <= 2:
        return "CRITICAL WATER SHORTAGE"

    elif days <= 5:
        return "HIGH SHORTAGE RISK"

    elif days <= 10:
        return "MODERATE SHORTAGE RISK"

    else:
        return "WATER SUPPLY IS SUFFICIENT"


print("\nSHORTAGE ALERT")
print(shortage_alert(days_remaining))


#  water consumption analyzing

consumption_data = [
    75000, 78000, 80000, 82000, 79000,
    85000, 90000, 95000, 100000, 110000
]

average_consumption = np.mean(consumption_data)
maximum_consumption = np.max(consumption_data)
minimum_consumption = np.min(consumption_data)

print("\nCONSUMPTION ANALYSIS")
print("Average:", round(average_consumption), "litres")
print("Maximum:", maximum_consumption, "litres")
print("Minimum:", minimum_consumption, "litres")


# for water leakage

def detect_unusual_usage(current, average):

    increase = ((current - average) / average) * 100

    print("\nUSAGE MONITORING")
    print("Consumption increase:", round(increase, 2), "%")

    if increase > 30:
        print("WARNING: Unusual water consumption detected!")
        print("Recommendation: Inspect pipelines and tanks.")

    else:
        print("Water consumption is within the selected limit.")


detect_unusual_usage(
    consumption_data[-1],
    average_consumption
)


#   its use for water saving calculator

def calculate_water_saving(consumption, reduction_percent):

    saving = consumption * reduction_percent / 100

    return saving


saving = calculate_water_saving(
    daily_consumption,
    20
)

print("\nWATER SAVING PLAN")
print("Daily water saving:", saving, "litres")
print("New daily consumption:",
      daily_consumption - saving, "litres")


#  its for rainwater harvesting

def rainwater_collection(roof_area, rainfall, efficiency):

    collected = roof_area * rainfall * efficiency / 100

    return collected


rainwater = rainwater_collection(
    roof_area=200,
    rainfall=25,
    efficiency=80
)

print("\nRAINWATER HARVESTING")
print("Potential collection:", rainwater, "litres")


#  its storage water and manage it

def update_storage(current, supply, consumption):

    new_level = current + supply - consumption

    return max(0, new_level)


new_storage = update_storage(
    available_water,
    daily_supply,
    daily_consumption
)

print("\nSTORAGE MANAGEMENT")
print("Previous Storage:", available_water)
print("New Storage:", new_storage)


#  it is use to create historical data

df = pd.DataFrame({
    "Day": range(1, 11),
    "Consumption": consumption_data
})

print("\nHISTORICAL WATER DATA")
print(df)


# for visualization its works

plt.figure(figsize=(10, 5))

plt.plot(
    df["Day"],
    df["Consumption"],
    marker="o"
)

plt.title("Daily Water Consumption")
plt.xlabel("Day")
plt.ylabel("Water Consumption (Litres)")
plt.grid(True)

plt.show()

connection = sqlite3.connect("water_management.db")

df.to_sql(
    "water_consumption",
    connection,
    if_exists="replace",
    index=False
)

saved_data = pd.read_sql(
    "SELECT * FROM water_consumption",
    connection
)

print("\nDATABASE RECORDS")
print(saved_data)

connection.close()


#  and this is our final recommendations

print("\nSMART WATER RECOMMENDATIONS")
print("-" * 40)

recommendations = [
    "Repair leaking water pipelines.",
    "Reduce unnecessary water consumption.",
    "Collect and store rainwater.",
    "Monitor daily water usage.",
    "Reuse suitable treated wastewater.",
    "Maintain emergency water reserves."
]

for number, recommendation in enumerate(
    recommendations, start=1
):
    print(f"{number}. {recommendation}")

print("\nSYSTEM ANALYSIS COMPLETED!")
