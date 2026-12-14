# Exercise 1: Global variable
application_name = "AI Student Assistant"


def display_application() -> None:
    print(application_name)


def change_application(new_name: str) -> None:
    global application_name
    application_name = new_name


# Exercise 2: Nonlocal variable
def counter() -> None:
    count = 0

    def increment() -> None:
        nonlocal count
        count += 1

    increment()
    increment()
    increment()
    print(count)


# Exercise 3: LEGB
value = "global"


def legb_with_local() -> None:
    value = "enclosing"

    def display_value() -> None:
        value = "local"
        print(value)

    display_value()


def legb_without_local() -> None:
    value = "enclosing"

    def display_value() -> None:
        print(value)

    display_value()


# Bonus challenge: Counter factory
def create_counter(start: int = 0):
    count = start

    def increment() -> int:
        nonlocal count
        count += 1
        return count

    return increment


if __name__ == "__main__":
    display_application()
    change_application("AI Learning Companion")
    display_application()

    counter()

    legb_with_local()
    legb_without_local()

    first_counter = create_counter()
    second_counter = create_counter(10)
    assert [first_counter(), first_counter(), first_counter()] == [1, 2, 3]
    assert [second_counter(), second_counter()] == [11, 12]
