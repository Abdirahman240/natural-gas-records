# Natural gas records
# Author: Abdirahman Ahmed Salad
#
# References (IEEE):
# [1] pytest development team, "Get Started,"
#     pytest Documentation. [Online]. Available:
#     https://docs.pytest.org/en/stable/getting-started.html
#     [Accessed: Oct. 19, 2026].
#
# [2] A. Dalke and R. Hettinger, "Sorting Techniques,"
#     Python 3.13 Documentation, Python Software Foundation.
#     [Online]. Available:
#     https://docs.python.org/3.13/howto/sorting.html
#     [Accessed: Nov. 6, 2026].

from business.production_manager import ProductionManager
from model.production_record import NaturalGasRecord


def test_add_record():
    """Tests that a new record is added to memory."""
    manager = ProductionManager()

    original_count = len(manager.get_records())

    new_record = NaturalGasRecord(
        "99999999",
        "Test Municipality",
        "2026",
        "Natural Gas Production",
        "m3",
        "12345.67"
    )

    manager.add_record(new_record)

    assert len(manager.get_records()) == original_count + 1
    assert manager.get_records()[-1].CSD == "Test Municipality"


def test_sort_records_by_period():
    """Tests that records are sorted by Period from oldest to newest."""
    manager = ProductionManager()

    manager.sort_records_by_period()

    years = [int(record.Period) for record in manager.get_records()]

    assert years == sorted(years)
