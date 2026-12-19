
import psycopg2
import os
from customer_error import LoadingError


def load_data(employees):

    if not employees:
        raise LoadingError("No data found!")

    connection = None
    cursor = None

    try:
        connection = psycopg2.connect(
            host="localhost",
            database="advanced_etl_db",
            user="postgres",
            password=os.getenv("POSTGRES_PASSWORD"),
            port="5432"
        )

        cursor = connection.cursor()

        loaded_count = 0

        latest_timestamp = max(
            employee["updated_at"]
            for employee in employees
        )

        for employee in employees:

            cursor.execute(
                """
                INSERT INTO employees
                    (id, name, salary, updated_at)
                VALUES (%s, %s, %s, %s)
                ON CONFLICT (id)
                DO UPDATE SET
                    name = EXCLUDED.name,
                    salary = EXCLUDED.salary,
                    updated_at = EXCLUDED.updated_at
                WHERE
                    employees.name IS DISTINCT FROM EXCLUDED.name
                    OR employees.salary IS DISTINCT FROM EXCLUDED.salary;
                """,
                (
                    employee["id"],
                    employee["name"],
                    employee["salary"],
                    employee["updated_at"]
                )
            )

            loaded_count += cursor.rowcount

        connection.commit()

        print("Data loaded successfully into PostgreSQL!")
        print(f"Records inserted/updated: {loaded_count}")

        return latest_timestamp

    except Exception as error:

        if connection:
            connection.rollback()

        raise LoadingError(
            f"Loading failed: {error}"
        ) from error

    finally:

        if cursor:
            cursor.close()

        if connection:
            connection.close()
