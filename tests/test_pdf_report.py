
from src.analytics import SalesAnalytics
from src.pdf_report import PDFReport


def test_export_creates_pdf(sales_df, tmp_path):
    analytics = SalesAnalytics(sales_df)
    report = PDFReport(analytics)

    output = tmp_path / "reports" / "sales_report.pdf"
    result = report.export(output)

    assert result.exists()
    assert result == output
    assert result.stat().st_size > 0


def test_export_generates_valid_pdf(sales_df, tmp_path):
    analytics = SalesAnalytics(sales_df)
    report = PDFReport(analytics)

    output = tmp_path / "sales_report.pdf"
    report.export(output)

    with open(output, "rb") as pdf_file:
        signature = pdf_file.read(5)

    assert signature == b"%PDF-"


def test_export_creates_parent_directory(sales_df, tmp_path):
    analytics = SalesAnalytics(sales_df)
    report = PDFReport(analytics)

    output = tmp_path / "nested" / "reports" / "sales.pdf"
    report.export(output)

    assert output.exists()
