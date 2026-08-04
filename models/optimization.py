"""
Module VIII - Multi-objective Optimization Model
----------------------------------------------------
A simplified multi-objective (weighted-sum) optimization that scans
a range of PCM mass values to find the best trade-off between
system efficiency (maximize) and PCM material cost (minimize):

    Score(m) = w_eff x Eta_norm(m) - w_cost x Cost_norm(m)

The mass giving the highest score is reported as the recommended
design point. This is intentionally simple (grid search) as
required for a university-level assignment - no external solver
libraries are used.
"""

import numpy as np


def calculate(data):
    mass_min = float(data.get("mass_min", 10))
    mass_max = float(data.get("mass_max", 100))
    steps = int(data.get("steps", 10))
    unit_cost = float(data.get("unit_cost", 5))           # cost per kg of PCM
    latent_heat = float(data.get("latent_heat", 200))      # kJ/kg
    solar_energy = float(data.get("solar_energy", 25))     # kWh/day, reference solar input
    weight_eff = float(data.get("weight_eff", 0.6))
    weight_cost = float(data.get("weight_cost", 0.4))

    masses = np.linspace(mass_min, mass_max, max(steps, 2))

    # Efficiency proxy: stored energy (kWh) capped by solar input, over solar input
    stored_kwh = (masses * latent_heat) / 3600
    useful_kwh = np.minimum(stored_kwh, solar_energy)
    efficiencies = useful_kwh / solar_energy if solar_energy > 0 else np.zeros_like(masses)

    costs = masses * unit_cost

    # Normalize both to 0-1 for a fair weighted sum
    eff_norm = (efficiencies - efficiencies.min()) / (efficiencies.max() - efficiencies.min() + 1e-9)
    cost_norm = (costs - costs.min()) / (costs.max() - costs.min() + 1e-9)

    scores = weight_eff * eff_norm - weight_cost * cost_norm
    best_idx = int(np.argmax(scores))

    result = {
        "best_mass_kg": round(float(masses[best_idx]), 2),
        "best_efficiency_pct": round(float(efficiencies[best_idx] * 100), 2),
        "best_cost": round(float(costs[best_idx]), 2),
        "best_score": round(float(scores[best_idx]), 4),
        "inputs_used": {
            "mass_min": mass_min, "mass_max": mass_max, "steps": steps,
            "unit_cost": unit_cost, "latent_heat": latent_heat,
            "solar_energy": solar_energy,
            "weight_eff": weight_eff, "weight_cost": weight_cost,
        },
        "equation": "Score(m) = w_eff x Eta_norm(m) - w_cost x Cost_norm(m)"
    }

    result["chart"] = {
        "labels": [round(m, 1) for m in masses.tolist()],
        "values": [round(s, 3) for s in scores.tolist()],
        "efficiency_series": [round(e * 100, 2) for e in efficiencies.tolist()],
        "cost_series": [round(c, 2) for c in costs.tolist()],
    }
    return result
