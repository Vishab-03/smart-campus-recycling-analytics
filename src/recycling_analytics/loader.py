from pathlib import Path
import pandas as pd

COLUMN_ALIASES = {
    "area": ["area", "reference area", "ref_area", "country", "location"],
    "year": ["time_period", "time period", "year", "period"],
    "measure": ["measure", "indicator", "series"],
    "value": ["obs_value", "observation value", "value", "amount"],
    "unit": ["unit", "unit of measure", "unit_measure"],
}

def _find_column(columns, aliases):
    normalised = {str(c).strip().lower(): c for c in columns}
    for alias in aliases:
        if alias in normalised:
            return normalised[alias]
    return None

class DatasetLoader:
    """Loads and converts an OECD SDMX CSV export into a consistent schema."""

    REQUIRED = ("area", "year", "measure", "value")

    def load(self, path: str | Path) -> pd.DataFrame:
        path = Path(path)
        if not path.exists():
            raise FileNotFoundError(f"Dataset not found: {path}")
        raw = pd.read_csv(path)
        mapping = {
            key: _find_column(raw.columns, aliases)
            for key, aliases in COLUMN_ALIASES.items()
        }
        missing = [key for key in self.REQUIRED if mapping[key] is None]
        if missing:
            raise ValueError(
                "Could not identify required columns: " + ", ".join(missing) +
                ". Expected OECD CSV fields such as Reference area, Time period, "
                "Measure and Observation value."
            )

        data = pd.DataFrame({
            "area": raw[mapping["area"]].astype("string").str.strip(),
            "year": pd.to_numeric(raw[mapping["year"]], errors="coerce"),
            "measure": raw[mapping["measure"]].astype("string").str.strip(),
            "value": pd.to_numeric(raw[mapping["value"]], errors="coerce"),
            "unit": (
                raw[mapping["unit"]].astype("string").str.strip()
                if mapping["unit"] is not None else "Unknown"
            ),
        })
        data = data.dropna(subset=["area", "year", "measure", "value"])
        data["year"] = data["year"].astype(int)
        data = data[data["value"] >= 0].copy()
        if data.empty:
            raise ValueError("No usable non-negative observations were found.")
        return data
