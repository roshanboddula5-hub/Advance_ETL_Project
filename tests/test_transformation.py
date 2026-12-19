import pytest
from extraction.extract import extract_data
from transformation.transform import transform_data
from customer_error import TransformationError


def test_transform_data():

    employees = extract_data()

    result = transform_data(employees)

    assert len(result) == 3

    for employee in result:
        assert employee["salary"] > 25000

    print("Transformation test passed!")

def test_empty_employee_data():
    with pytest.raises(TransformationError):
        transform_data([])

def test_duplicate_employee_id():
    employees = [
        {'id':1, 'name':'rahul','salary':45000},
        {'id':1,'name':'arjun','salary':35000}
    ]
    with pytest.raises(TransformationError):
        transform_data(employees)

def test_employee_name():
    employees = [
        {'id':1,'name':'','salary':45000}
    ]
    with pytest.raises(TransformationError):
        transform_data(employees)

def test_invalid_salary():
    employees = [
        {'id':1,'name':'rahul','salary':0}
    ]
    with pytest.raises(TransformationError):
        transform_data(employees)

def test_salary_filter():
    employees = [
        {'id':1,'name':'rahul','salary':20000},
        {'id':2,'name':'priya','salary':45000}
    ]
    result = transform_data(employees)

    assert len(result) == 1
    assert result[0]['name']  == 'priya'