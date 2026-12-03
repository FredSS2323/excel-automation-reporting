
from pathlib import Path

import pandas as pd
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

from src.analytics import SalesAnalytics


class ExcelExporter:
    def __init__(self, analytics: SalesAnalytics):
        self.analytics = analytics

    def export(self, output_path: str | Path) -> Path:
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)

        summary = self.analytics.summary()

        summary_df = pd.DataFrame([
            {"Indicador": "Faturamento Total", "Valor": summary["total_revenue"]},
            {"Indicador": "Total de Vendas", "Valor": summary["total_sales"]},
            {"Indicador": "Unidades Vendidas", "Valor": summary["total_units"]},
            {"Indicador": "Ticket Médio", "Valor": summary["average_ticket"]},
        ])

        products = self.analytics.df.groupby("produto").agg(
            quantidade_vendida=("quantidade", "sum"),
            faturamento=("faturamento", "sum"),
        ).reset_index()

        sellers = self.analytics.sales_by_seller()
        monthly = self.analytics.revenue_over_time()

        with pd.ExcelWriter(path, engine="openpyxl") as writer:
            summary_df.to_excel(writer, sheet_name="Resumo", index=False)
            products.to_excel(writer, sheet_name="Produtos", index=False)
            sellers.to_excel(writer, sheet_name="Vendedores", index=False)
            monthly.to_excel(writer, sheet_name="Evolucao Mensal", index=False)

            self._format_workbook(writer.book)

        return path

    def _format_workbook(self, workbook) -> None:
        header_fill = PatternFill(
            fill_type="solid",
            fgColor="1F4E78",
        )
        header_font = Font(
            bold=True,
            color="FFFFFF",
        )

        for worksheet in workbook.worksheets:
            worksheet.freeze_panes = "A2"
            worksheet.auto_filter.ref = worksheet.dimensions

            for cell in worksheet[1]:
                cell.fill = header_fill
                cell.font = header_font
                cell.alignment = Alignment(horizontal="center")

            for column_cells in worksheet.columns:
                max_length = max(
                    len(str(cell.value or ""))
                    for cell in column_cells
                )
                column_letter = get_column_letter(
                    column_cells[0].column
                )
                worksheet.column_dimensions[column_letter].width = (
                    max_length + 4
                )

            for row in worksheet.iter_rows(min_row=2):
                for cell in row:
                    if cell.column > 1 and isinstance(
                        cell.value, (int, float)
                    ):
                        cell.alignment = Alignment(horizontal="right")

        for sheet_name in ["Resumo", "Produtos", "Vendedores", "Evolucao Mensal"]:
            worksheet = workbook[sheet_name]

            for row in worksheet.iter_rows(min_row=2):
                for cell in row:
                    if isinstance(cell.value, float):
                        cell.number_format = '"R$" #,##0.00'
