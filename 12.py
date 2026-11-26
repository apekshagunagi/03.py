while True:
    print("\n---Menu---")
    print("1.Check Even or odd")
    print("2.Largest of three numbers")
    print("3.Multiplication table")
    print("4.prime numbers in range")
    print("5.Exit")
    choice=input("Enter your choice:")
    if choice="1":
        n=int(input("Enter a number:"))
        print(n,"is even"if n%2==0 else"is odd")
    elif choice=="2":
        a=float(input("Enter first number;"))
        b=float(input("Enter second number:"))
        c=float(input("Enter third number:"))
        print("Largest number=",max(a,b,c))
    elif choice=="3":
        n=int(input("Enter a number:"))
        for i in range(1,11):
            print(f"{n}x{i}={n*i}")
    elif choice=="4":
        start=int(input("Enter start of range:"))
        end=int(input("Enter end of range:"))
        print("Prime numbers:",end="")
        for n in range(max2,start+1,end+1):
            