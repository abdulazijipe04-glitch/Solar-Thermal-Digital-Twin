"""
Module VII - Integrated System Model
---------------------------------------
Combines the outputs of the individual subsystem models (Solar
Collector, HTF Circulation, Thermal Battery, Charging Station,
Cooking Demand and Cooking Loss) into a single system-level energy
balance and computes the overall system efficiency:

    eta_system = E_useful_cooking / E_solar_input
"""


def calculate(data):
    solar_energy = float(data.get("solar_energy", 25))       # kWh/day
    htf_energy = float(data.get("htf_energy", 20))           # kWh/day transported
    battery_energy = float(data.get("battery_energy", 15))   # kWh stored
    charging_energy = float(data.get("charging_energy", 14)) # kWh charged
    cooking_demand = float(data.get("cooking_demand", 10))   # kWh required
    cooking_loss = float(data.get("cooking_loss", 2))        # kWh lost

    useful_cooking_energy = max(cooking_demand - cooking_loss, 0)

    # System losses at each stage (collector -> HTF -> battery -> charging -> cooking)
    loss_collector_to_htf = max(solar_energy - htf_energy, 0)
    loss_htf_to_battery = max(htf_energy - battery_energy, 0)
    loss_battery_to_charging = max(battery_energy - charging_energy, 0)
    loss_charging_to_cooking = max(charging_energy - cooking_demand, 0)

    system_efficiency = (useful_cooking_energy / solar_energy) if solar_energy > 0 else 0

    result = {
        "useful_cooking_energy": round(useful_cooking_energy, 3),
        "loss_collector_to_htf": round(loss_collector_to_htf, 3),
        "loss_htf_to_battery": round(loss_htf_to_battery, 3),
        "loss_battery_to_charging": round(loss_battery_to_charging, 3),
        "loss_charging_to_cooking": round(loss_charging_to_cooking, 3),
        "system_efficiency_pct": round(system_efficiency * 100, 2),
        "inputs_used": {
            "solar_energy": solar_energy,
            "htf_energy": htf_energy,
            "battery_energy": battery_energy,
            "charging_energy": charging_energy,
            "cooking_demand": cooking_demand,
            "cooking_loss": cooking_loss,
        },
        "equation": "eta_system = E_useful_cooking / E_solar_input"
    }

    result["chart"] = {
        "labels": ["Solar", "HTF", "Battery", "Charging", "Cooking Demand", "Useful Cooking"],
        "values": [solar_energy, htf_energy, battery_energy, charging_energy,
                   cooking_demand, round(useful_cooking_energy, 2)]
    }
    return result
