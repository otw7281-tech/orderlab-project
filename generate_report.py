from pathlib import Path

from orderlab.csv_report import revenue_from_csv

ROOT = Path(__file__).resolve().parent


def build_report(
    csv_path: Path = ROOT / "data" / "sample_orders.csv",
    out_dir: Path = ROOT / "site",
) -> Path:
    revenue = revenue_from_csv(csv_path)
    site = Path(out_dir)
    site.mkdir(parents=True, exist_ok=True)
    index = site / "index.html"
    index.write_text(
        f"<h1>OrderLab Report</h1><p>Revenue: {revenue:,} KRW</p>",
        encoding="utf-8",
    )
    return index


if __name__ == "__main__":
    print(build_report())
