# Excel Automation & Reporting

A Python-based automation tool for processing sales data, generating business analytics, and exporting professional reports in Excel and PDF formats.

The project demonstrates data processing, input validation, configurable column mapping, business analytics, report generation, automated testing, and modular software architecture.

## Features

- Excel spreadsheet ingestion using Pandas.
- Input data validation and error handling.
- Configurable input and output paths.
- Customizable column mapping through JSON configuration.
- Automated sales data processing.
- Sales performance analytics.
- Revenue analysis by product.
- Sales performance by salesperson.
- Monthly revenue tracking.
- Excel report generation with formatted worksheets and charts.
- PDF report generation with tables and visualizations.
- Structured application logging to console and file.
- Centralized exception handling.
- Automated unit and integration tests.

## Technologies

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data processing and analysis |
| OpenPyXL | Excel file manipulation and charts |
| Matplotlib | Data visualization |
| ReportLab | PDF report generation |
| Pytest | Automated testing |

## Project Structure

```text
excel-automation-reporting/
├── config/
├── data/
│   └── sample_sales.xlsx
├── output/
│   └── .gitkeep
├── screenshots/
│   ├── excel-summary.png
│   ├── excel-products.png
│   ├── excel-sellers.png
│   ├── excel-monthly.png
│   └── pdf-report.png
├── src/
│   ├── __init__.py
│   ├── validator.py
│   ├── data_generator.py
│   ├── processor.py
│   ├── analytics.py
│   ├── excel_exporter.py
│   ├── pdf_report.py
│   └── logger.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_validator.py
│   ├── test_column_mapping.py
│   ├── test_processor.py
│   ├── test_analytics.py
│   ├── test_excel_exporter.py
│   ├── test_pdf_report.py
│   ├── test_logger.py
│   └── test_generate_report.py
├── generate_report.py
├── requirements.txt
├── LICENSE
└── README.md
```

## Requirements

- Python 3.10 or higher
- pip

## Installation

Clone the repository:

```bash
git clone git@github.com:FredSS2323/excel-automation-reporting.git
cd excel-automation-reporting
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate it:

**Linux / macOS**

```bash
source .venv/bin/activate
```

**Windows**

```powershell
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Default execution

Make sure the input spreadsheet exists at:

```text
data/sample_sales.xlsx
```

Run the application:

```bash
python generate_report.py
```

### Custom input and output paths

You can specify a different input spreadsheet and output directory:

```bash
python generate_report.py \
    --input data/my_sales.xlsx \
    --output output/custom
```

### Configurable column mapping

The application supports custom spreadsheet headers through a JSON configuration file.

This allows the tool to process spreadsheets with different column names without modifying the application source code.

Example configuration:

```json
{
    "id_venda": "Código",
    "data": "Data da venda",
    "produto": "Item",
    "categoria": "Departamento",
    "quantidade": "Qtd",
    "preco_unitario": "Valor unitário",
    "vendedor": "Responsável"
}
```

The JSON keys represent the application's internal column names, while the values represent the corresponding headers in the input spreadsheet.

Execute the application with the custom mapping:

```bash
python generate_report.py \
    --input data/vendas_cliente.xlsx \
    --output output/cliente \
    --columns-config config/columns.json
```

### Command-line options

| Argument | Description |
|---|---|
| `--input` | Path to the input Excel spreadsheet |
| `--output` | Directory where reports will be saved |
| `--columns-config` | JSON file containing the column mapping |
| `--help` | Display available command-line options |

### Generated reports

The application generates two reports:

```text
output/
├── sales_report.xlsx
└── sales_report.pdf
```

The application workflow:

1. Loads the Excel spreadsheet.
2. Validates the input data.
3. Applies the configured column mapping, when provided.
4. Processes sales information.
5. Calculates business metrics.
6. Generates the Excel report.
7. Generates the PDF report.

## Analytics

The application calculates relevant sales indicators, including:

- Total revenue.
- Number of sales.
- Total units sold.
- Average sales ticket.
- Revenue by product.
- Sales performance by salesperson.
- Monthly revenue evolution.

Both report exporters consume the same analytics layer, avoiding duplicated business calculations.

## Automated Tests

The project uses Pytest for automated testing.

Run the complete test suite:

```bash
python -m pytest -v
```

**42 automated tests** cover:

- Data validation.
- Column mapping.
- Excel processing.
- Sales analytics.
- Excel report generation.
- PDF report generation.
- Application logging.
- Application integration and error handling.

## Architecture

The project follows a modular architecture, separating responsibilities into dedicated components:

- `validator.py`: validates input data and required columns.
- `data_generator.py`: generates sample sales data.
- `processor.py`: loads and processes Excel spreadsheets.
- `analytics.py`: calculates sales metrics and aggregations.
- `excel_exporter.py`: generates formatted Excel reports.
- `pdf_report.py`: generates PDF reports.
- `logger.py`: configures application logging.
- `generate_report.py`: coordinates the complete execution workflow.

The separation of responsibilities makes the application easier to maintain, test, and extend.

## Screenshots

### Excel Reports

**Summary**

![Excel Summary](screenshots/excel-summary.png)

**Products**

![Excel Products](screenshots/excel-products.png)

**Salespeople**

![Excel Sellers](screenshots/excel-sellers.png)

**Monthly Revenue**

![Monthly Revenue](screenshots/excel-monthly.png)


## Roadmap

- [x] Excel data ingestion.
- [x] Data validation.
- [x] Configurable column mapping.
- [x] Sales analytics.
- [x] Excel report generation.
- [x] PDF report generation.
- [x] Automated test suite.
- [x] Configurable input and output paths.
- [x] Reporting visualizations.
- [x] Application logging.
- [x] Centralized exception handling.

## Disclaimer

This project uses fictional sales data for demonstration and educational purposes.

## License

This project is licensed under the MIT License.

See the [LICENSE](LICENSE) file for details.