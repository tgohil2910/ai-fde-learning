# day1_python_basics.py

# 1. Store student details and activity points
student_name = "Aarav Patel"
department = "Computer Science"
semester = 3
activity_points = 45


def print_variable_types(label: str, items: list[tuple[str, object]]) -> None:
    print(f"--- {label} ---")
    for name, value in items:
        print(f"{name} = {value!r} -> {type(value)}")


# 2. Print each variable and its type
initial_vars = [
    ("student_name", student_name),
    ("department", department),
    ("semester", semester),
    ("activity_points", activity_points),
]
print_variable_types("Initial Variables", initial_vars)

# 3. Reassign activity_points to a string and inspect its type
activity_points = "45 points (pending verification)"
print_variable_types(
    "After Reassigning activity_points",
    [("activity_points", activity_points)],
)

def is_number(value: object) -> bool:
    return type(value) in (int, float)

# 4. Create a function that calculates the total of two numerical inputs
def calculate_total(a: int | float, b: int | float) -> int | float:
    if not is_number(a):
        raise TypeError("a must be a number")

    if not is_number(b):
        raise TypeError("b must be a number")

    return a + b


# 5. Test with integers and floats
print("\n--- Valid Numerical Tests ---")
print("10 + 25 =", calculate_total(10, 25))          # int + int -> int
print("12.5 + 7.25 =", calculate_total(12.5, 7.25))  # float + float -> float
print("10 + 4.5 =", calculate_total(10, 4.5))        # int + float -> float

# 6. Test with incompatible data types
print("\n--- Incompatible Data Type Tests ---")
incompatible_cases = [
    ("45 points", 10),   # str + int -> TypeError
    ([1, 2], 5),         # list + int -> TypeError
    ({"pt": 10}, 5),     # dict + int -> TypeError
    ("10", 20),
    (True, 20)
]

for first, second in incompatible_cases:
    try:
        result = calculate_total(first, second)
        print(f"Unexpected success for {first!r} + {second!r}: {result!r}")
    except TypeError as exc:
        print(f"TypeError for {first!r} + {second!r}: {exc}")
