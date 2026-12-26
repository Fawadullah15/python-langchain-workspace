def calculator():
    print("Basic calculator")
    print("1.Addition")
    print("1.Subtraction")
    print("3.multiplication")
    print("4.division")

choice = input("Enter your choice (1-4):")
if    choice in['1', '2', '3','4']:
    num1=float(input("enter your first number for operation"))
    num2=float(input("enter your 2ns number for operation"))

    if choice=='1':
        print(f"{num1}+{num2}={num1}+{num2}")
    elif choice =='2':
        print(f"{num1}-{num2}={num1}-{num2}")
    elif choice=='3':
        print(f"{num1}*{num2}={num1}*{num2}")
    elif choice=='4':
        print(f"{num1}/{num2}={num1}/{num2}")
    
    else :
        print("invalid choice")
        calculator()