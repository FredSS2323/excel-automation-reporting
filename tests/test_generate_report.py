import logging
import generate_report
import pandas as pd

def test_main_success(monkeypatch, capsys):
    class FakeProcessor:
        def __init__(self, file_path, column_mapping=None):
            self.file_path = file_path
            self.column_mapping = column_mapping

        def load(self):
            return pd.DataFrame({
                "id_venda": [1, 2],
                "data": ["2026-01-01", "2026-01-02"],
                "produto": ["Produto A", "Produto B"],
                "categoria": ["Categoria A", "Categoria B"],
                "quantidade": [2, 3],
                "preco_unitario": [100.0, 500.0],
                "vendedor": ["João", "Maria"],
                "faturamento": [200.0, 1500.0],
            })


    class FakeAnalytics:
        def __init__(self, df):
            self.df = df

        def summary(self):
            return {
                "total_revenue": 1500.0,
                "total_sales": 2,
                "total_units": 5,
            }

    class FakeExcelExporter:
        def __init__(self, analytics):
            pass

        def export(self, output_path):
            return output_path

    class FakePDFReport:
        def __init__(self, analytics):
            pass

        def export(self, output_path):
            return output_path

    monkeypatch.setattr(
        generate_report,
        "ExcelProcessor",
        FakeProcessor,
    )
    monkeypatch.setattr(
        generate_report,
        "SalesAnalytics",
        FakeAnalytics,
    )
    monkeypatch.setattr(
        generate_report,
        "ExcelExporter",
        FakeExcelExporter,
    )
    monkeypatch.setattr(
        generate_report,
        "PDFReport",
        FakePDFReport,
    )

    result = generate_report.main([])

    captured = capsys.readouterr()

    assert result == 0
    assert "Processamento concluído!" in captured.out
    assert "Registros carregados: 2" in captured.out
    assert "sales_report.xlsx" in captured.out
    assert "sales_report.pdf" in captured.out


def test_main_handles_expected_error(monkeypatch, capsys):
    class FakeProcessor:
        def __init__(self, file_path, column_mapping=None):
            self.file_path = file_path
            self.column_mapping = column_mapping

        def load(self):
            raise FileNotFoundError(
                f"Arquivo não encontrado: {self.file_path}"
            )

    monkeypatch.setattr(
        generate_report,
        "ExcelProcessor",
        FakeProcessor,
    )

    result = generate_report.main([])

    captured = capsys.readouterr()

    assert result == 1
    assert "Arquivo não encontrado" in captured.err


def test_main_handles_unexpected_error(monkeypatch, capsys):
    class FakeProcessor:
        def __init__(self, file_path, column_mapping=None):
            self.file_path = file_path
            self.column_mapping = column_mapping

        def load(self):
            raise TypeError("Falha inesperada simulada")
            

    monkeypatch.setattr(
        generate_report,
        "ExcelProcessor",
        FakeProcessor,
    )

    result = generate_report.main([])

    captured = capsys.readouterr()

    assert result == 1
    assert "Erro inesperado" in captured.err
    assert "application.log" in captured.err
