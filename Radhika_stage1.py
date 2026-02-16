first_num= float(input("Enter first number: "))
second_num= float(input("Enter second number: "))
operator= input("Enter operator: ")
if operator == "+":
    result=first_num+ second_num
    print("Result= ",result)
elif operator == "-":
    result=first_num-second_num
    print("Result= ",result)
elif operator == "*":
    result=first_num*second_num
    print("Result= ",result)
elif operator == "/":
    if second_num ==0:
        print("Error: Cant divide by Zero")
    else:
        result= first_num/second_num
        print("Result= ",result)
else:
    print("Invalid operator")                     