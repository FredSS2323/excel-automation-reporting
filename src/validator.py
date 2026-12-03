import pandas as pd

REQUIRED_COLUMNS = [
    "id_venda",
    "data",
    "produto",
    "categoria",
    "quantidade",
    "preco_unitario",
    "vendedor",
]


def validate_columns(df: pd.DataFrame) -> None:
    missing = set(REQUIRED_COLUMNS) - set(df.columns)

    if missing:
        raise ValueError(
            f"Colunas obrigatórias ausentes: {sorted(missing)}"
        )


def validate_data(df: pd.DataFrame) -> pd.DataFrame:
    validate_columns(df)

    df = df.copy()

    df["data"] = pd.to_datetime(
        df["data"],
        format="%Y-%m-%d",
        errors="coerce"
)

    df["quantidade"] = pd.to_numeric(
        df["quantidade"],
        errors="coerce"
    )

    df["preco_unitario"] = pd.to_numeric(
        df["preco_unitario"],
        errors="coerce"
    )

    invalid = (
        df["data"].isna()
        | df["quantidade"].isna()
        | df["preco_unitario"].isna()
        | (df["quantidade"] <= 0)
        | (df["preco_unitario"] < 0)
    )

    if invalid.any():
        raise ValueError(
            f"Foram encontrados {invalid.sum()} registros inválidos."
        )

    if df["produto"].isna().any():
        raise ValueError("Existem produtos sem identificação.")

    df["faturamento"] = (
        df["quantidade"] * df["preco_unitario"]
    )

    return df
