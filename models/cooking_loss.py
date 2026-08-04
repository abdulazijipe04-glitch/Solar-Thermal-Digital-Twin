"""
Module II - Cooking Loss Model
-------------------------------
Estimates heat lost to the surroundings during cooking using a
lumped convective heat-loss model (Newton's Law of Cooling form):

    Q_loss = h x A x dT x t

Where h is the convective heat transfer coefficient, A is the
exposed surface area of the cooking vessel, dT is the temperature
difference between the vessel surface and ambient air, and t is
the cooking duration.
"""


def calculate(data):
    demand_kwh = float(data.get("demand_kwh", 10))      # from Cooking Demand Model (kWh)
    h_coeff = float(data.get("h_coeff", 15))             # W/m2.K
    area = float(data.get("area", 0.5))                  # m2, vessel surface area
    delta_t = float(data.get("delta_t", 60))             # K
    cooking_time = float(data.get("cooking_time", 1.0))  # hours

    # Heat loss power (W) -> energy (Wh) -> kWh
    q_loss_w = h_coeff * area * delta_t
    q_loss_wh = q_loss_w * cooking_time
    q_loss_kwh = q_loss_wh / 1000

    loss_fraction = (q_loss_kwh / demand_kwh) if demand_kwh > 0 else 0
    net_useful_kwh = max(demand_kwh - q_loss_kwh, 0)

    result = {
        "q_loss_kwh": round(q_loss_kwh, 4),
        "loss_fraction_pct": round(loss_fraction * 100, 2),
        "net_useful_kwh": round(net_useful_kwh, 4),
        "inputs_used": {
            "demand_kwh": demand_kwh,
            "h_coeff": h_coeff,
            "area": area,
            "delta_t": delta_t,
            "cooking_time": cooking_time,
        },
        "equation": "Q_loss = h x A x dT x t"
    }

    result["chart"] = {
        "labels": ["Useful Cooking Energy", "Heat Loss"],
        "values": [round(net_useful_kwh, 2), round(q_loss_kwh, 2)]
    }
    return result
