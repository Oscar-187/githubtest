print("==============================")
print("   MATHEMATICAL CALCULATOR    ")
print('==============================')
while True:
#user input
    num1 = float(input("enter the first number:"))
    num2 = float(input("enter the second number:"))
    #display operations
    print("n\ select an operation:")
    print("1. division(/)" )
    print("2. multiplication (*)" )
    print("3. subtraction (-)" )
    print("4. addition (+)")

    choice = input("choose an operation(1-4):")  
    #perform calculation
    if choice == "1":
        if num2 != 0:
            result = num1/num2
            print("result =", result)
        else :
         print("math error")
    elif choice == "2":
        result = num1*num2
        print("result=", result)
    elif choice == "3":
        result = num1-num2  
        print("result=", result)   
    elif choice == "4":
        result = num2+num1
        print("result=", result) 
    else :
        print("Oops! invalid input(s)")
    again = input("perform  another calculation(yes/no):")
    if again.lower() != "yes":
        print("HAPPY CALCULATIONS")
        break