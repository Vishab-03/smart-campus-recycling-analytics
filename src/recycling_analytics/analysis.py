import pandas as pd

class WasteAnalyzer:
    """Performs reusable analysis operations on cleaned municipal-waste data."""

    def __init__(self, data: pd.DataFrame):
        self._data = data.copy()

    @property
    def data(self) -> pd.DataFrame:
        return self._data.copy()

    def recycling_trend(self) -> pd.DataFrame:
        mask = self._data["measure"].str.contains("recycl", case=False, na=False)
        result = self._data.loc[mask].copy()
        if result.empty:
            raise ValueError("No recycling measure was found in the selected dataset.")
        # Keep units separate so tonnes and percentages are never averaged together.
        return (
            result.groupby(["area", "year", "unit"], as_index=False)["value"]
            .mean()
            .rename(columns={"value": "recycling_measure"})
            .sort_values(["area", "unit", "year"])
        )

    def country_summary(self) -> pd.DataFrame:
        trend = self.recycling_trend()
        return (
            trend.groupby(["area", "unit"], as_index=False)
            .agg(
                average_recycling_measure=("recycling_measure", "mean"),
                latest_year=("year", "max"),
                observations=("year", "count"),
            )
            .sort_values("average_recycling_measure", ascending=False)
        )

    def search_area(self, query: str) -> pd.DataFrame:
        if not query or not query.strip():
            raise ValueError("Search text cannot be empty.")
        return self._data[
            self._data["area"].str.contains(query.strip(), case=False, na=False)
        ].copy()
