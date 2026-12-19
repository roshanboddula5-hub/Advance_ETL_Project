from customer_error import TransformationError
def transform_data(employees):

    if not employees:
        raise TransformationError("No employee data found!")

    filtered_employees = []
    employee_ids = []

    for employee in employees:

        # 1. Check duplicate employee ID
        if employee["id"] in employee_ids:
            raise TransformationError("Duplicate employee ID found!")

        employee_ids.append(employee["id"])

        # 2. Check employee name
        if not employee["name"]:
            raise TransformationError("Employee name cannot be empty!")

        # 3. Check employee salary
        if employee["salary"] <= 0:
            raise TransformationError(
                "Employee salary must be greater than zero!"
            )

        # 4. Filter employees
        if employee["salary"] > 25000:
            filtered_employees.append(employee)

    if not filtered_employees:
        raise TransformationError("No employees passed the salary condition!")

    print("Data transformed successfully!")

    return filtered_employees
