first_num=int(input("Enter first number: "))
second_num=int(input("Enter second number: "))
operator=input("Enter operator: ")
if operator== "+":
    result=first_num+second_num
    print("Result= ",result)
elif operator== "-":
    result=first_num-second_num
    print("Result= ",result)
elif operator=="*":
    result=first_num*second_num
    print("Result= ",result)
elif operator=="/":
    if second_num==0:
        print("Error:Cant divide by zero")
    else:
        result=first_num/second_num
        print("Result= ",result)
else:
    print("Invalid operator")
    result = None
if result is not None:
    print("Result= ",result)
    if result>0:
        print("Positive number")
    elif result<0:
        print("Negative number")
    else:
        print("Zero")                            