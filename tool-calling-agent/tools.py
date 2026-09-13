from langchain_core.tools import tool


@tool
def calculate(expression: str) -> str:
    """Calculate a mathematical expression."""
    try:
        result = eval(expression, {"__builtins__": {}}, {})
        return str(result)
    except Exception as e:
        return f"Error: {e}"


@tool
def get_employee_info(name: str) -> str:
    """Get employee information by name."""

    employees = {
        "pardeep": {
            "department": "Engineering",
            "role": "Python Developer"
        },
        "rahul": {
            "department": "HR",
            "role": "HR Manager"
        }
    }

    employee = employees.get(name.lower())

    if employee:
        return str(employee)

    return f"Employee {name} not found."