/*
 * Calculation Center logic
 * -------------------------
 * Generic handler: reads all .calc-input fields inside a module's
 * form, POSTs them as JSON to /api/calculate/<module>, then renders
 * the numeric results as Bootstrap cards plus the returned chart
 * image (base64 PNG rendered server-side with Matplotlib).
 */

// Keys we don't want to render as plain result cards (they're either
// structural or already shown elsewhere in the UI)
const HIDDEN_KEYS = new Set(["chart", "inputs_used", "equation", "stage_details"]);

// Friendlier labels for a few common keys
const LABELS = {
  total_daily_kwh: "Total Daily Energy (kWh)",
  energy_per_meal_kwh: "Energy per Meal (kWh)",
  q_loss_kwh: "Heat Loss (kWh)",
  loss_fraction_pct: "Loss Fraction (%)",
  net_useful_kwh: "Net Useful Energy (kWh)",
  total_stored_kwh: "Total Stored Energy (kWh)",
  energy_charged_kwh: "Energy Charged (kWh)",
  energy_lost_kwh: "Energy Lost (kWh)",
  power_kw: "Power (kW)",
  energy_kwh: "Energy (kWh)",
  daily_energy_kwh: "Daily Energy (kWh)",
  system_efficiency_pct: "System Efficiency (%)",
  best_mass_kg: "Recommended PCM Mass (kg)",
  best_efficiency_pct: "Efficiency at Optimum (%)",
  best_cost: "Cost at Optimum ($)",
  best_score: "Optimization Score",
  solar_energy_kwh: "Solar Energy (kWh)",
  htf_energy_kwh: "HTF Energy (kWh)",
  battery_energy_kwh: "Battery Energy (kWh)",
  charging_energy_kwh: "Charging Energy (kWh)",
  cooking_demand_kwh: "Cooking Demand (kWh)",
  cooking_loss_kwh: "Cooking Loss (kWh)",
  useful_cooking_energy_kwh: "Useful Cooking Energy (kWh)",
  unmet_demand_kwh: "Unmet Demand (kWh)",
};

function prettyLabel(key) {
  if (LABELS[key]) return LABELS[key];
  return key.replace(/_/g, " ").replace(/\b\w/g, c => c.toUpperCase());
}

function renderResultCards(container, result) {
  container.innerHTML = "";
  const row = document.createElement("div");
  row.className = "row g-2";

  Object.keys(result).forEach(key => {
    if (HIDDEN_KEYS.has(key)) return;
    const value = result[key];
    if (typeof value !== "number" && typeof value !== "string") return;

    const col = document.createElement("div");
    col.className = "col-6";
    col.innerHTML = `
      <div class="result-card">
        <div class="result-card-value">${value}</div>
        <div class="result-card-label">${prettyLabel(key)}</div>
      </div>`;
    row.appendChild(col);
  });

  container.appendChild(row);
}

async function runModule(moduleKey) {
  const form = document.getElementById(`form-${moduleKey}`);
  const resultsDiv = document.getElementById(`results-${moduleKey}`);
  const chartDiv = document.getElementById(`chart-${moduleKey}`);
  const button = form.querySelector("button");

  const payload = {};
  form.querySelectorAll(".calc-input").forEach(input => {
    payload[input.dataset.field] = input.value;
  });

  const originalLabel = button.innerHTML;
  button.disabled = true;
  button.innerHTML = `<span class="spinner-border spinner-border-sm me-1"></span>Calculating...`;

  try {
    const resp = await fetch(`/api/calculate/${moduleKey}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const data = await resp.json();

    if (!resp.ok) {
      resultsDiv.innerHTML = `<div class="alert alert-danger mb-0">${data.error || "Calculation failed."}</div>`;
      return;
    }

    renderResultCards(resultsDiv, data.result);

    if (data.chart_image) {
      chartDiv.innerHTML = `<img src="data:image/png;base64,${data.chart_image}" class="img-fluid rounded border" alt="chart">`;
    } else {
      chartDiv.innerHTML = "";
    }
  } catch (err) {
    resultsDiv.innerHTML = `<div class="alert alert-danger mb-0">Request failed: ${err}</div>`;
  } finally {
    button.disabled = false;
    button.innerHTML = originalLabel;
  }
}
