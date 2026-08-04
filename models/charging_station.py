"""
Module IV - Charging Station Model
------------------------------------
Models how much of the solar-collected thermal energy is actually
transferred into the thermal battery (PCM) at the charging station,
accounting for charging efficiency and storage losses.

    E_charged = E_solar x eta_charge x (1 - loss_factor)
"""


def calculate(data):
    solar_input_kwh = float(data.get("solar_input_kwh", 20))   # from Solar Collector Model
    charge_eff = float(data.get("charge_eff", 0.85))            # 0-1
    storage_loss = float(data.get("storage_loss", 0.05))         # 0-1, fraction lost at station
    charging_time = float(data.get("charging_time", 4))          # hours (informational)

    energy_charged_kwh = solar_input_kwh * charge_eff * (1 - storage_loss)
    energy_lost_kwh = solar_input_kwh - energy_charged_kwh
    avg_charging_power_kw = (energy_charged_kwh / charging_time) if charging_time > 0 else 0

    result = {
        "energy_charged_kwh": round(energy_charged_kwh, 4),
        "energy_lost_kwh": round(energy_lost_kwh, 4),
        "avg_charging_power_kw": round(avg_charging_power_kw, 4),
        "inputs_used": {
            "solar_input_kwh": solar_input_kwh,
            "charge_eff": charge_eff,
            "storage_loss": storage_loss,
            "charging_time": charging_time,
        },
        "equation": "E_charged = E_solar x eta_charge x (1 - loss_factor)"
    }

    result["chart"] = {
        "labels": ["Energy Charged", "Energy Lost"],
        "values": [round(energy_charged_kwh, 2), round(energy_lost_kwh, 2)]
    }
    return result
