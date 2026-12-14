# Week 1 · Day 1 — Python Engineering for Experienced Developers

## Topics Covered
- CPython execution model (`hello.py` -> bytecode / `.pyc` -> Python VM) and bytecode inspection (`python -m dis`)
- Dynamic vs. static typing (names referencing typed objects at runtime)
- Risks of unvalidated dynamic inputs (`TypeError`) and why type hints/Pydantic matter for AI engineering
- Everything in Python is an object (including first-class functions)

## Files
- `hello.py`: Starter script and CPython bytecode inspection (`python -m dis hello.py`)
- `ex1.py`: Core Python data types (`int`, `float`, `str`, `bool`, `list`, `dict`) and `type()` inspection
- `ex2.py`: Dynamic variable reassignment (`data` bound to `int`, `str`, `list`) and `type()` checks
- `ex3.py`: Dynamic function behavior (`process_data` tested with `int`, `str`, and `list`)
- `day1_python_basics.py`: Practical assignment covering student variables (`student_name`, `department`, `semester`, `activity_points`), dynamic reassignment (`type()`), and `calculate_total` tested with `int`, `float`, and incompatible types
- `type_hints.py`: Type annotations (`float`, `dict[str, str | int]`, `str | None`, `object`), runtime validation (`ValueError` when `total_marks <= 0`), and `isinstance()` checks (`bool` before `int`)
- `advanced_functions.py`: First-class functions, executing operations, and safely adding students with a non-shared list default
- `scope_practice.py`: Global and nonlocal scope, LEGB lookup, and a stateful counter factory
- `higher_order_functions.py`: Operation registries, marks processing with functional tools, function factories, and generic tool dispatch

## Run Locally
```bash
python week-01/day-01/hello.py
python -m dis week-01/day-01/hello.py
python week-01/day-01/ex1.py
python week-01/day-01/ex2.py
python week-01/day-01/ex3.py
python week-01/day-01/day1_python_basics.py
python week-01/day-01/type_hints.py
python week-01/day-01/advanced_functions.py
python week-01/day-01/scope_practice.py
python week-01/day-01/higher_order_functions.py
```
