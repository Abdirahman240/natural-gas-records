# Natural gas records
# Author: Abdirahman Ahmed Salad
#
# References (IEEE):
# [1] Python Software Foundation, "5. Data Structures,"
#     The Python Tutorial, Python 3.13 Documentation.
#     [Online]. Available:
#     https://docs.python.org/3.13/tutorial/datastructures.html
#     [Accessed: Oct. 16, 2026].
#
# [2] A. Dalke and R. Hettinger, "Sorting Techniques,"
#     Python 3.13 Documentation, Python Software Foundation.
#     [Online]. Available:
#     https://docs.python.org/3.13/howto/sorting.html
#     [Accessed: Nov. 6, 2026].

from persistence.csv_repository import CsvRepository


class ProductionManager:
    """Manages the natural gas records stored in memory."""

    def __init__(self):
        """Loads the records from the CSV file into a list."""
        self.repository = CsvRepository()
        self.records = self.repository.read_records()

    def get_records(self):
        """Returns the records stored in memory."""
        return self.records

    def add_record(self, record):
        """Adds a new record to the list."""
        self.records.append(record)

    def update_record(self, number, record):
        """Updates an existing record in the list."""
        if 1 <= number <= len(self.records):
            self.records[number - 1] = record
            return True

        return False

    def delete_record(self, number):
        """Deletes a selected record from the list."""
        if 1 <= number <= len(self.records):
            self.records.pop(number - 1)
            return True

        return False

    def reload_records(self):
        """Reloads the original records from the CSV file."""
        self.records = self.repository.read_records()

    def save_records(self):
        """Saves the current records to a new CSV file."""
        return self.repository.write_records(self.records)

    def sort_records_by_period(self):
        """Sorts the records by Period from oldest to newest."""
        self.records.sort(key=lambda record: int(record.Period))
