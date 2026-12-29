#!/usr/bin/env python3
"""SQL Customer Cohort Retention & Revenue

SAMPLE / SYNTHETIC PORTFOLIO PROJECT — all data is invented for demonstration.
No real clients, employers, transactions or results are represented.

Author: Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
Run:    python sql_cohort_retention_revenue.py
Output: outputs/results.md and outputs/summary.csv
"""
import math
import re
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent
DATA_FILE = BASE / "data" / "sample_data.csv"


def load_data() -> pd.DataFrame:
    """Load the synthetic sample dataset shipped with this project."""
    return pd.read_csv(DATA_FILE)


def write_outputs(metrics: dict, summary: pd.DataFrame, notes: list) -> None:
    out = BASE / "outputs"
    out.mkdir(exist_ok=True)
    lines = ["# Results — SQL Customer Cohort Retention & Revenue", "",
             "> SAMPLE / SYNTHETIC DATA — computed by running the code on the",
             "> invented dataset in `data/sample_data.csv`. Not real company results.", "",
             "## Headline metrics", ""]
    for key, value in metrics.items():
        lines.append(f"- **{key}:** {value}")
    lines += ["", "## Interpretation", ""] + [f"- {n}" if not n.startswith("-") else n for n in notes]
    lines += ["", "Full detail: `outputs/summary.csv`.", ""]
    (out / "results.md").write_text("\n".join(lines), encoding="utf-8")
    summary.to_csv(out / "summary.csv", index=False)
    for key, value in metrics.items():
        print(f"{key}: {value}")


def analyse_sql_cohort_retention_revenue():
    df = load_data()

    import sqlite3
    con = sqlite3.connect(":memory:")
    df.to_sql("data", con, index=False)
    sql_text = (BASE / "queries.sql").read_text(encoding="utf-8")
    blocks = [b.strip() for b in sql_text.split("-- @query:") if b.strip()]
    rows, notes = [], ["Queries executed against the sample CSV loaded into SQLite; identical SQL logic ports to SQL Server/PostgreSQL with minor syntax changes."]
    for block in blocks:
        name, _, query = block.partition("\n")
        if "SELECT" not in query.upper():
            continue
        result = pd.read_sql_query(query.strip().rstrip(";"), con)
        rows.append({"query": name.strip(), "rows_returned": len(result),
                     "columns": ", ".join(result.columns),
                     "top_row": "; ".join(f"{c}={result.iloc[0][c]}" for c in result.columns) if len(result) else "no rows"})
        notes.append(f"Query '{name.strip()}' returned {len(result)} row(s). Top row: {rows[-1]['top_row']}")
    summary = pd.DataFrame(rows)
    metrics = {"Sample rows loaded": int(len(df)), "Queries executed": int(len(rows)),
               "Total rows returned": int(summary["rows_returned"].sum()),
               "Queries returning data": int((summary["rows_returned"] > 0).sum())}

    summary = summary.rename(columns={'query': 'cohort_query', 'columns': 'output_columns', 'top_row': 'headline_result'})
    return metrics, summary, notes


if __name__ == "__main__":
    _metrics, _summary, _notes = analyse_sql_cohort_retention_revenue()
    write_outputs(_metrics, _summary, _notes)
