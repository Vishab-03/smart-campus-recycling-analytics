from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

class ReportExporter:
    """Exports analysis tables and a chart for review by the client."""

    def export(self, trend, summary, output_dir="reports"):
        output = Path(output_dir)
        output.mkdir(parents=True, exist_ok=True)
        trend.to_csv(output / "recycling_trend.csv", index=False)
        summary.to_csv(output / "country_summary.csv", index=False)

        top = summary.head(10).sort_values("average_recycling_measure")
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.barh(top["area"], top["average_recycling_measure"])
        ax.set_title("Top 10 areas by average recycling measure")
        ax.set_xlabel("Average reported measure (source unit)")
        ax.set_ylabel("Area")
        fig.tight_layout()
        fig.savefig(output / "recycling_summary.png", dpi=150)
        plt.close(fig)
        return output
