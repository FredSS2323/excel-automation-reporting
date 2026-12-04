
from src.processor import ExcelProcessor
from src.analytics import SalesAnalytics
from src.excel_exporter import ExcelExporter
from src.pdf_report import PDFReport


def main():
    input_file = "data/sample_sales.xlsx"

    print("Iniciando processamento...")

    # 1. Carregar e validar os dados
    processor = ExcelProcessor(input_file)
    df = processor.load()

    print(f"Registros carregados: {len(df)}")

    # 2. Executar análises
    analytics = SalesAnalytics(df)

    summary = analytics.summary()

    print("\nResumo das vendas:")
    print(f"Faturamento: R$ {summary['total_revenue']:,.2f}")
    print(f"Total de vendas: {summary['total_sales']}")
    print(f"Unidades vendidas: {summary['total_units']}")

    # 3. Exportar Excel
    excel_exporter = ExcelExporter(analytics)
    excel_output = excel_exporter.export(
        "output/sales_report.xlsx"
    )

    print(f"\nExcel gerado: {excel_output}")

    # 4. Exportar PDF
    pdf_report = PDFReport(analytics)
    pdf_output = pdf_report.export(
        "output/sales_report.pdf"
    )

    print(f"PDF gerado: {pdf_output}")

    print("\nProcessamento concluído!")


if __name__ == "__main__":
    main()
