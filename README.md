
# Advanced ETL Pipeline Using Python and PostgreSQL

## Project Overview

This project implements an end-to-end ETL (Extract, Transform, Load) pipeline using Python and PostgreSQL.

The pipeline extracts employee records, validates and transforms the data, and loads the processed records into a PostgreSQL database.

It also supports incremental loading using timestamps and watermark management to process only new or updated records.

## Technologies Used

- Python 3.14
- PostgreSQL
- Psycopg2
- Pytest
- Logging
- Git and GitHub

## Project Architecture

```text
Advance_ETL_Project/
│
├── extraction/
│   └── extract.py
│
├── transformation/
│   └── transform.py
│
├── loading/
│   └── load.py
│
├── tests/
│   ├── test_extraction.py
│   ├── test_loading.py
│   ├── test_transformation.py
│   ├── test_validation.py
│   └── test_incremental_load.py
│
├── logs/
│   └── etl_pipeline.log
│
├── main.py
├── incremental_load.py
├── customer_error.py
├── logger_config.py
└── watermark.txt
```

## ETL Process

### 1. Extract

- Extracts employee records.
- Checks whether employee data is available.
- Handles extraction errors.

### 2. Transform

- Validates employee names.
- Checks for duplicate employee IDs.
- Validates salary values.
- Filters employees based on salary conditions.

### 3. Load

- Connects to PostgreSQL.
- Inserts employee records.
- Updates existing records using UPSERT.
- Handles database errors and transactions.

### 4. Incremental Loading

- Uses updated_at timestamps.
- Reads the last successful watermark.
- Identifies new or updated records.
- Processes records newer than the watermark.
- Updates the watermark only after successful loading.

## Error Handling and Logging

The project uses custom exceptions for extraction, transformation, and loading errors.

Python logging records pipeline activities and errors in:

`logs/etl_pipeline.log`

## Database

Database: `advanced_etl_db`

Table: `employees`

Columns:

- id
- name
- salary
- updated_at

## Installation

Install the required libraries:

```bash
pip install psycopg2-binary pytest
```

Configure your PostgreSQL connection using environment variables.

Set `POSTGRES_PASSWORD` locally. Do not store database passwords in source code.

## Run the Project

```bash
python main.py
```

## Run Automated Tests

```bash
python -m pytest -v
```

## Test Results

All 25 automated tests passed successfully.

## Key Skills Demonstrated

- Python programming
- ETL pipeline development
- Data validation
- PostgreSQL integration
- SQL operations
- Incremental data loading
- Watermark management
- UPSERT operations
- Exception handling
- Logging
- Unit testing with Pytest

## Author

Roshan Boddula
