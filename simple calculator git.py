first=input("first number: ")
operation=input("operation: ")
second=input("second number: ")

if operation == "+":
    print("Result:",int(first ) + int(second))
elif operation == "x":
    print("Result:",int(first) * int(second))
elif operation == "-":
    print("Result:",int(first) - int(second))
elif operation == "/":
    print("Result:",int(first) / int(second))
else:print("ERROR")