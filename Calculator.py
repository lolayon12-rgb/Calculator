def add():
    input1 = int(input("Enter first number: "))
    input2 = int(input("Enter second number: "))
    result = input1 + input2
    print("The sum is:", result)

def subtract():
    input1 = int(input("Enter first number: "))
    input2 = int(input("Enter second number: "))
    result = input1 - input2
    print("The difference is:", result)

def multiply():
    input1 = int(input("Enter first number: "))
    input2 = int(input("Enter second number: "))
    result = input1 * input2
    print("The product is:", result)

def divide():
    input1 = int(input("Enter first number: "))
    input2 = int(input("Enter second number: "))
    result = input1 / input2
    print("The quotient is:", result)

print("================================Calculator================================")
opp = input("Enter the operation you want to perform "
            "1.Addition 2.Subtraction 3.Multiplication 4.Division: ")
if opp == '1':
    add()
elif opp == '2':
    subtract()
elif opp == '3':
    multiply()
elif opp == '4':
    divide()
else:
    print("Invalid operation selected.")
