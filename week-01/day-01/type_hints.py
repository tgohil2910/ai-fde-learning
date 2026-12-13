# type_hints.py


# 1. Function with proper type annotations
def calculate_percentage(obtained_marks: float, total_marks: float) -> float:
    # Runtime validation: type hints check types, not business rules like > 0
    if total_marks <= 0:
        raise ValueError("Total marks must be greater than zero")
    return (obtained_marks / total_marks) * 100


# 2 & 3. Function returning a dictionary with annotated key and value types
def get_student_details() -> dict[str, str | int]:
    details: dict[str, str | int] = {
        "name": "Aarav Patel",
        "semester": 3,
        "activity_points": 45,
    }
    return details


# 4. Function accepting an optional mobile number (None by default)
def display_mobile(mobile: str | None = None) -> None:
    if mobile is None:
        print("Mobile number not available")
    else:
        print(mobile)


# 5. Function accepting an object and safely checking str vs. int
# Note: in Python, bool subclasses int, so check bool first or use `type(item) is int`
def classify_value(item: object) -> str:
    if isinstance(item, bool):
        return "boolean (not str or int)"
    if isinstance(item, str):
        return "string"
    if isinstance(item, int):
        return "integer"
    return "other"


if __name__ == "__main__":
    pct = calculate_percentage(85.0, 100.0)
    print(f"Percentage: {pct:.2f}%")

    for invalid_total in (0.0, -10.0):
        try:
            calculate_percentage(85.0, invalid_total)
        except ValueError as exc:
            print(f"ValueError for total_marks={invalid_total}: {exc}")

    student = get_student_details()
    print("Student details:", student)

    display_mobile("9876543210")
    display_mobile(None)

    for sample in ["Python", 100, True, 99.5, [1, 2]]:
        print(f"{sample!r} -> {classify_value(sample)}")
