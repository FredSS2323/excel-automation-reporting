from src.processor import ExcelProcessor
from src.analytics import SalesAnalytics
from src.excel_exporter import ExcelExporter

processor = ExcelProcessor("data/sample_sales.xlsx")
df = processor.load()

analytics = SalesAnalytics(df)
exporter = ExcelExporter(analytics)

output = exporter.export("output/sales_report.xlsx")

print(f"Relatório gerado: {output}")