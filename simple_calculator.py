print("Simple Calculator\n1.Add\n2.Subtract\n3.Divide\n4.Multiply")
choice = input("Choose an option(1 to 4): ")
num1= float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

match choice :
    case "1":
        answer = num1 + num2 
        print(answer)
    case "2":
        answer = num1 - num2
        print(answer)
    case "3":
        answer = num1 / num2
        print(answer)
    case "4":
        answer = num1 * num2
        print(answer)
    case _:
        print("Invalid choice!")
