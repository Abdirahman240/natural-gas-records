# Natural gas records
# Author: Abdirahman Ahmed Salad
#
# References (IEEE):
# [1] Python Software Foundation, "Built-in Functions,"
#     Python 3.13 Documentation. [Online]. Available:
#     https://docs.python.org/3.13/library/functions.html
#     [Accessed: Oct. 16, 2026].

from presentation.menu import Menu


def main():
    """Starts the natural gas production program."""
    try:
        menu = Menu()
        menu.run()
    except ValueError as error:
        print("Program by Abdirahman Ahmed Salad")
        print(error)


if __name__ == "__main__":
    main()
