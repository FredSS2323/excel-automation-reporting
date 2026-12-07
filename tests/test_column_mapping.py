import pandas as pd
import pytest
from src.validator import normalize_columns, validate_data


@pytest.fixture
def sales_df():
    return pd.DataFrame({
        "Código": [1, 2],
        "Data da venda": ["2026-01-10", "2026-01-11"],
        "Item": ["Notebook", "Mouse"],
        "Departamento": ["Informática", "Periféricos"],
        "Qtd": [2, 3],
        "Valor unitário": [3500.00, 80.00],
        "Responsável": ["Carlos", "Mariana"],
    })


@pytest.fixture
def column_mapping():
    return {
        "id_venda": "Código",
        "data": "Data da venda",
        "produto": "Item",
        "categoria": "Departamento",
        "quantidade": "Qtd",
        "preco_unitario": "Valor unitário",
        "vendedor": "Responsável",
    }


def test_normalize_columns_complete_mapping(
    sales_df, column_mapping
):
    result = normalize_columns(sales_df, column_mapping)

    expected_columns = {
        "id_venda",
        "data",
        "produto",
        "categoria",
        "quantidade",
        "preco_unitario",
        "vendedor",
    }

    assert set(result.columns) == expected_columns


def test_normalize_columns_partial_mapping(sales_df):
    mapping = {
        "id_venda": "Código",
        "produto": "Item",
    }

    result = normalize_columns(sales_df, mapping)

    assert "id_venda" in result.columns
    assert "produto" in result.columns
    assert "Data da venda" in result.columns


def test_normalize_columns_missing_source(sales_df):
    mapping = {
        "id_venda": "Código inexistente",
    }

    with pytest.raises(ValueError, match="Colunas de origem ausentes"):
        normalize_columns(sales_df, mapping)


def test_normalize_columns_unknown_internal_column(sales_df):
    mapping = {
        "codigo_invalido": "Código",
    }

    with pytest.raises(ValueError, match="colunas desconhecidas"):
        normalize_columns(sales_df, mapping)


def test_normalize_columns_duplicate_source(sales_df):
    mapping = {
        "id_venda": "Código",
        "produto": "Código",
    }

    with pytest.raises(ValueError, match="mesma coluna de origem"):
        normalize_columns(sales_df, mapping)


def test_normalize_columns_invalid_source_name(sales_df):
    mapping = {
        "id_venda": "   ",
    }

    with pytest.raises(ValueError, match="Nome externo inválido"):
        normalize_columns(sales_df, mapping)


def test_validate_data_with_column_mapping(
    sales_df, column_mapping
):
    result = validate_data(sales_df, column_mapping)

    assert "faturamento" in result.columns
    assert result["faturamento"].tolist() == [7000.00, 240.00]
    assert pd.api.types.is_datetime64_any_dtype(result["data"])
