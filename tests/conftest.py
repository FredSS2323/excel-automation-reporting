
import pandas as pd
import pytest


@pytest.fixture
def sales_df():
    return pd.DataFrame({
        "id_venda": [1, 2, 3, 4],
        "data": pd.to_datetime([
            "2026-01-10",
            "2026-01-15",
            "2026-02-05",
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
        "preco_unitario": [3500.0, 80.0, 3500.0, 150.0],
        "vendedor": [
            "Carlos",
            "Mariana",
            "Carlos",
            "João",
        ],
        "faturamento": [7000.0, 400.0, 3500.0, 450.0],
    })
