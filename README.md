# Digital Twin-Based Solar Thermal Battery System for Clean Cooking in Rural Bangladesh

A small Flask web application built for **Assignment 2 (Technology Management)** —
*Development of Component-Level Models and an Integrated Physical System Model*.

It implements the 9 required modules:

1. Cooking Demand Model
2. Cooking Loss Model
3. Thermal Battery (PCM) Model
4. Charging Station Model
5. HTF Circulation Model
6. Solar Collector Model
7. Integrated System Model
8. Multi-objective Optimization Model
9. Integrated Physical System Model

## Tech Stack

- Python / Flask
- HTML5, Bootstrap 5, Bootstrap Icons
- JavaScript (fetch API, no build step)
- NumPy, Pandas, Matplotlib (server-side chart rendering as base64 PNG)

## Project Structure

```
app.py                     Flask app + routes
models/                    One file per assignment module (pure calculation logic)
  cooking_demand.py
  cooking_loss.py
  thermal_battery.py
  charging_station.py
  htf_circulation.py
  solar_collector.py
  integrated_system.py
  optimization.py
  integrated_physical.py
utils/
  chart_utils.py           Matplotlib -> base64 PNG helpers
  csv_export.py            Pandas-based CSV export for the Report page
templates/
  base.html                Shared layout, navbar
  dashboard.html           Page 1: overview, flow diagram, KPIs
  calculation_center.html  Page 2: all 9 modules as tabs
  report.html              Page 3: summary, charts, export, print view
static/
  css/style.css
  js/calculation.js        Handles Calculate button -> fetch -> render
requirements.txt
```

## Running the App

```bash
pip install -r requirements.txt
python app.py
```

Then open **http://127.0.0.1:5000** in your browser.

## How It Works

- Each module in `models/` exposes a single `calculate(data: dict) -> dict`
  function using a simplified, textbook-level engineering equation
  (shown on its tab in the Calculation Center).
- `POST /api/calculate/<module_key>` runs the corresponding model, stores
  the result in the Flask session, and returns JSON (numeric results +
  a base64-encoded Matplotlib chart where applicable).
- The **Integrated Physical System Model** (Module IX) chains all other
  models together (Solar → HTF → PCM Battery → Charging Station →
  Cooking Demand/Loss) into one full-day simulation, and is what powers
  the Dashboard's "Current Simulation Summary" cards.
- The **Report** page reads whatever has been calculated so far from the
  session, renders a chart per module, and offers CSV export
  (Pandas-generated) and a print-friendly view (`window.print()` +
  print CSS).

## Notes

- Session storage is used (not a database) — this is intentional and
  appropriate for a single-user coursework demo, not a production system.
- All equations are simplified, lumped-parameter forms suitable for a
  university assignment; they are not meant to be a rigorous CFD/thermal
  simulation.
