
from pathlib import Path

import pandas as pd
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
from openpyxl.chart import BarChart, LineChart, Reference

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

        products = (
            self.analytics.df.groupby("produto")
            .agg(
                quantidade_vendida=("quantidade", "sum"),
                faturamento=("faturamento", "sum"),
            )
            .reset_index()
        )

        sellers = self.analytics.sales_by_seller()
        monthly = self.analytics.revenue_over_time()

        with pd.ExcelWriter(path, engine="openpyxl") as writer:
            summary_df.to_excel(
                writer, sheet_name="Resumo", index=False
            )
            products.to_excel(
                writer, sheet_name="Produtos", index=False
            )
            sellers.to_excel(
                writer, sheet_name="Vendedores", index=False
            )
            monthly.to_excel(
                writer, sheet_name="Evolucao Mensal", index=False
            )

            self._add_monthly_chart(
                writer.book["Evolucao Mensal"]
            )
            self._add_product_chart(
                writer.book["Produtos"]
            )
            self._add_seller_chart(
                writer.book["Vendedores"]
            )

            self._format_workbook(writer.book)

        return path

    def _add_monthly_chart(self, worksheet):
        chart = LineChart()
        chart.title = "Evolução do Faturamento Mensal"
        chart.style = 13
        chart.y_axis.title = "Faturamento (R$)"
        chart.x_axis.title = "Mês"
        chart.height = 9
        chart.width = 18

        data = Reference(
            worksheet,
            min_col=2,
            min_row=1,
            max_row=worksheet.max_row,
        )
        categories = Reference(
            worksheet,
            min_col=1,
            min_row=2,
            max_row=worksheet.max_row,
        )

        chart.add_data(data, titles_from_data=True)
        chart.set_categories(categories)

        worksheet.add_chart(chart, "D2")

    def _add_product_chart(self, worksheet):
        chart = BarChart()
        chart.type = "bar"
        chart.style = 10
        chart.title = "Faturamento por Produto"
        chart.x_axis.title = "Faturamento (R$)"
        chart.y_axis.title = "Produto"
        chart.height = 10
        chart.width = 18

        data = Reference(
            worksheet,
            min_col=3,
            min_row=1,
            max_row=worksheet.max_row,
        )
        categories = Reference(
            worksheet,
            min_col=1,
            min_row=2,
            max_row=worksheet.max_row,
        )

        chart.add_data(data, titles_from_data=True)
        chart.set_categories(categories)

        worksheet.add_chart(chart, "E2")

    def _add_seller_chart(self, worksheet):
        chart = BarChart()
        chart.type = "col"
        chart.style = 11
        chart.title = "Faturamento por Vendedor"
        chart.y_axis.title = "Faturamento (R$)"
        chart.x_axis.title = "Vendedor"
        chart.height = 10
        chart.width = 18

        data = Reference(
            worksheet,
            min_col=3,
            min_row=1,
            max_row=worksheet.max_row,
        )
        categories = Reference(
            worksheet,
            min_col=1,
            min_row=2,
            max_row=worksheet.max_row,
        )

        chart.add_data(data, titles_from_data=True)
        chart.set_categories(categories)

        worksheet.add_chart(chart, "F2")

    def _format_workbook(self, workbook):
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

            # Formatação monetária baseada no nome da coluna.
            for column in worksheet.iter_cols(
                min_row=1,
                max_row=worksheet.max_row,
            ):
                header = column[0].value

                if header in ("faturamento", "Valor"):
                    for cell in column[1:]:
                        if isinstance(cell.value, (int, float)):
                            cell.number_format = '"R$" #,##0.00'

            # Formatação específica dos indicadores monetários.
            if worksheet.title == "Resumo":
                for row in range(2, worksheet.max_row + 1):
                    indicator = worksheet.cell(row, 1).value

                    if indicator in ("Faturamento Total", "Ticket Médio"):
                        worksheet.cell(row, 2).number_format = '"R$" #,##0.00'
