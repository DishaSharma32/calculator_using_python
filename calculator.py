def calculator():
    print("___simple calculator____")
    print("Select operation:")
    print("Addition(+)")
    print("Subtraction(-)")
    print("Division(/)")
    print("Multiplication(*)")
    choice=input("Enter the choice of operator")
    num1=int(input("Enter the num1"))
    num2=int(input("Enter the num2"))
    if choice=="+":
        print(num1+num2)
    elif choice=="-":
        print(num1-num2)
    elif choice=="*":
        print(num1*num2)
    elif choice=="/":
        if num2!=0:
            print(num1/num2)
        else:
            print("Zero Division error")
calculator()
