# Natural gas records
# Author: Abdirahman Ahmed Salad
#
# References (IEEE):
# [1] Python Software Foundation, "9. Classes," The Python Tutorial,
#     Python 3.13 Documentation. [Online]. Available:
#     https://docs.python.org/3.13/tutorial/classes.html
#     [Accessed: Oct. 16, 2026].


class NaturalGasRecord:
    """Stores information about one natural gas record."""

    def __init__(self, CSDUID, CSD, Period,
                 IndicatorSummaryDescription, UnitOfMeasure,
                 OriginalValue):
        """Sets the values for a new record."""
        self.CSDUID = CSDUID
        self.CSD = CSD
        self.Period = Period
        self.IndicatorSummaryDescription = IndicatorSummaryDescription
        self.UnitOfMeasure = UnitOfMeasure
        self.OriginalValue = OriginalValue

    def to_dict(self):
        """Returns the record as a dictionary."""
        return {
            "CSDUID": self.CSDUID,
            "CSD": self.CSD,
            "Period": self.Period,
            "IndicatorSummaryDescription": self.IndicatorSummaryDescription,
            "UnitOfMeasure": self.UnitOfMeasure,
            "OriginalValue": self.OriginalValue
        }
