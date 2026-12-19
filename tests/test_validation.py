import pytest

from transformation.transform import transform_data
from customer_error import TransformationError


def test_empty_employee_name():

    employees = [
        {"id": 1, "name": "", "salary": 30000}
    ]

    with pytest.raises(TransformationError):
        transform_data(employees)


def test_negative_salary():

    employees = [
        {"id": 1, "name": "Rahul", "salary": -5000}
    ]

    with pytest.raises(TransformationError):
        transform_data(employees)


def test_duplicate_employee_id():

    employees = [
        {"id": 1, "name": "Rahul", "salary": 30000},
        {"id": 1, "name": "Arjun", "salary": 35000}
    ]

    with pytest.raises(TransformationError):
        transform_data(employees)

def test_empty_employee_list():

    with pytest.raises(TransformationError):
        transform_data([])


def test_no_employee_passes_salary_condition():

    employees = [
        {"id": 1, "name": "Rahul", "salary": 20000},
        {"id": 2, "name": "Priya", "salary": 15000}
    ]

    with pytest.raises(TransformationError):
        transform_data(employees)