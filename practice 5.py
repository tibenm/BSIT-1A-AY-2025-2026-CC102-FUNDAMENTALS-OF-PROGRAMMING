#python Calculator. Practice

operator = input("Enter an operator (+ - * /): ")
num1 = float(input("Enter a first number: "))
num2 = float(input("Enter a second number: "))

if operator == "+":
    result = num1 + num2
    print(result)

elif operator == "-":
    result = num1 - num2
    print(result)


elif operator == "*":
    result = num1 * num2
    print(result)

elif operator == "/":
    result = num1 / num2
    print(result)

else:
    print(f"invalid!! {operator} is not a operator.")
