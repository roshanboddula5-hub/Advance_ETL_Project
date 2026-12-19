
import pytest
from datetime import datetime
from unittest.mock import patch, MagicMock

from customer_error import LoadingError
from loading.load import load_data


def test_load_empty_data():
    with pytest.raises(LoadingError):
        load_data([])


def test_load_data():
    employees = [
        {
            "id": 101,
            "name": "Rahul",
            "salary": 30000,
            "updated_at": datetime(2026, 12, 18, 12, 0, 0)
        }
    ]

    mock_connection = MagicMock()
    mock_cursor = MagicMock()
    mock_connection.cursor.return_value = mock_cursor

    with patch("loading.load.psycopg2.connect",
               return_value=mock_connection):

        result = load_data(employees)

    assert result == datetime(2026, 12, 18, 12, 0, 0)
    mock_connection.commit.assert_called_once()
    mock_cursor.execute.assert_called_once()
    mock_connection.close.assert_called_once()


def test_load_database_error():
    employees = [
        {
            "id": 102,
            "name": "Priya",
            "salary": 35000,
            "updated_at": datetime(2026, 12, 18, 13, 0, 0)
        }
    ]

    with patch(
        "loading.load.psycopg2.connect",
        side_effect=Exception("Database connection failed")
    ):
        with pytest.raises(LoadingError):
            load_data(employees)
