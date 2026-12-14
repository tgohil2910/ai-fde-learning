def calculate_total(a: int | float, b: int | float) -> int | float:
    return a + b


def execute_operation(operation, a: int | float, b: int | float) -> int | float:
    return operation(a, b)


def add_student(
    student_name: str,
    students: list[str] | None = None,
) -> list[str]:
    if students is None:
        students = []

    students.append(student_name)
    return students


if __name__ == "__main__":
    def addition(a: int | float, b: int | float) -> int | float:
        return a + b

    def subtraction(a: int | float, b: int | float) -> int | float:
        return a - b

    def multiplication(a: int | float, b: int | float) -> int | float:
        return a * b

    assert execute_operation(addition, 10, 5) == 15
    assert execute_operation(subtraction, 10, 5) == 5
    assert execute_operation(multiplication, 10, 5) == 50

    first_class = add_student("Aarav")
    second_class = add_student("Diya")
    assert first_class == ["Aarav"]
    assert second_class == ["Diya"]
    assert first_class is not second_class

    existing_students = ["Ishaan"]
    updated_students = add_student("Meera", existing_students)
    assert updated_students == ["Ishaan", "Meera"]
    assert updated_students is existing_students

    print("All advanced function tests passed.")
