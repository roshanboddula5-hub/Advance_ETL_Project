import pytest
from extraction.extract import extract_data
from customer_error import ExtractionError


def test_extract_success():
    employees = extract_data()

    assert employees is not None
    assert len(employees) == 5


def test_extract_empty_data():
    with pytest.raises(ExtractionError):
        extract_data([])

def test_extract_none_data():
    employees = extract_data(None)

    assert employees is not None
    assert len(employees) == 5