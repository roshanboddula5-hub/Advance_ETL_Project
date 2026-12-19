
from customer_error import ExtractionError
from datetime import datetime


def extract_data(employees=None):

    if employees is None:

        employees = [
            {
                "id": 1,
                "name": "Rahul",
                "salary": 50000,
                "updated_at": datetime(2026, 12, 18, 12, 0, 0)
            },
            {
                "id": 2,
                "name": "Priya",
                "salary": 25000,
                "updated_at": datetime(2026, 12, 12, 10, 0, 0)
            },
            {
                "id": 3,
                "name": "Arjun",
                "salary": 35000,
                "updated_at": datetime(2026, 12, 17, 10, 0, 0)
            },
            {
                "id": 4,
                "name": "Sneha",
                "salary": 22000,
                "updated_at": datetime(2026, 12, 13, 10, 0, 0)
            },
            {
                "id": 5,
                "name": "Kiran",
                "salary": 40000,
                "updated_at": datetime(2026, 12, 16, 10, 0, 0)
            }
        ]

    if not employees:
        raise ExtractionError("No employees found!")

    print("Employee data extracted successfully!")

    return employees
