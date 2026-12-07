import sys
import json
import argparse
from pathlib import Path
from src.processor import ExcelProcessor
from src.analytics import SalesAnalytics
from src.excel_exporter import ExcelExporter
from src.pdf_report import PDFReport
from src.logger import setup_logger


logger = setup_logger()


def parse_arguments(argv=None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Automação de relatórios de vendas em Excel e PDF."
    )

    parser.add_argument(
        "--input",
        type=Path,
        default=Path("data/sample_sales.xlsx"),
        help="Caminho da planilha de entrada.",
    )

    parser.add_argument(
        "--output",
        type=Path,
        default=Path("output"),
        help="Diretório onde os relatórios serão salvos.",
    )

    parser.add_argument(
        "--columns-config",
        type=Path,
        default=None,
        help="Arquivo JSON com o mapeamento das colunas.",
    )

    return parser.parse_args(argv)


def load_column_mapping(config_path: Path | None) -> dict | None:
    if config_path is None:
        return None

    try:
        with config_path.open("r", encoding="utf-8") as file:
            mapping = json.load(file)

    except json.JSONDecodeError as error:
        raise ValueError(
            f"Arquivo JSON de configuração inválido: {error}"
        ) from error

    if not isinstance(mapping, dict):
        raise ValueError(
            "A configuração das colunas deve ser um objeto JSON."
        )

    if not mapping:
        raise ValueError(
            "O arquivo de configuração não possui mapeamentos."
        )

    return mapping


def main(argv=None) -> int:
    args = parse_arguments(argv)

    try:
        input_file = args.input
        output_dir = args.output

        column_mapping = load_column_mapping(args.columns_config)

        output_dir.mkdir(parents=True, exist_ok=True)

        logger.info("Iniciando processamento...")
        logger.info("Arquivo de entrada: %s", input_file)
        logger.info("Diretório de saída: %s", output_dir)

        if args.columns_config:
            logger.info(
                "Configuração de colunas: %s",
                args.columns_config,
            )

        print("Iniciando processamento...")

        # 1. Carregar e validar os dados
        logger.info("Carregando e validando planilha")

        processor = ExcelProcessor(
            input_file,
            column_mapping=column_mapping,
        )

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
            str(output_dir / "sales_report.xlsx")
        )

        logger.info("Relatório Excel gerado: %s", excel_output)

        print(f"\nExcel gerado: {excel_output}")

        # 4. Exportar PDF
        logger.info("Iniciando geração do relatório PDF")

        pdf_report = PDFReport(analytics)
        pdf_output = pdf_report.export(
            str(output_dir / "sales_report.pdf")
        )

        logger.info("Relatório PDF gerado: %s", pdf_output)

        print(f"PDF gerado: {pdf_output}")

        logger.info("Processamento concluído com sucesso")

        print("\nProcessamento concluído!")

        return 0

    except (FileNotFoundError, ValueError, RuntimeError, OSError) as error:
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
