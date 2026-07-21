while True:
    try:
        ch = int(input("""
1.ADDITION
2.SUBTRACTION
3.MULTIPLICATION
4.DIVISION
5. EXIT

enter your choice:"""))
    except ValueError:
        print("please enter a valid choice")
        continue


    if ch==1:
        fn=int(input("enter first number:"))
        sn=int(input("enter second number:"))
        print("The addition of two numbers is:",fn+sn)
    elif ch==2:
        fn = int(input("enter first number:"))
        sn = int(input("enter second number:"))
        print("The subtraction of two numbers is :",fn-sn)
    elif ch==3:
        fn = int(input("enter first number:"))
        sn = int(input("enter second number:"))
        print("The multiplication of two numbers is:",fn*sn)
    elif ch==4:
        fn = int(input("enter first number:"))
        sn = int(input("enter second number:"))
        if sn !=0:
            print("The division of two numbers is:", fn/sn)
        else:
            print("Division by zero is not possible...")
    elif ch==5:
        print("exiting")
        break
    else:
        print("invalid choice")

