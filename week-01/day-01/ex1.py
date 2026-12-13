# Variable definitions
integer_var = 100
float_var = 99.50
string_var = "Python"
boolean_var = True
list_var = [10, 20, 30]
dict_var = {"name": "ABC", "age": 25}

# Type inspection
variables = [
    ("integer_var", integer_var),
    ("float_var", float_var),
    ("string_var", string_var),
    ("boolean_var", boolean_var),
    ("list_var", list_var),
    ("dict_var", dict_var),
]

for name, value in variables:
    print(f"{name} = {value!r} -> {type(value)}")
