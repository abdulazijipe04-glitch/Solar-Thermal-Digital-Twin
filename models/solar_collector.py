"""
Module VI - Solar Collector Model
------------------------------------
Models the useful thermal energy captured by the solar thermal
collector array using the standard collector efficiency equation:

    Q_solar = A x I x eta_collector
"""


def calculate(data):
    area = float(data.get("area", 30))                   # m2, collector aperture area
    irradiance = float(data.get("irradiance", 800))       # W/m2
    efficiency = float(data.get("efficiency", 0.55))       # 0-1
    sunshine_hours = float(data.get("sunshine_hours", 6))  # hours/day

    power_w = area * irradiance * efficiency
    power_kw = power_w / 1000
    daily_energy_kwh = power_kw * sunshine_hours

    result = {
        "power_kw": round(power_kw, 4),
        "daily_energy_kwh": round(daily_energy_kwh, 4),
        "inputs_used": {
            "area": area,
            "irradiance": irradiance,
            "efficiency": efficiency,
            "sunshine_hours": sunshine_hours,
        },
        "equation": "Q_solar = A x I x eta_collector"
    }

    result["chart"] = {
        "labels": [f"Hour {i+1}" for i in range(int(sunshine_hours))],
        "values": [round(power_kw, 2)] * int(sunshine_hours)
    }
    return result
