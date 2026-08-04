"""
Digital Twin-Based Solar Thermal Battery System for Clean Cooking
in Rural Bangladesh - Web Application (Assignment 2)

A small Flask app with three pages:
  1. Dashboard            - project overview + current simulation summary
  2. Calculation Center    - all 9 assignment modules (tabs)
  3. Report                - summary, charts, CSV export, print view

Calculation logic lives in models/, chart + export helpers live in
utils/. Routes below only wire things together.
"""

from flask import Flask, render_template, request, jsonify, session, Response
from models import (cooking_demand, cooking_loss, thermal_battery,
                     charging_station, htf_circulation, solar_collector,
                     integrated_system, optimization, integrated_physical)
from utils import chart_utils, csv_export

app = Flask(__name__)
app.secret_key = "digital-twin-assignment2-secret-key"  # fine for a coursework app

# Maps the tab/module key used by the frontend to its calculation module
MODULE_MAP = {
    "cooking_demand": cooking_demand,
    "cooking_loss": cooking_loss,
    "thermal_battery": thermal_battery,
    "charging_station": charging_station,
    "htf_circulation": htf_circulation,
    "solar_collector": solar_collector,
    "integrated_system": integrated_system,
    "optimization": optimization,
    "integrated_physical": integrated_physical,
}

MODULE_TITLES = {
    "cooking_demand": "Cooking Demand Model",
    "cooking_loss": "Cooking Loss Model",
    "thermal_battery": "Thermal Battery (PCM) Model",
    "charging_station": "Charging Station Model",
    "htf_circulation": "HTF Circulation Model",
    "solar_collector": "Solar Collector Model",
    "integrated_system": "Integrated System Model",
    "optimization": "Multi-objective Optimization Model",
    "integrated_physical": "Integrated Physical System Model",
}


def get_default_simulation():
    """Runs the master Integrated Physical System Model with default
    inputs so the Dashboard always has something meaningful to show,
    even before the user runs anything in the Calculation Center."""
    return integrated_physical.calculate({})


@app.route("/")
def dashboard():
    # If the user has already run the full pipeline in the Calculation
    # Center, prefer that result; otherwise fall back to defaults.
    results = session.get("results", {})
    summary = results.get("integrated_physical") or get_default_simulation()
    return render_template("dashboard.html", summary=summary, title="Dashboard")


@app.route("/calculation-center")
def calculation_center():
    results = session.get("results", {})
    return render_template(
        "calculation_center.html",
        titles=MODULE_TITLES,
        results=results,
        title="Calculation Center"
    )


@app.route("/api/calculate/<module_key>", methods=["POST"])
def api_calculate(module_key):
    module = MODULE_MAP.get(module_key)
    if module is None:
        return jsonify({"error": f"Unknown module '{module_key}'"}), 404

    payload = request.get_json(silent=True) or {}
    try:
        result = module.calculate(payload)
    except Exception as exc:  # keep it simple - just surface the message
        return jsonify({"error": str(exc)}), 400

    # Persist in session so Dashboard / Report can use the latest run
    results = session.get("results", {})
    results[module_key] = result
    session["results"] = results
    session.modified = True

    # Attach a rendered chart image (base64) if the module returned chart data
    chart_b64 = None
    chart = result.get("chart")
    if chart:
        try:
            chart_b64 = chart_utils.bar_chart(
                [str(l) for l in chart["labels"]],
                chart["values"],
                title=MODULE_TITLES.get(module_key, "")
            )
        except Exception:
            chart_b64 = None

    return jsonify({"result": result, "chart_image": chart_b64})


@app.route("/report")
def report():
    results = session.get("results", {})
    if not results:
        # Give the report page something to show on first visit
        results = {"integrated_physical": get_default_simulation()}

    # Build one chart per module that has chart data, for the report view
    charts = {}
    for key, res in results.items():
        chart = res.get("chart") if isinstance(res, dict) else None
        if chart:
            charts[key] = chart_utils.bar_chart(
                [str(l) for l in chart["labels"]],
                chart["values"],
                title=MODULE_TITLES.get(key, key)
            )

    return render_template(
        "report.html",
        results=results,
        titles=MODULE_TITLES,
        charts=charts,
        title="Report"
    )


@app.route("/report/export-csv")
def export_csv():
    results = session.get("results", {})
    if not results:
        results = {"integrated_physical": get_default_simulation()}
    csv_text = csv_export.build_csv(results)
    return Response(
        csv_text,
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment; filename=simulation_report.csv"}
    )


if __name__ == "__main__":
    app.run(debug=True)
