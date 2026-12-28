# Natural gas records
# Author: Abdirahman Ahmed Salad
#
# References (IEEE):
# [1] Python Software Foundation, "csv - CSV File Reading and Writing,"
#     Python 3.13 Documentation. [Online]. Available:
#     https://docs.python.org/3.13/library/csv.html
#     [Accessed: Oct. 16, 2026].
#
# [2] Python Software Foundation, "uuid - UUID objects according to RFC 9562,"
#     Python 3.13 Documentation. [Online]. Available:
#     https://docs.python.org/3.13/library/uuid.html
#     [Accessed: Oct. 19, 2026].

import csv
import uuid
from model.production_record import NaturalGasRecord


class CsvRepository:
    """Handles reading and writing CSV files."""

    def __init__(self):
        """Sets the location of the original dataset."""
        self.file_path = "data/natural_gas_production.csv"

    def read_records(self):
        """Reads the first 100 records from the CSV file."""
        records = []

        try:
            with open(self.file_path, "r", encoding="utf-8-sig",
                      newline="") as file:

                reader = csv.DictReader(file)

                for row in reader:
                    record = NaturalGasRecord(
                        row["CSDUID"],
                        row["CSD"],
                        row["Period"],
                        row["IndicatorSummaryDescription"],
                        row["UnitOfMeasure"],
                        row["OriginalValue"]
                    )

                    records.append(record)

                    if len(records) == 100:
                        break

        except (OSError, csv.Error, KeyError, UnicodeError) as error:
            raise ValueError(
                f"Could not read the CSV file: {error}"
            ) from error

        return records

    def write_records(self, records):
        """Saves the records to a new CSV file with a UUID filename."""
        file_name = f"data/{uuid.uuid4()}.csv"

        columns = [
            "CSDUID",
            "CSD",
            "Period",
            "IndicatorSummaryDescription",
            "UnitOfMeasure",
            "OriginalValue"
        ]

        try:
            with open(file_name, "x", encoding="utf-8",
                      newline="") as file:

                writer = csv.DictWriter(file, fieldnames=columns)
                writer.writeheader()

                for record in records:
                    writer.writerow(record.to_dict())

        except (OSError, csv.Error) as error:
            raise ValueError(
                f"Could not save the CSV file: {error}"
            ) from error

        return file_name
