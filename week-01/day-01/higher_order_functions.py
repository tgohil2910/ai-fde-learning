def addition(a: int | float, b: int | float) -> int | float:
    return a + b


def subtraction(a: int | float, b: int | float) -> int | float:
    return a - b


def multiplication(a: int | float, b: int | float) -> int | float:
    return a * b


operations = {
    "addition": addition,
    "subtraction": subtraction,
    "multiplication": multiplication,
}


def execute_operation(
    operation_name: str,
    a: int | float,
    b: int | float,
) -> int | float:
    operation = operations.get(operation_name)
    if operation is None:
        raise ValueError(f"Unknown operation: {operation_name}")
    return operation(a, b)


marks = [45, 78, 90, 32, 85, 67, 95]


def process_marks(student_marks: list[int]) -> list[int]:
    marks_with_grace = map(lambda mark: mark + 5, student_marks)
    passing_marks = filter(lambda mark: mark >= 70, marks_with_grace)
    return sorted(passing_marks, reverse=True)


def get_multiplier(factor: int):
    def multiply(number: int | float) -> int | float:
        return number * factor

    return multiply


def calculate_activity_points(events_attended: int) -> int:
    return events_attended * 10


def calculate_attendance(classes_attended: int, total_classes: int) -> float:
    if total_classes <= 0:
        raise ValueError("total_classes must be greater than zero")
    return classes_attended / total_classes * 100


def get_student_details(name: str, department: str) -> dict[str, str]:
    return {"name": name, "department": department}


tools = {
    "calculate_activity_points": calculate_activity_points,
    "calculate_attendance": calculate_attendance,
    "get_student_details": get_student_details,
}


def execute_tool(tool_name: str, *args, **kwargs):
    tool = tools.get(tool_name)
    if tool is None:
        return f"Unknown tool: {tool_name}"
    return tool(*args, **kwargs)


if __name__ == "__main__":
    assert execute_operation("addition", 10, 5) == 15
    assert execute_operation("subtraction", 10, 5) == 5
    assert execute_operation("multiplication", 10, 5) == 50

    assert process_marks(marks) == [100, 95, 90, 83, 72]

    double = get_multiplier(2)
    triple = get_multiplier(3)
    assert double(10) == 20
    assert triple(10) == 30

    assert execute_tool("calculate_activity_points", 4) == 40
    assert execute_tool("calculate_attendance", 18, 20) == 90
    assert execute_tool(
        "get_student_details",
        name="Aarav",
        department="Computer Science",
    ) == {"name": "Aarav", "department": "Computer Science"}
    assert execute_tool("unknown_tool") == "Unknown tool: unknown_tool"

    print("All higher-order function exercises passed.")
