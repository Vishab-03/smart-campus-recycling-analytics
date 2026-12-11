from pathlib import Path

from flask import Flask, jsonify, render_template_string, request

from recycling_analytics.loader import DatasetLoader
from recycling_analytics.analysis import WasteAnalyzer

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "data" / "oecd_municipal_waste.csv"

data = DatasetLoader().load(DATASET_PATH)
analyzer = WasteAnalyzer(data)

PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Smart Campus Recycling Analytics</title>
</head>
<body>
    <h1>Smart Campus Recycling Analytics</h1>
    <p>Recycling data analysis dashboard</p>

    <h2>Dataset Overview</h2>
    <p>Total observations: {{ observations }}</p>
    <p>Areas analysed: {{ areas }}</p>

    <h2>Top Recycling Areas</h2>
    {{ table | safe }}

    <h2>Search for an Area</h2>
    <form method="get" action="/">
        <input type="text" name="q" placeholder="Enter area name">
        <button type="submit">Search</button>
    </form>

    {% if query %}
        <h3>Search results for: {{ query }}</h3>
        {{ search_table | safe }}
    {% endif %}
</body>
</html>
"""


@app.route("/", methods=["GET"])
def home():
    summary = analyzer.country_summary().head(10)
    query = request.args.get("q", "").strip()

    search_results = ""
    if query:
        results = analyzer.search_area(query).head(20)
        search_results = results.to_html(
            index=False,
            classes="data-table",
            border=0
        )

    return render_template_string(
        PAGE,
        observations=len(data),
        areas=data["area"].nunique(),
        table=summary.to_html(index=False, border=0),
        query=query,
        search_table=search_results
    )


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
