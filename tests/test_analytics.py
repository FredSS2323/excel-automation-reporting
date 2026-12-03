
import pandas as pd
import pytest

from src.analytics import SalesAnalytics


@pytest.fixture
def sales_df():

    return pd.DataFrame({
        "id_venda": [1, 2, 3, 4],
        "data": pd.to_datetime([
            "2026-01-10",
            "2026-01-15",
            "2026-02-10",
            "2026-02-20",
        ]),
        "produto": [
            "Notebook",
            "Mouse",
            "Notebook",
            "Teclado",
        ],
        "categoria": [
            "Informática",
            "Periféricos",
            "Informática",
            "Periféricos",
        ],
        "quantidade": [2, 5, 1, 3],
        "preco_unitario": [3500, 80, 3500, 150],
        "vendedor": [
            "Carlos",
            "Mariana",
            "Carlos",
            "Mariana",
        ],
        "faturamento": [7000, 400, 3500, 450],
    })


def test_summary(sales_df):

    analytics = SalesAnalytics(sales_df)

    result = analytics.summary()

    assert result["total_revenue"] == 11350
    assert result["total_sales"] == 4
    assert result["total_units"] == 11
    assert result["average_ticket"] == 2837.5


def test_top_products(sales_df):

    analytics = SalesAnalytics(sales_df)

    result = analytics.top_products()

    assert result.iloc[0]["produto"] == "Mouse"
    assert result.iloc[0]["quantidade_vendida"] == 5
    
def test_top_products_invalid_limit(sales_df):

    analytics = SalesAnalytics(sales_df)

    with pytest.raises(ValueError):
        analytics.top_products(0)


def test_revenue_by_product(sales_df):

    analytics = SalesAnalytics(sales_df)

    result = analytics.revenue_by_product()

    notebook = result[
        result["produto"] == "Notebook"
    ]

    assert notebook.iloc[0]["faturamento"] == 10500


def test_sales_by_seller(sales_df):

    analytics = SalesAnalytics(sales_df)

    result = analytics.sales_by_seller()

    assert result.iloc[0]["vendedor"] == "Carlos"
    assert result.iloc[0]["faturamento"] == 10500


def test_revenue_over_time(sales_df):

    analytics = SalesAnalytics(sales_df)

    result = analytics.revenue_over_time()

    assert len(result) == 2
    assert result.iloc[0]["periodo"] == "2026-01"
    assert result.iloc[0]["faturamento"] == 7400


def test_empty_dataframe():

    with pytest.raises(ValueError):
        SalesAnalytics(pd.DataFrame())


def test_missing_columns():

    df = pd.DataFrame({
        "produto": ["Notebook"],
    })

    with pytest.raises(ValueError, match="Colunas necessárias"):
        SalesAnalytics(df)
