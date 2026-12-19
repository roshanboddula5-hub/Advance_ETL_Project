
from datetime import datetime


# STEP 1: Read previous successful ETL timestamp
def read_watermark():

    try:
        with open("watermark.txt", "r") as file:
            watermark = file.read().strip()

        if not watermark:
            raise ValueError("Watermark file is empty!")

        watermark_time = datetime.strptime(
            watermark,
            "%Y-%m-%d %H:%M:%S"
        )

        return watermark_time

    except FileNotFoundError as error:
        raise FileNotFoundError(
            "watermark.txt file not found!"
        ) from error


# STEP 2: Filter records using timestamp
def filter_updated_records(employees, watermark_time):

    if not employees:
        return []

    updated_records = []

    for employee in employees:

        employee_time = employee["updated_at"]

        if employee_time > watermark_time:
            updated_records.append(employee)

    return updated_records


# STEP 3: ID-based incremental loading
def incremental_load(existing_records, new_records):

    if not new_records:
        return []

    existing_ids = {
        employee["id"]
        for employee in existing_records
    }

    incremental_records = [
        employee
        for employee in new_records
        if employee["id"] not in existing_ids
    ]

    return incremental_records


# STEP 4: Update watermark after successful loading
def update_watermark(employees):

    if not employees:
        raise ValueError("No records available for watermark update!")

    latest_timestamp = max(
        employee["updated_at"]
        for employee in employees
    )

    with open("watermark.txt", "w") as file:
        file.write(
            latest_timestamp.strftime("%Y-%m-%d %H:%M:%S")
        )

    print("Watermark updated successfully!")
    print("New watermark:", latest_timestamp)
