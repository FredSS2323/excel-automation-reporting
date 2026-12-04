# Excel Automation & Reporting

A Python-based automation tool for processing sales data, generating business analytics, and exporting professional reports in Excel and PDF formats.

The project demonstrates data processing, validation, analytics, report generation, automated testing, and modular software architecture.

## Features

- Excel spreadsheet ingestion using Pandas.
- Input data validation and error handling.
- Automated sales data processing.
- Sales performance analytics.
- Revenue analysis by product.
- Sales performance by salesperson.
- Monthly revenue tracking.
- Excel report generation with formatted worksheets and charts.
- PDF report generation with tables and visualizations.
- Automated tests using Pytest.
- Structured application logging to console and file
- Centralized exception handling
- Automated unit and integration tests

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
├── data/
│   └── sample_sales.xlsx
├── output/
├── screenshots/
├── src/
│   ├── __init__.py
│   ├── validator.py
│   ├── data_generator.py
│   ├── processor.py
│   ├── analytics.py
│   ├── excel_exporter.py
│   └── pdf_report.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_validator.py
│   ├── test_processor.py
│   ├── test_analytics.py
│   ├── test_excel_exporter.py
│   └── test_pdf_report.py
├── generate_report.py
├── requirements.txt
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

Make sure the input spreadsheet exists at:

```text
data/sample_sales.xlsx
```

Run the application:

```bash
python generate_report.py
```

The application will:

1. Load the Excel spreadsheet.
2. Validate the input data.
3. Process sales information.
4. Calculate business metrics.
5. Generate an Excel report.
6. Generate a PDF report.

Generated reports will be available in:

```text
output/
├── sales_report.xlsx
└── sales_report.pdf
```

## Analytics

The application calculates relevant sales indicators, including:

- Total revenue.
- Number of sales.
- Total units sold.
- Average sales ticket.
- Revenue by product.
- Sales performance by salesperson.
- Monthly revenue evolution.

## Automated Tests

The project uses Pytest for automated testing.

Run the complete test suite:

```bash
python -m pytest -v
```

The project includes 35 automated tests covering:

- Data validation
- Excel processing
- Sales analytics
- Excel report generation
- PDF report generation
- Application logging
- Application integration

## Architecture

The project follows a modular architecture, separating responsibilities into dedicated components:

- `validator.py`: validates input data and required columns.
- `data_generator.py`: generates sample sales data.
- `processor.py`: loads and processes Excel spreadsheets.
- `analytics.py`: calculates sales metrics and aggregations.
- `excel_exporter.py`: generates formatted Excel reports.
- `pdf_report.py`: generates PDF reports.
- `generate_report.py`: coordinates the complete execution workflow.

Both report exporters consume the same analytics layer, avoiding duplicated business calculations.

## Screenshots

### Excel Reports

#### Summary
![Excel Summary](screenshots/excel-summary.png)

#### Products
![Excel Products](screenshots/excel-products.png)

#### Salespeople
![Excel Sellers](screenshots/excel-sellers.png)

#### Monthly Revenue
![Monthly Revenue](screenshots/excel-monthly.png)


## Roadmap

- [x] Excel data ingestion.
- [x] Data validation.
- [x] Sales analytics.
- [x] Excel report generation.
- [x] PDF report generation.
- [x] Automated test suite.
- [x] Add report customization options.
- [x] Add configurable input and output paths.
- [x] Improve reporting visualizations.
- [x] Add logging and execution history.

## Disclaimer

This project uses fictional sales data for demonstration and educational purposes.

## License

This project is licensed under the MIT License.
See the [LICENSE](LICENSE) file for details.