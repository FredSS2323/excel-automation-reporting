
import pandas as pd
from openpyxl import load_workbook

from src.analytics import SalesAnalytics
from src.excel_exporter import ExcelExporter


def test_export_creates_file(sales_df, tmp_path):
    analytics = SalesAnalytics(sales_df)
    exporter = ExcelExporter(analytics)

    output = tmp_path / "reports" / "sales_report.xlsx"
    result = exporter.export(output)

    assert result.exists()
    assert result == output


def test_export_creates_expected_sheets(sales_df, tmp_path):
    analytics = SalesAnalytics(sales_df)
    exporter = ExcelExporter(analytics)

    output = tmp_path / "report.xlsx"
    exporter.export(output)

    workbook = load_workbook(output)

    assert workbook.sheetnames == [
        "Resumo",
        "Produtos",
        "Vendedores",
        "Evolucao Mensal",
    ]


def test_export_contains_summary_metrics(sales_df, tmp_path):
    analytics = SalesAnalytics(sales_df)
    exporter = ExcelExporter(analytics)

    output = tmp_path / "report.xlsx"
    exporter.export(output)

    workbook = load_workbook(output, data_only=True)
    worksheet = workbook["Resumo"]

    indicators = [
        worksheet.cell(row=row, column=1).value
        for row in range(2, 6)
    ]

    assert "Faturamento Total" in indicators
    assert "Total de Vendas" in indicators
    assert "Ticket Médio" in indicators


def test_export_formats_headers(sales_df, tmp_path):
    analytics = SalesAnalytics(sales_df)
    exporter = ExcelExporter(analytics)

    output = tmp_path / "report.xlsx"
    exporter.export(output)

    workbook = load_workbook(output)
    worksheet = workbook["Resumo"]

    assert worksheet["A1"].font.bold is True
    assert worksheet.freeze_panes == "A2"


def test_export_creates_charts(sales_df, tmp_path):
    analytics = SalesAnalytics(sales_df)
    exporter = ExcelExporter(analytics)

    output = tmp_path / "report.xlsx"
    exporter.export(output)

    workbook = load_workbook(output)

    assert len(workbook["Evolucao Mensal"]._charts) == 1
    assert len(workbook["Produtos"]._charts) == 1
    assert len(workbook["Vendedores"]._charts) == 1
    
