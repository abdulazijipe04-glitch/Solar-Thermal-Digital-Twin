"""
Module III - Thermal Battery (PCM) Model
------------------------------------------
Models thermal energy storage in a Phase Change Material (PCM)
using the classic three-stage sensible + latent + sensible heat
storage equation:

    E = m x [ Cp_solid x dT_solid + L + Cp_liquid x dT_liquid ]
"""


def calculate(data):
    mass_pcm = float(data.get("mass_pcm", 50))            # kg
    cp_solid = float(data.get("cp_solid", 2.0))            # kJ/kg.K
    cp_liquid = float(data.get("cp_liquid", 2.2))           # kJ/kg.K
    latent_heat = float(data.get("latent_heat", 200))       # kJ/kg
    dt_solid = float(data.get("dt_solid", 20))              # K, heating up to melting point
    dt_liquid = float(data.get("dt_liquid", 15))            # K, heating above melting point

    sensible_solid_kj = mass_pcm * cp_solid * dt_solid
    latent_kj = mass_pcm * latent_heat
    sensible_liquid_kj = mass_pcm * cp_liquid * dt_liquid

    total_kj = sensible_solid_kj + latent_kj + sensible_liquid_kj
    total_kwh = total_kj / 3600

    result = {
        "sensible_solid_kj": round(sensible_solid_kj, 2),
        "latent_kj": round(latent_kj, 2),
        "sensible_liquid_kj": round(sensible_liquid_kj, 2),
        "total_stored_kj": round(total_kj, 2),
        "total_stored_kwh": round(total_kwh, 4),
        "inputs_used": {
            "mass_pcm": mass_pcm,
            "cp_solid": cp_solid,
            "cp_liquid": cp_liquid,
            "latent_heat": latent_heat,
            "dt_solid": dt_solid,
            "dt_liquid": dt_liquid,
        },
        "equation": "E = m x [Cp_solid x dT_solid + L + Cp_liquid x dT_liquid]"
    }

    result["chart"] = {
        "labels": ["Sensible (Solid)", "Latent (Phase Change)", "Sensible (Liquid)"],
        "values": [round(sensible_solid_kj / 3600, 3), round(latent_kj / 3600, 3),
                   round(sensible_liquid_kj / 3600, 3)]
    }
    return result
