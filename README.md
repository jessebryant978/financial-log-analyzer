# Financial Log Analyzer

The **Financial Log Analyzer** is a Python-based command-line application that generates, parses, analyzes, and stores financial-style log data.
It is designed as a modular log-processing pipeline that separates data ingestion, parsing, storage, analysis, and presentation.

---

## Features

- Generate synthetic financial log files
- Parse raw log lines into structured dictionaries
- Analyze logs for metrics and statistics
- Store parsed logs in an append-only CSV history
- Display formatted CSV history in the terminal
- Perform historical analysis on CSV data:
  - Event trends per user
  - Average duration per service
  - Error counts per day
- Export analysis results to JSON

---

## Project Structure

financial-log-analyzer/
├── README.md
├── logs/ # Generated log files
├── financial_history.csv # Historical CSV log storage
└── src/
└── log_analyzer/
├── cli.py # CLI entry point
├── generator.py # Log generator
├── parser.py # Log line parser
├── logger.py # CSV history logger
├── analyzer.py # Live log analyzer
├── csv_analyzer.py # Historical CSV analyzer
├── formatter.py # Analysis output formatter
├── csv_formatter.py # CSV history formatter
├── exporter.py # JSON exporter
└── init.py

yaml
Code kopiëren

---

## Requirements

- Python 3.10 or higher
- Standard library only (no external dependencies)

---

## How to Run

> ⚠️ This project uses a `src/` layout.  
> All commands must be executed **from the `src` directory**.

```bash
cd "C:\Users\jesoh\OneDrive\Bureaublad\Python\Maand 2 - JSON, CSV, CLI TOOL\financial-log-analyzer"
cd src
ls 
pwd

python -m log_analyzer.cli generate logs/financial.log --lines 100
python -m log_analyzer.cli generate logs/financial.log --lines 500 --seed 42

python -m log_analyzer.cli analyze logs/financial.log
python -m log_analyzer.cli analyze logs/financial.log --json report.json

python -m log_analyzer.cli history
python -m log_analyzer.cli history --limit 10
python -m log_analyzer.cli stats