
import pandas as pd
import pytest

from src.validator import validate_columns, validate_data


@pytest.fixture
def valid_sales():

    return pd.DataFrame({
        "id_venda": [1, 2],
        "data": ["2026-01-10", "2026-01-11"],
        "produto": ["Notebook", "Mouse"],
        "categoria": ["Informática", "Periféricos"],
        "quantidade": [2, 5],
        "preco_unitario": [3500.00, 80.00],
        "vendedor": ["Carlos", "Mariana"],
    })


def test_validate_columns_success(valid_sales):

    validate_columns(valid_sales)


def test_validate_columns_missing_column(valid_sales):

    df = valid_sales.drop(columns=["produto"])

    with pytest.raises(ValueError, match="Colunas obrigatórias"):
        validate_columns(df)


def test_validate_data_calculates_revenue(valid_sales):

    result = validate_data(valid_sales)

    assert "faturamento" in result.columns

    assert result["faturamento"].tolist() == [
        7000.00,
        400.00
    ]


def test_validate_data_invalid_date(valid_sales):

    valid_sales.loc[0, "data"] = "data-invalida"
    

    with pytest.raises(ValueError, match="registros inválidos"):
        validate_data(valid_sales)


def test_validate_data_negative_quantity(valid_sales):

    valid_sales.loc[0, "quantidade"] = -5

    with pytest.raises(ValueError, match="registros inválidos"):
        validate_data(valid_sales)


def test_validate_data_zero_price(valid_sales):

    valid_sales.loc[0, "preco_unitario"] = 0

    result = validate_data(valid_sales)

    assert result.loc[0, "faturamento"] == 0


def test_validate_data_does_not_modify_original(valid_sales):

    original = valid_sales.copy(deep=True)

    validate_data(valid_sales)

    pd.testing.assert_frame_equal(valid_sales, original)
