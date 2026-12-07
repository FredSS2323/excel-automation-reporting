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



def normalize_columns(
    df: pd.DataFrame,
    column_mapping: dict[str, str] | None = None,
) -> pd.DataFrame:
    if not column_mapping:
        return df.copy()

    unknown_columns = set(column_mapping) - set(REQUIRED_COLUMNS)

    if unknown_columns:
        raise ValueError(
            f"Mapeamento contém colunas desconhecidas: "
            f"{sorted(unknown_columns)}"
        )

    for canonical, external in column_mapping.items():
        if not isinstance(external, str) or not external.strip():
            raise ValueError(
                f"Nome externo inválido para a coluna '{canonical}'."
            )

    mapped_columns = list(column_mapping.values())

    if len(mapped_columns) != len(set(mapped_columns)):
        raise ValueError(
            "Uma mesma coluna de origem não pode ser "
            "associada a múltiplas colunas internas."
        )

    missing = set(mapped_columns) - set(df.columns)

    if missing:
        raise ValueError(
            f"Colunas de origem ausentes na planilha: {sorted(missing)}"
        )

    normalized_df = df.rename(
        columns={
            external: canonical
            for canonical, external in column_mapping.items()
        }
    )

    if normalized_df.columns.duplicated().any():
        raise ValueError(
            "O mapeamento gerou nomes de colunas duplicados."
        )

    return normalized_df



def validate_data(
    df: pd.DataFrame,
    column_mapping: dict[str, str] | None = None,
) -> pd.DataFrame:
    df = normalize_columns(df, column_mapping)

    validate_columns(df)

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
