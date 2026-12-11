import argparse
from recycling_analytics.loader import DatasetLoader
from recycling_analytics.analysis import WasteAnalyzer
from recycling_analytics.exporter import ReportExporter

def main():
    parser = argparse.ArgumentParser(
        description="Analyse OECD municipal waste and recycling data."
    )
    parser.add_argument("csv", help="Path to the downloaded OECD CSV export")
    parser.add_argument("--output", default="reports", help="Output folder")
    args = parser.parse_args()

    data = DatasetLoader().load(args.csv)
    analyzer = WasteAnalyzer(data)
    trend = analyzer.recycling_trend()
    summary = analyzer.country_summary()
    ReportExporter().export(trend, summary, args.output)

    print(f"Loaded {len(data):,} valid observations.")
    print(f"Areas analysed: {data['area'].nunique():,}")
    print(f"Years covered: {data['year'].min()}–{data['year'].max()}")
    print("\\nTop 10 areas by average recycling measure:")
    print(summary.head(10).to_string(index=False))
    print(f"\\nReports saved in: {args.output}")

if __name__ == "__main__":
    main()
