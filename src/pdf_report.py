
from io import BytesIO
from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image,
)

from src.analytics import SalesAnalytics


class PDFReport:
    def __init__(self, analytics: SalesAnalytics):
        self.analytics = analytics
        self.styles = getSampleStyleSheet()

    def export(self, output_path: str | Path) -> Path:
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)

        document = SimpleDocTemplate(
            str(path),
            pagesize=A4,
            rightMargin=1.5 * cm,
            leftMargin=1.5 * cm,
            topMargin=1.5 * cm,
            bottomMargin=1.5 * cm,
        )

        story = []

        story.extend(self._build_header())
        story.extend(self._build_summary())
        story.extend(self._build_products_section())
        story.extend(self._build_sellers_section())
        story.extend(self._build_monthly_section())

        document.build(story)

        return path

    def _build_header(self):
        title_style = ParagraphStyle(
            "ReportTitle",
            parent=self.styles["Title"],
            alignment=TA_CENTER,
            textColor=colors.HexColor("#1F4E78"),
            fontSize=20,
            spaceAfter=8,
        )

        subtitle_style = ParagraphStyle(
            "ReportSubtitle",
            parent=self.styles["Normal"],
            alignment=TA_CENTER,
            textColor=colors.HexColor("#666666"),
            fontSize=10,
            spaceAfter=20,
        )

        return [
            Paragraph("Relatório Gerencial de Vendas", title_style),
            Paragraph(
                "Análise de desempenho comercial",
                subtitle_style,
            ),
        ]

    def _build_summary(self):
        summary = self.analytics.summary()

        data = [
            ["Indicador", "Resultado"],
            [
                "Faturamento Total",
                self._format_currency(summary["total_revenue"]),
            ],
            ["Total de Vendas", str(summary["total_sales"])],
            ["Unidades Vendidas", str(summary["total_units"])],
            [
                "Ticket Médio",
                self._format_currency(summary["average_ticket"]),
            ],
        ]

        return [
            Paragraph("Resumo Executivo", self.styles["Heading2"]),
            Spacer(1, 8),
            self._create_table(data),
            Spacer(1, 20),
        ]

    def _build_products_section(self):
        products = (
            self.analytics.df.groupby("produto")
            .agg(
                quantidade_vendida=("quantidade", "sum"),
                faturamento=("faturamento", "sum"),
            )
            .sort_values(
                by="faturamento",
                ascending=False,
            )
            .reset_index()
        )

        data = [
            ["Produto", "Unidades", "Faturamento"],
        ]

        for _, row in products.iterrows():
            data.append([
                str(row["produto"]),
                str(int(row["quantidade_vendida"])),
                self._format_currency(row["faturamento"]),
            ])

        chart = self._create_chart(
            labels=products["produto"].tolist(),
            values=products["faturamento"].tolist(),
            title="Faturamento por Produto",
            chart_type="bar",
        )

        return [
            Paragraph("Desempenho dos Produtos", self.styles["Heading2"]),
            Spacer(1, 8),
            self._create_table(data),
            Spacer(1, 12),
            Image(chart, width=16 * cm, height=8 * cm),
            Spacer(1, 20),
        ]

    def _build_sellers_section(self):
        sellers = self.analytics.sales_by_seller()

        data = [
            ["Vendedor", "Vendas", "Unidades", "Faturamento"],
        ]

        for _, row in sellers.iterrows():
            data.append([
                str(row["vendedor"]),
                str(int(row["vendas"])),
                str(int(row["unidades"])),
                self._format_currency(row["faturamento"]),
            ])

        chart = self._create_chart(
            labels=sellers["vendedor"].tolist(),
            values=sellers["faturamento"].tolist(),
            title="Faturamento por Vendedor",
            chart_type="bar",
        )

        return [
            Paragraph("Desempenho dos Vendedores", self.styles["Heading2"]),
            Spacer(1, 8),
            self._create_table(data),
            Spacer(1, 12),
            Image(chart, width=16 * cm, height=8 * cm),
            Spacer(1, 20),
        ]

    def _build_monthly_section(self):
        monthly = self.analytics.revenue_over_time()

        data = [
            ["Período", "Faturamento"],
        ]

        for _, row in monthly.iterrows():
            data.append([
                str(row["periodo"]),
                self._format_currency(row["faturamento"]),
            ])

        chart = self._create_chart(
            labels=monthly["periodo"].tolist(),
            values=monthly["faturamento"].tolist(),
            title="Evolução Mensal do Faturamento",
            chart_type="line",
        )

        return [
            Paragraph("Evolução Mensal", self.styles["Heading2"]),
            Spacer(1, 8),
            self._create_table(data),
            Spacer(1, 12),
            Image(chart, width=16 * cm, height=8 * cm),
        ]

    @staticmethod
    def _format_currency(value: float) -> str:
        formatted = f"{value:,.2f}"
        formatted = formatted.replace(",", "X").replace(".", ",").replace("X", ".")
        return f"R$ {formatted}"

    @staticmethod
    def _create_chart(
        labels: list,
        values: list,
        title: str,
        chart_type: str,
    ) -> BytesIO:
        figure, axis = plt.subplots(figsize=(9, 4))

        if chart_type == "line":
            axis.plot(labels, values, marker="o")
        else:
            axis.bar(labels, values)

        axis.set_title(title)
        axis.set_ylabel("Faturamento (R$)")
        axis.grid(axis="y", alpha=0.3)

        figure.autofmt_xdate(rotation=30)
        figure.tight_layout()

        image_buffer = BytesIO()
        figure.savefig(
            image_buffer,
            format="png",
            dpi=150,
            bbox_inches="tight",
        )
        plt.close(figure)

        image_buffer.seek(0)
        return image_buffer

    @staticmethod
    def _create_table(data: list) -> Table:
        table = Table(data, repeatRows=1)

        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F4E78")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 9),
            ("BOTTOMPADDING", (0, 0), (-1, 0), 10),
            ("TOPPADDING", (0, 0), (-1, 0), 10),
            ("BOTTOMPADDING", (0, 1), (-1, -1), 7),
            ("TOPPADDING", (0, 1), (-1, -1), 7),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.lightgrey),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ]))

        return table
