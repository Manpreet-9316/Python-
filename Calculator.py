x = int(input("Enter first number :- "))
y = int (input("Enter second number :- "))

print("\n1. Addition \n2. Subtration \n3. Multiplication \n4. Divide \n")

choice = int(input("Enter Your choice : "))
if choice == 1:
    print ("Addition :- ", x + y)
elif choice == 2:
    print ("Subtraction :- ", x - y)
elif choice == 3:
    print ("Multiplition :- ", x*y)
elif choice == 4:
    print ("Divide :- ", x/y)
else :
    print("Invalid choice !!")