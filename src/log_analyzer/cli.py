import argparse
import csv
import os

from log_analyzer.generator import generate_logs
from log_analyzer.parser import parse_log_line
from log_analyzer.analyzer import analyze_logs
from log_analyzer.formatter import (
    format_analysis,
    format_csv_analysis,
)
from log_analyzer.exporter import export_to_json
from log_analyzer.logger import log_to_csv
from log_analyzer.csv_formatter import format_csv_rows
from log_analyzer.csv_analyzer import analyze_csv_history

CSV_LOG_FILE = "financial_history.csv"


def main():
    parser = argparse.ArgumentParser(
        description="Financial Log Analyzer"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # --------------------------------------------------
    # GENERATE
    # --------------------------------------------------
    gen_parser = subparsers.add_parser(
        "generate",
        help="Generate financial logs"
    )
    gen_parser.add_argument(
        "output",
        help="Output log file (e.g. logs/financial.log)"
    )
    gen_parser.add_argument(
        "--lines",
        type=int,
        default=1000,
        help="Number of log lines to generate"
    )
    gen_parser.add_argument(
        "--seed",
        type=int,
        help="Random seed (for reproducible logs)"
    )

    # --------------------------------------------------
    # ANALYZE (live logfile → analyse + CSV logging)
    # --------------------------------------------------
    analyze_parser = subparsers.add_parser(
        "analyze",
        help="Analyze a log file and append results to CSV history"
    )
    analyze_parser.add_argument(
        "logfile",
        help="Log file to analyze"
    )
    analyze_parser.add_argument(
        "--json",
        help="Export analysis to JSON file"
    )

    # --------------------------------------------------
    # HISTORY (formatted CSV view)
    # --------------------------------------------------
    history_parser = subparsers.add_parser(
        "history",
        help="Show formatted CSV log history"
    )
    history_parser.add_argument(
        "--limit",
        type=int,
        default=20,
        help="Number of rows to show"
    )

    # --------------------------------------------------
    # STATS (CSV HISTORICAL ANALYSIS)
    # --------------------------------------------------
    subparsers.add_parser(
        "stats",
        help="Analyze historical CSV data (trends, averages, errors)"
    )

    args = parser.parse_args()

    # --------------------------------------------------
    # COMMAND HANDLING
    # --------------------------------------------------
    if args.command == "generate":
        generate_logs(
            path=args.output,
            lines=args.lines,
            seed=args.seed
        )
        print(f"✔ Generated {args.lines} log lines in {args.output}")

    elif args.command == "analyze":
        parsed_logs = []

        try:
            with open(args.logfile, "r", encoding="utf-8") as f:
                for line in f:
                    entry = parse_log_line(line)
                    if entry:
                        parsed_logs.append(entry)
        except FileNotFoundError:
            print(f"❌ Log file not found: {args.logfile}")
            return

        # Log parsed entries to CSV history
        log_to_csv(parsed_logs)

        # Analyze current logfile
        report = analyze_logs(parsed_logs)
        print(format_analysis(report))

        if args.json:
            export_to_json(report, args.json)
            print(f"\n✔ Analysis exported to JSON: {args.json}")

    elif args.command == "history":
        if not os.path.exists(CSV_LOG_FILE):
            print("❌ No CSV history found.")
            return

        with open(CSV_LOG_FILE, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            rows = list(reader)

        print(format_csv_rows(rows, limit=args.limit))

    elif args.command == "stats":
        if not os.path.exists(CSV_LOG_FILE):
            print("❌ No CSV history found.")
            return

        with open(CSV_LOG_FILE, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            rows = list(reader)

        report = analyze_csv_history(rows)
        print(format_csv_analysis(report))


if __name__ == "__main__":
    main()