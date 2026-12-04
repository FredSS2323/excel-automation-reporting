import sys
from src.processor import ExcelProcessor
from src.analytics import SalesAnalytics
from src.excel_exporter import ExcelExporter
from src.pdf_report import PDFReport
from src.logger import setup_logger


logger = setup_logger()


def main() -> int:
    try:
        input_file = "data/sample_sales.xlsx"

        logger.info("Iniciando processamento...")
        logger.info("Arquivo de entrada: %s", input_file)

        print("Iniciando processamento...")

        # 1. Carregar e validar os dados
        logger.info("Carregando e validando planilha")

        processor = ExcelProcessor(input_file)
        df = processor.load()

        logger.info(
            "Planilha carregada com sucesso. Registros: %d",
            len(df),
        )

        print(f"Registros carregados: {len(df)}")

        # 2. Executar análises
        logger.info("Iniciando análises de vendas")

        analytics = SalesAnalytics(df)
        summary = analytics.summary()

        logger.info(
            "Análises concluídas. Faturamento: R$ %.2f",
            summary["total_revenue"],
        )

        print("\nResumo das vendas:")
        print(f"Faturamento: R$ {summary['total_revenue']:,.2f}")
        print(f"Total de vendas: {summary['total_sales']}")
        print(f"Unidades vendidas: {summary['total_units']}")

        # 3. Exportar Excel
        logger.info("Iniciando geração do relatório Excel")

        excel_exporter = ExcelExporter(analytics)
        excel_output = excel_exporter.export(
            "output/sales_report.xlsx"
        )

        logger.info("Relatório Excel gerado: %s", excel_output)

        print(f"\nExcel gerado: {excel_output}")

        # 4. Exportar PDF
        logger.info("Iniciando geração do relatório PDF")

        pdf_report = PDFReport(analytics)
        pdf_output = pdf_report.export(
            "output/sales_report.pdf"
        )

        logger.info("Relatório PDF gerado: %s", pdf_output)

        print(f"PDF gerado: {pdf_output}")

        logger.info("Processamento concluído com sucesso")

        print("\nProcessamento concluído!")

        return 0

    except (FileNotFoundError, ValueError, RuntimeError) as error:
        logger.error("Erro durante o processamento: %s", error)
        print(f"\nErro: {error}", file=sys.stderr)
        return 1

    except Exception:
        logger.exception("Erro inesperado durante a execução")
        print(
            "\nErro inesperado. Consulte logs/application.log.",
            file=sys.stderr,
        )
        return 1


if __name__ == "__main__":
    sys.exit(main())
