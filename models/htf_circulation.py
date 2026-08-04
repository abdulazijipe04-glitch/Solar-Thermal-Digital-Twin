"""
Module V - HTF (Heat Transfer Fluid) Circulation Model
---------------------------------------------------------
Models the rate of thermal energy carried by the circulating heat
transfer fluid between the solar collector and the thermal battery,
using the standard flow-based energy transport equation:

    Q = m_dot x Cp x dT
"""


def calculate(data):
    mass_flow_rate = float(data.get("mass_flow_rate", 0.05))   # kg/s
    cp_htf = float(data.get("cp_htf", 2.5))                       # kJ/kg.K (thermal oil ~2.0-2.5)
    delta_t = float(data.get("delta_t", 40))                     # K
    circulation_time = float(data.get("circulation_time", 5))    # hours

    # Power transported (kW), since kJ/s = kW
    power_kw = mass_flow_rate * cp_htf * delta_t

    # Energy over circulation time (kWh)
    energy_kwh = power_kw * circulation_time

    result = {
        "power_kw": round(power_kw, 4),
        "energy_kwh": round(energy_kwh, 4),
        "inputs_used": {
            "mass_flow_rate": mass_flow_rate,
            "cp_htf": cp_htf,
            "delta_t": delta_t,
            "circulation_time": circulation_time,
        },
        "equation": "Q = m_dot x Cp x dT  (power); Energy = Q x t"
    }

    result["chart"] = {
        "labels": [f"Hour {i+1}" for i in range(int(circulation_time))],
        "values": [round(power_kw, 2)] * int(circulation_time)
    }
    return result
