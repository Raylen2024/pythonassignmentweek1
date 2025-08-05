num1 = float(input("First number:"))
num2 = float(input("Second number:"))
operation = input("Enter the preferred operation(+,-,*,/,**,//,%):")

if operation == "+":
    result = num1 + num2
    print (f"{num1} + {num2} = {result}")
elif operation == "-":
    result = num1 - num2
    print(f"{num1}-{num2}={result}")
elif operation == "*":
     result = num1 * num2
     print(f"{num1}*{num2}={result}")
elif operation == "/":
    if num2 != 0:
        result = num1 / num2
        print(f"{num1}/{num2}={result}")
    else:
        print("Error: Division by zero is not allowed!")
elif operation == "**":
    result = num1 ** num2
    print(f"{num1}**{num2}={result}")
elif operation == "//":
    if num2 != 0:
        result = num1 // num2
        print (f"{num1}//{num2}={result}")
    else:
        print ("Error: Division by zero is not allowed!")
elif operation == "%":
    if num2 != 0:
        result = num1 % num2
        print (f"{num1}%{num2}={result}")
    else:
        print("Error: Division by zero is not allowed!")
else:
    print("Error: Operation not recognized, please use (+,-,*,/,**,//,%)")