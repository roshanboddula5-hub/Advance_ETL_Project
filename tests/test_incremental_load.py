import pytest
from datetime import datetime
from incremental_load import (
    read_watermark,
    filter_updated_records,
    incremental_load,
    update_watermark
)


def test_read_watermark(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    with open("watermark.txt", "w") as file:
        file.write("2026-12-18 12:00:00")

    result = read_watermark()

    assert result == datetime(2026, 12, 18, 12, 0, 0)


def test_read_empty_watermark(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    with open("watermark.txt", "w") as file:
        file.write("")

    with pytest.raises(ValueError):
        read_watermark()


def test_read_missing_watermark(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    with pytest.raises(FileNotFoundError):
        read_watermark()


def test_filter_updated_records():
    watermark = datetime(2026, 12, 18, 12, 0, 0)

    employees = [
        {
            "id": 1,
            "name": "Rahul",
            "salary": 50000,
            "updated_at": datetime(2026, 12, 19, 10, 0, 0)
        },
        {
            "id": 2,
            "name": "Priya",
            "salary": 25000,
            "updated_at": datetime(2026, 12, 17, 10, 0, 0)
        }
    ]

    result = filter_updated_records(employees, watermark)

    assert len(result) == 1
    assert result[0]["id"] == 1


def test_filter_empty_records():
    result = filter_updated_records([], datetime(2026, 12, 18, 12, 0, 0))

    assert result == []


def test_incremental_load():
    existing_records = [
        {"id": 1, "name": "Rahul", "salary": 50000}
    ]

    new_records = [
        {"id": 1, "name": "Rahul", "salary": 50000},
        {"id": 2, "name": "Priya", "salary": 30000}
    ]

    result = incremental_load(existing_records, new_records)

    assert len(result) == 1
    assert result[0]["id"] == 2


def test_update_watermark(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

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
            "salary": 30000,
            "updated_at": datetime(2026, 12, 19, 10, 0, 0)
        }
    ]

    update_watermark(employees)

    with open("watermark.txt", "r") as file:
        result = file.read()

    assert result == "2026-12-19 10:00:00"


def test_update_watermark_empty_records():
    with pytest.raises(ValueError):
        update_watermark([])
