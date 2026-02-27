# originally the logic lived in a file named "import csv.py"; spaces
# aren't allowed in module names so we renamed it to import_csv.py.  All of the
# program logic (loading, filtering, computing metrics, import/export) lives here.

import os
import pandas as pd

# make sure the CSV path is relative to this module's directory
CSV_PATH = os.path.join(os.path.dirname(__file__), "archivo.csv")


def load_data() -> pd.DataFrame:
    """Read the master CSV and return a DataFrame."""
    if not os.path.exists(CSV_PATH):
        # create empty structure if missing
        cols = ["id_estudiante", "carrera", "materia", "calificacion", "semestre", "año"]
        return pd.DataFrame(columns=cols)
    return pd.read_csv(CSV_PATH)


def save_data(df: pd.DataFrame) -> None:
    """Persist the provided DataFrame to the CSV file."""
    df.to_csv(CSV_PATH, index=False)


def filter_data(year: str | None = None, career: str | None = None) -> pd.DataFrame:
    """Return a filtered DataFrame according to year and/or career.

    - year: string value (e.g. '2023'). If None or empty, no year filter.
    - career: string, one of the carrera values or 'Todas las Carreras'.
    """
    df = load_data()
    if year:
        try:
            df = df[df["año"] == int(year)]
        except ValueError:
            pass
    if career and career != "Todas las Carreras":
        df = df[df["carrera"] == career]
    return df


def compute_metrics(df: pd.DataFrame) -> dict:
    """Compute dashboard metrics from a DataFrame."""
    metrics = {}
    if df.empty:
        metrics["average_grade"] = 0
        metrics["fail_rate"] = 0
        metrics["at_risk_count"] = 0
        metrics["worst_subjects"] = []
        metrics["trend"] = []
        metrics["best_careers"] = []
        return metrics

    metrics["average_grade"] = round(df["calificacion"].mean(), 2)
    total = len(df)
    fails = df[df["calificacion"] < 6.0]
    metrics["at_risk_count"] = len(fails)
    metrics["fail_rate"] = round((len(fails) / total) * 100, 2) if total > 0 else 0

    # subjects with most failures (as percentage of that subject in filtered df)
    if not fails.empty:
        counts = fails["materia"].value_counts()
        # calculate percentages relative to total rows of that materia
        subjects = []
        for materia, cnt in counts.items():
            total_materia = len(df[df["materia"] == materia])
            pct = round((cnt / total_materia) * 100, 2) if total_materia else 0
            subjects.append({"materia": materia, "percentage": pct})
        metrics["worst_subjects"] = subjects
    else:
        metrics["worst_subjects"] = []

    # trend by semester (average grade per semester)
    trend_df = df.groupby(["semestre", "año"])["calificacion"].mean().reset_index()
    # convert to list of dicts sorted by year then semester
    trend_df = trend_df.sort_values(["año", "semestre"])
    metrics["trend"] = trend_df.to_dict(orient="records")

    # best careers by average grade
    careers_df = df.groupby("carrera")["calificacion"].mean().reset_index()
    careers_df = careers_df.sort_values("calificacion", ascending=False)
    metrics["best_careers"] = careers_df.to_dict(orient="records")

    return metrics


def get_risk_cases(df: pd.DataFrame) -> pd.DataFrame:
    """Return the subset of the DataFrame that are at risk (grade < 6)."""
    return df[df["calificacion"] < 6.0]
