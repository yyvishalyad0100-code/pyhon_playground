print("--------------Calculator---------------")
num1 = float(input("Enter your 1st Number = "))
operator =input("Enter your Operator(+ - * /)")
num2 = float(input("Enter your 2nd Number = "))

if operator == "+" :
    result = num1 + num2
    print(round(result, 2))
elif operator == "-" :
    result = num1 - num2
    print(round(result, 2))
elif operator == "*" :
    result = num1 * num2
    print(round(result, 2))
elif operator == "/":
    result = num1 / num2
    print(round(result, 2))
else:
    print(f"{operator} Operator is not Valid.")


