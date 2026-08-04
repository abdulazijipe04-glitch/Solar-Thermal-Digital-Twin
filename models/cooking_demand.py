"""
Module I - Cooking Demand Model
--------------------------------
Estimates the total daily thermal energy demand required for cooking
across a set of rural households, based on a simple sensible-heat
model: Q = m * Cp * dT

This is a simplified, university-assignment level model (no phase
change of food, no vessel losses - those are handled separately in
the Cooking Loss Model).
"""

def calculate(data):
    households = float(data.get("households", 50))
    meals_per_day = float(data.get("meals_per_day", 3))
    mass_per_meal = float(data.get("mass_per_meal", 1.5))       # kg of food/water per meal
    specific_heat = float(data.get("specific_heat", 3.8))       # kJ/kg.K (avg food/water)
    delta_t = float(data.get("delta_t", 80))                    # K, ambient -> cooking temp

    # Energy needed to heat one meal (kJ)
    energy_per_meal_kj = mass_per_meal * specific_heat * delta_t

    # Total daily energy demand (kJ)
    total_daily_kj = energy_per_meal_kj * meals_per_day * households

    # Convert to kWh (1 kWh = 3600 kJ)
    energy_per_meal_kwh = energy_per_meal_kj / 3600
    total_daily_kwh = total_daily_kj / 3600

    result = {
        "energy_per_meal_kj": round(energy_per_meal_kj, 2),
        "energy_per_meal_kwh": round(energy_per_meal_kwh, 4),
        "total_daily_kj": round(total_daily_kj, 2),
        "total_daily_kwh": round(total_daily_kwh, 2),
        "inputs_used": {
            "households": households,
            "meals_per_day": meals_per_day,
            "mass_per_meal": mass_per_meal,
            "specific_heat": specific_heat,
            "delta_t": delta_t,
        },
        "equation": "Q = m x Cp x dT   (per meal, summed over meals/day and households)"
    }

    # Simple bar chart data: energy demand split by meal (breakfast/lunch/dinner style)
    chart = {
        "labels": [f"Meal {i+1}" for i in range(int(meals_per_day))],
        "values": [round(total_daily_kwh / meals_per_day, 2)] * int(meals_per_day)
    }
    result["chart"] = chart
    return result
