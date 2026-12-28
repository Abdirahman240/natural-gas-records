# Natural gas records
# Author: Abdirahman Ahmed Salad
#
# References (IEEE):
# [1] Python Software Foundation, "Built-in Functions,"
#     Python 3.13 Documentation. [Online]. Available:
#     https://docs.python.org/3.13/library/functions.html
#     [Accessed: Oct. 16, 2026].
#
# [2] A. Dalke and R. Hettinger, "Sorting Techniques,"
#     Python 3.13 Documentation, Python Software Foundation.
#     [Online]. Available:
#     https://docs.python.org/3.13/howto/sorting.html
#     [Accessed: Nov. 6, 2026].

from business.production_manager import ProductionManager
from model.production_record import NaturalGasRecord


class Menu:
    """Handles the menu and user interaction."""

    def __init__(self):
        """Creates the production manager."""
        self.manager = ProductionManager()

    def display_record(self, record):
        """Displays the information in one record."""
        for column, value in record.to_dict().items():
            print(f"{column}: {value}")

    def display_all_records(self):
        """Displays all records stored in memory."""
        records = self.manager.get_records()

        for number, record in enumerate(records, start=1):
            if (number - 1) % 10 == 0:
                print("\nProgram by Abdirahman Ahmed Salad")

            print(f"\nRecord {number}")
            self.display_record(record)

    def display_one_record(self):
        """Allows the user to select and display one record."""
        records = self.manager.get_records()

        choice = input(f"Enter record number (1-{len(records)}): ")

        if not choice.isdigit():
            print("Please enter a valid number.")
            return

        number = int(choice)

        if 1 <= number <= len(records):
            print(f"\nRecord {number}")
            self.display_record(records[number - 1])
        else:
            print("Record not found.")

    def add_record(self):
        """Allows the user to create a new record."""
        print("\nAdd New Record")

        CSDUID = input("Enter CSDUID: ")
        CSD = input("Enter CSD: ")
        Period = input("Enter Period: ")
        IndicatorSummaryDescription = input(
            "Enter Indicator Summary Description: "
        )
        UnitOfMeasure = input("Enter Unit of Measure: ")
        OriginalValue = input("Enter Original Value: ")

        if not all([
            CSDUID, CSD, Period, IndicatorSummaryDescription,
            UnitOfMeasure, OriginalValue
        ]):
            print("All fields are required. Record not added.")
            return

        if not Period.isdecimal():
            print("Period must be a valid whole number. Record not added.")
            return

        record = NaturalGasRecord(
            CSDUID,
            CSD,
            Period,
            IndicatorSummaryDescription,
            UnitOfMeasure,
            OriginalValue
        )

        self.manager.add_record(record)
        print("Record added successfully.")

    def edit_record(self):
        """Allows the user to edit an existing record."""
        records = self.manager.get_records()

        choice = input(f"Enter record number (1-{len(records)}): ")

        if not choice.isdigit():
            print("Please enter a valid number.")
            return

        number = int(choice)

        if not 1 <= number <= len(records):
            print("Record not found.")
            return

        old_record = records[number - 1]

        print("\nCurrent Record:")
        self.display_record(old_record)
        print("\nEnter new values or press Enter to keep the old value.")

        CSDUID = input("Enter CSDUID: ") or old_record.CSDUID
        CSD = input("Enter CSD: ") or old_record.CSD
        Period = input("Enter Period: ") or old_record.Period
        IndicatorSummaryDescription = input(
            "Enter Indicator Summary Description: "
        ) or old_record.IndicatorSummaryDescription
        UnitOfMeasure = input(
            "Enter Unit of Measure: "
        ) or old_record.UnitOfMeasure
        OriginalValue = input(
            "Enter Original Value: "
        ) or old_record.OriginalValue

        if not Period.isdecimal():
            print("Period must be a valid whole number. Record not updated.")
            return

        updated_record = NaturalGasRecord(
            CSDUID,
            CSD,
            Period,
            IndicatorSummaryDescription,
            UnitOfMeasure,
            OriginalValue
        )

        self.manager.update_record(number, updated_record)
        print("Record updated successfully.")

    def delete_record(self):
        """Allows the user to delete a selected record."""
        records = self.manager.get_records()

        choice = input(f"Enter record number (1-{len(records)}): ")

        if not choice.isdigit():
            print("Please enter a valid number.")
            return

        number = int(choice)

        if not 1 <= number <= len(records):
            print("Record not found.")
            return

        print("\nSelected Record:")
        self.display_record(records[number - 1])

        confirm = input("\nDelete this record? (y/n): ")

        if confirm.lower() == "y":
            self.manager.delete_record(number)
            print("Record deleted successfully.")
            print(f"Records remaining: {len(self.manager.get_records())}")
        else:
            print("Deletion cancelled.")

    def reload_records(self):
        """Reloads the original records from the CSV file."""
        try:
            self.manager.reload_records()
            print("Records reloaded successfully.")
            print(f"Records loaded: {len(self.manager.get_records())}")
        except ValueError as error:
            print(error)

    def save_records(self):
        """Saves records to a new CSV file."""
        try:
            file_name = self.manager.save_records()
            print("Records saved successfully.")
            print(f"Records saved: {len(self.manager.get_records())}")
            print(f"Saved file: {file_name}")
        except ValueError as error:
            print(error)

    def sort_records(self):
        """Sorts the records by Period from oldest to newest."""
        try:
            self.manager.sort_records_by_period()
        except ValueError:
            print("Could not sort records. Period must be a whole number.")
            return

        print("Records sorted by Period (oldest to newest).")

        records = self.manager.get_records()

        if records:
            print(f"Earliest Period: {records[0].Period}")
            print(f"Latest Period: {records[-1].Period}")

    def run(self):
        """Displays the menu and handles user choices."""
        while True:
            print("\nNatural Gas Production Management")
            print("Program by Abdirahman Ahmed Salad")
            print("---------------------------------")
            print("1. Display all records")
            print("2. Display one record")
            print("3. Add a record")
            print("4. Edit a record")
            print("5. Delete a record")
            print("6. Reload records")
            print("7. Save records to CSV")
            print("8. Sort records by Period")
            print("9. Exit")

            choice = input("\nEnter your choice: ")

            if choice == "1":
                self.display_all_records()
            elif choice == "2":
                self.display_one_record()
            elif choice == "3":
                self.add_record()
            elif choice == "4":
                self.edit_record()
            elif choice == "5":
                self.delete_record()
            elif choice == "6":
                self.reload_records()
            elif choice == "7":
                self.save_records()
            elif choice == "8":
                self.sort_records()
            elif choice == "9":
                print("Program closed. Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")
