# Assignment 2 — Submission Guide
Digital Twin-Based Solar Thermal Battery System for Clean Cooking in Rural Bangladesh
Technology Management — Component-Level Models + Integrated Physical System Model

This file supplements `README.md` with everything needed to install, demo,
present, and defend the project.

---

## 1. Installation Steps

```bash
# 1. Unzip the project and move into it
unzip solar_twin_app.zip
cd solar_twin_app

# 2. (Recommended) create a virtual environment
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
python app.py

# 5. Open in browser
http://127.0.0.1:5000
```

No database setup, API keys, or extra configuration is required. Simulation
results persist for the duration of a browser session (Flask session, not a DB) —
this is intentional for a single-user coursework demo.

---

## 2. Sample Input Values (use these for a smooth live demo)

| Module | Key Inputs | Suggested Demo Values |
|---|---|---|
| I — Cooking Demand | households, meals/day, mass/meal, Cp, ΔT | 50, 3, 1.5 kg, 3.8 kJ/kg·K, 80 K |
| II — Cooking Loss | demand (kWh), h, area, ΔT, time | 10 kWh, 15 W/m²K, 0.5 m², 60 K, 1 h |
| III — Thermal Battery (PCM) | mass, Cp_solid, Cp_liquid, L, ΔT_solid, ΔT_liquid | 50 kg, 2.0, 2.2 kJ/kg·K, 200 kJ/kg, 20 K, 15 K |
| IV — Charging Station | input energy, η_charge, storage loss, time | 20 kWh, 0.85, 0.05, 4 h |
| V — HTF Circulation | mass flow, Cp_htf, ΔT, time | 0.05 kg/s, 2.5 kJ/kg·K, 40 K, 5 h |
| VI — Solar Collector | area, irradiance, η, sunshine hrs | 30 m², 800 W/m², 0.55, 6 h |
| VII — Integrated System | solar/HTF/battery/charging/demand/loss (kWh) | 25, 20, 15, 14, 10, 2 |
| VIII — Optimization | mass range, unit cost, weights | 10–100 kg, 10 steps, $5/kg, w_eff 0.6, w_cost 0.4 |
| IX — Integrated Physical System | all of the above combined | use the pre-filled defaults, then click **Run Full Simulation** |

All fields already ship with these values as defaults — for the demo you can
simply click **Calculate** on each tab without retyping anything, then change
one or two values live to show the model responding.

---

## 3. Expected Outputs (with the sample values above)

| Module | Expected Result (verified by running the code) |
|---|---|
| I — Cooking Demand | 456 kJ/meal → **19.0 kWh/day** total demand (50 households) |
| II — Cooking Loss | **0.45 kWh** lost, 4.5% of a 10 kWh demand |
| III — Thermal Battery | **3.79 kWh** stored (2.0 + 10.0 + 1.65 = 13.65 MJ) |
| IV — Charging Station | **16.15 kWh** charged, 3.85 kWh lost (from 20 kWh input) |
| V — HTF Circulation | 5 kW transported → **25 kWh** over 5 hours |
| VI — Solar Collector | 13.2 kW → **79.2 kWh/day** (6 sunshine hours) |
| VII — Integrated System | **useful cooking = 8.0 kWh**, system efficiency = **32.0%** |
| VIII — Optimization | recommended PCM mass = **100 kg** (efficiency-favoring weights), score 0.2 |
| IX — Integrated Physical System | solar 79.2 kWh → HTF 30 kWh → battery 3.79 kWh (bottleneck) → charging 3.06 kWh → useful cooking **2.61 kWh** → **system efficiency ≈ 3.3%** |

Module IX's efficiency is intentionally much lower than Module VII's — it
shows the PCM battery (50 kg) is the real bottleneck against a 30 kg/6-hour
solar/HTF supply, which is a strong talking point for the "next steps" slide
(increase PCM mass, or add a second battery unit).

---

## 4. Folder Structure

```
solar_twin_app/
├── app.py                        # Flask routes only — no calculation logic here
├── requirements.txt
├── README.md
├── SUBMISSION_GUIDE.md            # this file
├── models/                        # one file per assignment module (pure functions)
│   ├── __init__.py
│   ├── cooking_demand.py          # Module I
│   ├── cooking_loss.py            # Module II
│   ├── thermal_battery.py         # Module III
│   ├── charging_station.py        # Module IV
│   ├── htf_circulation.py         # Module V
│   ├── solar_collector.py         # Module VI
│   ├── integrated_system.py       # Module VII
│   ├── optimization.py            # Module VIII
│   └── integrated_physical.py     # Module IX (chains I–VI, III, IV together)
├── utils/
│   ├── __init__.py
│   ├── chart_utils.py             # Matplotlib -> base64 PNG (bar/line/pie)
│   └── csv_export.py              # Pandas -> CSV string for Report export
├── templates/
│   ├── base.html                  # navbar + shared layout
│   ├── dashboard.html             # Page 1
│   ├── calculation_center.html    # Page 2 (9 tabs)
│   └── report.html                # Page 3
└── static/
    ├── css/style.css
    └── js/calculation.js          # fetch() -> render result cards + chart
```

---

## 5. Screenshots to Capture for the Presentation

1. **Dashboard — full page** showing hero panel, flow diagram, and the 5 KPI cards.
2. **System Flow Diagram** close-up (Solar → HTF → Battery → Charging → Cooking).
3. **Calculation Center — tab list** showing all 9 module tabs.
4. **Cooking Demand tab**, filled in + calculated (equation + inputs + result cards + chart visible together).
5. **Thermal Battery (PCM) tab** after calculation — shows the 3-stage sensible/latent/sensible chart.
6. **Integrated Physical System tab** after clicking "Run Full Simulation" — the whole pipeline chart (Solar/HTF/Battery/Charging/Demand/Useful).
7. **Multi-objective Optimization tab** — the score-vs-PCM-mass chart, showing the trade-off curve.
8. **Report page** — full scroll showing multiple module cards with charts side-by-side.
9. **Report page — print preview** (Ctrl/Cmd+P) showing the clean, navbar-free print layout.
10. **Exported CSV** opened in Excel/Sheets, showing the flattened module results.

---

## 6. 10-Slide PowerPoint Outline

1. **Title Slide** — Project name, course, your name/ID, supervisor, date.
2. **Problem Statement** — Clean cooking access gap in rural Bangladesh; why solar thermal + storage.
3. **Proposed System Overview** — One diagram: Solar Collector → HTF → PCM Battery → Charging Station → Cooking, with a one-line description of each stage.
4. **Objectives of Assignment 2** — Component-level models → integrated physical model → foundation for Digital Twin.
5. **Modeling Approach** — List all 9 modules, note each uses a simplified governing equation (not a full CFD/FEA model) — explain why that's appropriate at this stage.
6. **Component Model Highlights (Part 1)** — Solar Collector, HTF Circulation, PCM Thermal Battery: equations + key assumptions.
7. **Component Model Highlights (Part 2)** — Charging Station, Cooking Demand, Cooking Loss: equations + key assumptions.
8. **Integrated System & Optimization** — How Module VII balances subsystem energies; how Module VIII trades off PCM mass vs. cost; how Module IX chains everything end-to-end.
9. **Live Demo / Web App Walkthrough** — Screenshot of Dashboard + Calculation Center + Report (or a live demo if presenting in person).
10. **Results, Limitations & Next Steps** — Current system efficiency, where losses dominate, what a future Digital Twin (real-time sensor feedback + these same equations) would add.

---

## 7. 15 Viva Questions with Answers

**1. Why did you model each subsystem separately before integrating them?**
Because each subsystem (solar collection, fluid transport, storage, delivery, demand) has its own governing physics and inputs. Modeling them independently makes each model easier to validate, debug, and reuse, and mirrors how a real Digital Twin is built — component models first, then an integrated system model.

**2. What equation governs the Solar Collector Model, and what does each term mean?**
Q_solar = A × I × η_collector, where A is the collector aperture area (m²), I is solar irradiance (W/m²), and η_collector is the collector's conversion efficiency. Multiplying gives useful thermal power (W), which is then multiplied by sunshine hours for daily energy.

**3. Why does the HTF Circulation Model use mass flow rate instead of just heat added directly?**
Because the HTF is the physical medium that transports heat between the collector and the battery — the model captures the fact that transport capacity is limited by how fast the fluid moves (mass flow rate) and its thermal capacity (Cp), not just how much heat is available at the source.

**4. Explain the three energy terms in the Thermal Battery (PCM) Model.**
Sensible heat raises the PCM to its melting point (m·Cp_solid·ΔT_solid), latent heat stores energy during the phase change without temperature rise (m·L), and further sensible heat raises the melted PCM's temperature afterward (m·Cp_liquid·ΔT_liquid). Summing all three gives total stored energy.

**5. Why is PCM used instead of simply storing hot water?**
PCM stores a large amount of energy in the latent heat term at a nearly constant temperature, giving much higher energy density per kg/volume than sensible-heat-only storage like water, which is important for a compact, village-deployable battery.

**6. What do the efficiency and loss terms in the Charging Station Model represent physically?**
Charging efficiency represents conversion/transfer losses in the charging hardware itself, while the storage loss factor represents additional thermal losses (e.g., to ambient air) that occur while energy sits at the station before being used.

**7. How does the Cooking Loss Model relate to Newton's Law of Cooling?**
It uses the same form, Q = h × A × ΔT × t — convective heat loss is proportional to the heat transfer coefficient, the exposed surface area, the temperature difference to ambient, and the duration of exposure.

**8. What is the difference between Module VII (Integrated System Model) and Module IX (Integrated Physical System Model)?**
Module VII takes already-known subsystem energy values and balances them to compute an overall efficiency — it's a "snapshot" check. Module IX actually chains the raw physical inputs through every subsystem model in sequence (solar → HTF → battery → charging → cooking), so it's a full simulation rather than a balance check on manually supplied numbers.

**9. Why is system efficiency in your simulation often much lower than the Solar Collector's own efficiency?**
Because system efficiency accounts for losses compounding at every stage — collector efficiency, HTF transport losses, battery capacity limits, charging/storage losses, and cooking heat losses — so the overall useful-to-input ratio is always lower than any single stage's efficiency.

**10. What method did you use for the Multi-objective Optimization Model, and why not a more advanced solver?**
A weighted-sum grid search over a range of PCM mass values, normalizing efficiency and cost to 0–1 and scoring each mass with Score = w_eff·η_norm − w_cost·Cost_norm. A simple grid search was used deliberately — it's transparent, easy to explain and verify, and appropriate for a university-level assignment rather than requiring an external optimization library.

**11. What do the weights (w_eff, w_cost) represent, and what happens if you change them?**
They represent how much the decision-maker values efficiency versus cost. Increasing w_eff shifts the recommended PCM mass higher (favoring more storage/efficiency); increasing w_cost shifts it lower (favoring cheaper designs), illustrating a real design trade-off.

**12. Why did you choose Flask instead of a heavier framework for this web app?**
Flask is lightweight, requires no boilerplate, and lets calculation logic (in `models/`) stay completely separate from routing (in `app.py`) — appropriate for a coursework deliverable focused on the engineering models rather than web infrastructure.

**13. How are the results passed from the backend to the frontend, and how are charts generated?**
Each Calculate button sends the form's input fields as JSON to a Flask API route (`/api/calculate/<module>`), which runs that module's `calculate()` function and returns the numeric results plus a Matplotlib chart rendered server-side and encoded as a base64 PNG string, which the browser displays directly with an `<img>` tag.

**14. How would this project extend into an actual Digital Twin?**
The same physical equations used here would be fed with live sensor data (solar irradiance, PCM temperature, HTF flow rate, cooking usage) instead of manual form inputs, updating the models in real time, and the model outputs would be compared against real measurements to continuously calibrate and validate the twin.

**15. What are the main simplifying assumptions in your models, and what would you refine in a more advanced version?**
Assumptions include: lumped-parameter (single average temperature per component, no spatial variation), constant material properties (Cp, h, η not temperature-dependent), no transient/start-up effects, and idealized heat transfer coefficients. A more advanced version would use temperature-dependent properties, transient (time-stepped) simulation, and possibly CFD or finite-element analysis for the PCM melting front and collector heat transfer.

---
