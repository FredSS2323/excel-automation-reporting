
import pandas as pd


class SalesAnalytics:

    def __init__(self, df: pd.DataFrame):
        if df.empty:
            raise ValueError("Não existem dados para análise.")

        required_columns = {
            "data",
            "produto",
            "quantidade",
            "vendedor",
            "faturamento",
        }

        missing = required_columns - set(df.columns)

        if missing:
            raise ValueError(
                f"Colunas necessárias ausentes: {sorted(missing)}"
            )

        self.df = df.copy()

    def summary(self) -> dict:
        total_revenue = self.df["faturamento"].sum()
        total_sales = len(self.df)
        total_units = self.df["quantidade"].sum()

        average_ticket = (
            total_revenue / total_sales
            if total_sales > 0 else 0
        )

        return {
            "total_revenue": float(total_revenue),
            "total_sales": int(total_sales),
            "total_units": int(total_units),
            "average_ticket": float(average_ticket),
        }

    def top_products(self, limit: int = 5) -> pd.DataFrame:
        if limit <= 0:
            raise ValueError("O limite deve ser maior que zero.")

        return (
            self.df.groupby("produto")
            .agg(
                quantidade_vendida=("quantidade", "sum"),
                faturamento=("faturamento", "sum"),
            )
            .sort_values(
                by="quantidade_vendida",
                ascending=False
            )
            .head(limit)
            .reset_index()
        )

    def revenue_by_product(self) -> pd.DataFrame:
        return (
            self.df.groupby("produto")["faturamento"]
            .sum()
            .sort_values(ascending=False)
            .reset_index()
        )

    def sales_by_seller(self) -> pd.DataFrame:
        return (
            self.df.groupby("vendedor")
            .agg(
                vendas=("id_venda", "count"),
                faturamento=("faturamento", "sum"),
                unidades=("quantidade", "sum"),
            )
            .sort_values(
                by="faturamento",
                ascending=False
            )
            .reset_index()
        )

    def revenue_over_time(self) -> pd.DataFrame:
        result = (
            self.df.assign(
                periodo=self.df["data"].dt.to_period("M")
            )
            .groupby("periodo")["faturamento"]
            .sum()
            .reset_index()
        )

        result["periodo"] = result["periodo"].astype(str)

        return result
