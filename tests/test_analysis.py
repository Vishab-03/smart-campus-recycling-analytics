import pandas as pd
import pytest
from recycling_analytics.analysis import WasteAnalyzer

@pytest.fixture
def sample_data():
    return pd.DataFrame([
        {"area": "Area A", "year": 2022, "measure": "Recycling", "value": 30.0, "unit": "%"},
        {"area": "Area A", "year": 2023, "measure": "Recycling", "value": 35.0, "unit": "%"},
        {"area": "Area B", "year": 2023, "measure": "Recycling", "value": 25.0, "unit": "%"},
        {"area": "Area A", "year": 2023, "measure": "Landfill", "value": 10.0, "unit": "%"},
    ])

def test_recycling_trend_excludes_non_recycling(sample_data):
    result = WasteAnalyzer(sample_data).recycling_trend()
    assert len(result) == 3
    assert "Landfill" not in result.columns

def test_country_summary_orders_highest_first(sample_data):
    result = WasteAnalyzer(sample_data).country_summary()
    assert result.iloc[0]["area"] == "Area A"

def test_search_area_is_case_insensitive(sample_data):
    result = WasteAnalyzer(sample_data).search_area("area b")
    assert set(result["area"]) == {"Area B"}

def test_search_area_rejects_blank_query(sample_data):
    with pytest.raises(ValueError):
        WasteAnalyzer(sample_data).search_area(" ")
