"""
CSV export helper
-------------------
Builds a simple tabular CSV summary of the current simulation
results (session-stored) using pandas, for the Report page's
"Export to CSV" feature.
"""

import io
import pandas as pd


def build_csv(results: dict) -> str:
    """
    results: dict of {module_name: result_dict} stored in session.
    Flattens each module's numeric outputs into a single row per module.
    """
    rows = []
    for module_name, res in results.items():
        if not isinstance(res, dict):
            continue
        row = {"Module": module_name}
        for key, value in res.items():
            if isinstance(value, (int, float)):
                row[key] = value
        rows.append(row)

    df = pd.DataFrame(rows)
    buf = io.StringIO()
    df.to_csv(buf, index=False)
    return buf.getvalue()
