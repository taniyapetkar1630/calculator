a= float(input("enter the 1st number:"))
b= float(input("enter the 2nd number:"))
op=input("enter the operator (+, -, *, /,% ,**):")


if op == '+':
    print(a + b)
elif op == '-':
    print(a - b)
elif op == '*':
    print(a * b)
elif op == '/':
    print(a / b)
elif op == '**':
    print(a ** b)
else:
    print("Invalid operator")