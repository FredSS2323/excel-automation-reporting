# Excel Automation & Reporting

**Automated sales data processing, analytics and report generation using Python.**

## Overview

Excel Automation & Reporting is a Python application designed to automate spreadsheet processing, validate sales data, generate business insights and export structured reports.

The project aims to reduce manual spreadsheet work and provide a reusable reporting solution for small businesses and professionals.

## Features

### Implemented

- Excel spreadsheet ingestion.
- Data validation and integrity checks.
- Automatic revenue calculation.
- Sales analytics and business indicators.
- Product performance analysis.
- Salesperson performance analysis.
- Monthly revenue aggregation.
- Excel report generation.
- Native Excel charts.
- Automated tests with Pytest.

### Planned

- PDF report generation.
- Command-line interface (CLI).
- Configurable input and output paths.
- Logging and improved error reporting.
- Additional analytics and reporting options.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application |
| Pandas | Data processing and analytics |
| OpenPyXL | Excel reading, writing and charts |
| ReportLab | PDF report generation (planned) |
| Pytest | Automated testing |
| Matplotlib | Data visualization (planned) |

## Project Structure

```text
excel-automation-reporting/
├── src/
│   ├── validator.py
│   ├── data_generator.py
│   ├── processor.py
│   ├── analytics.py
│   └── excel_exporter.py
├── data/
│   └── sample_sales.xlsx
├── output/
├── tests/
│   ├── conftest.py
│   ├── test_validator.py
│   ├── test_processor.py
│   ├── test_analytics.py
│   └── test_excel_exporter.py
├── screenshots/
├── requirements.txt
├── generate_report.py
└── README.md
```

## Installation

Clone the repository:

```bash
git clone git@github.com:FredSS2323/excel-automation-reporting.git
cd excel-automation-reporting
```

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Generate sample sales data:

```bash
python -m src.data_generator
```

Generate an Excel report:

```bash
python generate_report.py
```

The generated report will be available at:

```text
output/sales_report.xlsx
```

## Automated Tests

Run the test suite:

```bash
python -m pytest -v
```

Current test coverage includes:

- Data validation.
- Excel processing.
- Sales analytics.
- Excel report generation.
- Excel chart creation.

**Current test suite: 25 passing tests.**

## Architecture

The application follows a modular structure with clear separation of responsibilities:

- `validator.py`: validates incoming spreadsheet data.
- `processor.py`: handles Excel file ingestion.
- `analytics.py`: calculates sales metrics and business insights.
- `excel_exporter.py`: generates formatted Excel reports and charts.
- `data_generator.py`: creates reproducible sample datasets.

## Roadmap

- [x] Project structure and environment setup.
- [x] Sample data generation.
- [x] Data validation.
- [x] Excel processing.
- [x] Sales analytics.
- [x] Excel report generation.
- [x] Excel charts.
- [ ] PDF report generation.
- [ ] CLI interface.
- [ ] Final documentation and screenshots.

## Disclaimer

This project uses fictional sales data for development, demonstration and testing purposes.

## License

License to be defined.