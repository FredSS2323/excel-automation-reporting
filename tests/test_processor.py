
import pandas as pd
import pytest

from src.processor import ExcelProcessor


@pytest.fixture
def valid_excel(tmp_path):

    file_path = tmp_path / "sales.xlsx"

    df = pd.DataFrame({
        "id_venda": [1, 2],
        "data": ["2026-01-10", "2026-01-11"],
        "produto": ["Notebook", "Mouse"],
        "categoria": ["Informática", "Periféricos"],
        "quantidade": [2, 5],
        "preco_unitario": [3500.00, 80.00],
        "vendedor": ["Carlos", "Mariana"],
    })

    df.to_excel(file_path, index=False)

    return file_path


def test_load_excel_success(valid_excel):

    processor = ExcelProcessor(valid_excel)

    result = processor.load()

    assert isinstance(result, pd.DataFrame)
    assert len(result) == 2
    assert "faturamento" in result.columns


def test_load_file_not_found(tmp_path):

    file_path = tmp_path / "inexistente.xlsx"

    processor = ExcelProcessor(file_path)

    with pytest.raises(FileNotFoundError):
        processor.load()


def test_load_empty_excel(tmp_path):

    file_path = tmp_path / "empty.xlsx"

    pd.DataFrame().to_excel(file_path, index=False)

    processor = ExcelProcessor(file_path)

    with pytest.raises(ValueError, match="não possui registros"):
        processor.load()


def test_load_invalid_excel(tmp_path):

    file_path = tmp_path / "invalid.xlsx"

    file_path.write_text("Isso não é um Excel válido.")

    processor = ExcelProcessor(file_path)

    with pytest.raises(RuntimeError):
        processor.load()


def test_load_excel_invalid_data(tmp_path):

    file_path = tmp_path / "invalid_data.xlsx"

    df = pd.DataFrame({
        "id_venda": [1],
        "data": ["data-invalida"],
        "produto": ["Notebook"],
        "categoria": ["Informática"],
        "quantidade": [2],
        "preco_unitario": [3500.00],
        "vendedor": ["Carlos"],
    })

    df.to_excel(file_path, index=False)

    processor = ExcelProcessor(file_path)

    with pytest.raises(ValueError, match="registros inválidos"):
        processor.load()
