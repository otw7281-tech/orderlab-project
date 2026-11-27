from pathlib import Path

from generate_report import build_report

SAMPLE = Path(__file__).resolve().parent.parent / "data" / "sample_orders.csv"


def test_build_report_creates_index(tmp_path):
    index = build_report(SAMPLE, tmp_path / "site")
    html = index.read_text(encoding="utf-8")
    assert index.name == "index.html"
    assert "OrderLab Report" in html
    assert "Revenue: 70,000 KRW" in html
