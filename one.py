

def calculator():
    print("Simple Calculator")
    print("Operations: +, -, *, /")


    a = float(input("Enter first number: "))
    pb = input("Enter pb (+, -, *, /): ")
    b = float(input("Enter second number: "))


    if pb == "+":
        result = a + b
    elif pb == "-":
        result = a - b
    elif pb == "*":
        result = a * b
    elif pb == "/":
        if b != 0:
            result = a / b
        else:
            result = "Error! Division by zero."
    else:
        result = "Invalid."

    print("Result:", result)



calculator()
