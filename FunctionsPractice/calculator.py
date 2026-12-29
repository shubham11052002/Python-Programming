def calculator(a, b, operator):

    if operator == "+":
        return a + b

    elif operator == "-":
        return a - b

    elif operator == "*":
        return a * b

    elif operator == "/":
        if b == 0:
            return "Cannot divide by zero"
        return a / b

    else:
        return "Invalid Operator"


print(calculator(20, 10, "+"))
print(calculator(20, 10, "*"))
print(calculator(20, 10, "/"))