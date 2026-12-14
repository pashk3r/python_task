import argparse

from pathlib import Path

from src.sql_executor import SQLExecutor
from src.analytical_queries import Report
from src.data_loader import DataLoader
from src.database_connection import Connection
from src.exporters import JsonExporter, XmlExporter
from src.reader import JsonReader


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--students", default="data/students.json")
    parser.add_argument("--rooms", default="data/rooms.json")
    parser.add_argument("--format", choices=("json", "xml"), default="json")
    parser.add_argument("--output")
    args = parser.parse_args()
    args.output = f"output/result.{args.format}" if args.output is None else args.output
    return args


def main():
    args = parse_args()

    with Connection().connect_to_db() as connection:
        executor = SQLExecutor(connection)
        loader = DataLoader(connection, JsonReader())

        executor.execute("01_tables_creation.sql")
        loader.load_rooms(args.rooms)
        loader.load_students(args.students)

        executor.execute("02_indexes.sql")
        reports = Report(connection).fetch_all()

    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    if args.format == "json":
        exporter = JsonExporter()
    else:
        exporter = XmlExporter()
    exporter.export(reports, args.output)


if __name__ == "__main__":
    main()
