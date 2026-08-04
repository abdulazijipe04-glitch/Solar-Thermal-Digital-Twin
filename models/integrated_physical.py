"""
Module IX - Integrated Physical System Model
------------------------------------------------
The complete end-to-end physical model of the Digital Twin-Based
Solar Thermal Battery System. Unlike Module VII (which balances
already-known subsystem energies), this module CHAINS the raw
physical inputs through every subsystem in sequence:

    Solar Collector -> HTF Circulation -> Thermal Battery (PCM)
    -> Charging Station -> Cooking Demand vs Cooking Loss

producing a single, fully-traceable physical simulation of the
whole system for one operating day. This is the master model used
to populate the Dashboard summary.
"""

from models import (solar_collector, htf_circulation, thermal_battery,
                     charging_station, cooking_demand, cooking_loss)


def calculate(data):
    # ---- Stage 1: Solar Collector ----
    solar = solar_collector.calculate({
        "area": data.get("collector_area", 30),
        "irradiance": data.get("irradiance", 800),
        "efficiency": data.get("collector_efficiency", 0.55),
        "sunshine_hours": data.get("sunshine_hours", 6),
    })
    solar_energy_kwh = solar["daily_energy_kwh"]

    # ---- Stage 2: HTF Circulation (carries solar energy to battery) ----
    htf = htf_circulation.calculate({
        "mass_flow_rate": data.get("mass_flow_rate", 0.05),
        "cp_htf": data.get("cp_htf", 2.5),
        "delta_t": data.get("htf_delta_t", 40),
        "circulation_time": data.get("sunshine_hours", 6),
    })
    htf_energy_kwh = min(htf["energy_kwh"], solar_energy_kwh)

    # ---- Stage 3: Thermal Battery (PCM) stores what HTF delivers ----
    battery = thermal_battery.calculate({
        "mass_pcm": data.get("mass_pcm", 50),
        "cp_solid": data.get("cp_solid", 2.0),
        "cp_liquid": data.get("cp_liquid", 2.2),
        "latent_heat": data.get("latent_heat", 200),
        "dt_solid": data.get("dt_solid", 20),
        "dt_liquid": data.get("dt_liquid", 15),
    })
    battery_capacity_kwh = battery["total_stored_kwh"]
    battery_energy_kwh = min(battery_capacity_kwh, htf_energy_kwh)

    # ---- Stage 4: Charging Station transfers battery energy for cooking use ----
    charging = charging_station.calculate({
        "solar_input_kwh": battery_energy_kwh,
        "charge_eff": data.get("charge_eff", 0.85),
        "storage_loss": data.get("storage_loss", 0.05),
        "charging_time": data.get("charging_time", 4),
    })
    charging_energy_kwh = charging["energy_charged_kwh"]

    # ---- Stage 5: Cooking Demand vs Cooking Loss ----
    demand = cooking_demand.calculate({
        "households": data.get("households", 50),
        "meals_per_day": data.get("meals_per_day", 3),
        "mass_per_meal": data.get("mass_per_meal", 1.5),
        "specific_heat": data.get("specific_heat", 3.8),
        "delta_t": data.get("cooking_delta_t", 80),
    })
    demand_kwh = demand["total_daily_kwh"]

    loss = cooking_loss.calculate({
        "demand_kwh": demand_kwh,
        "h_coeff": data.get("h_coeff", 15),
        "area": data.get("vessel_area", 0.5),
        "delta_t": data.get("loss_delta_t", 60),
        "cooking_time": data.get("cooking_time", 1.0),
    })
    loss_kwh = loss["q_loss_kwh"]

    # Cooking energy actually served, limited by what the charging station supplied
    served_kwh = min(charging_energy_kwh, demand_kwh)
    useful_kwh = max(served_kwh - loss_kwh, 0)

    system_efficiency = (useful_kwh / solar_energy_kwh) if solar_energy_kwh > 0 else 0
    unmet_demand_kwh = max(demand_kwh - served_kwh, 0)

    result = {
        "solar_energy_kwh": round(solar_energy_kwh, 3),
        "htf_energy_kwh": round(htf_energy_kwh, 3),
        "battery_energy_kwh": round(battery_energy_kwh, 3),
        "charging_energy_kwh": round(charging_energy_kwh, 3),
        "cooking_demand_kwh": round(demand_kwh, 3),
        "cooking_loss_kwh": round(loss_kwh, 3),
        "useful_cooking_energy_kwh": round(useful_kwh, 3),
        "unmet_demand_kwh": round(unmet_demand_kwh, 3),
        "system_efficiency_pct": round(system_efficiency * 100, 2),
        "equation": "Solar -> HTF -> PCM Battery -> Charging Station -> Cooking (- Losses)",
        "stage_details": {
            "solar": solar, "htf": htf, "battery": battery,
            "charging": charging, "demand": demand, "loss": loss,
        }
    }

    result["chart"] = {
        "labels": ["Solar", "HTF", "Battery", "Charging", "Cooking Demand", "Useful Cooking"],
        "values": [round(solar_energy_kwh, 2), round(htf_energy_kwh, 2),
                   round(battery_energy_kwh, 2), round(charging_energy_kwh, 2),
                   round(demand_kwh, 2), round(useful_kwh, 2)]
    }
    return result
