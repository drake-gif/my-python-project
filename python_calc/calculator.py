def add(a,b):
    return a + b

def subtract(a,b):
    return a - b

def multiply(a,b):
    return a * b

def divide(a,b):
    return a / b

def main():
    print("Calculator Project Using CLI")

    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    while True:

        try:
            choice=float(input("Enter a choice 1-5: "))
        except ValueError:
            print("Invalid Input ")
            continue
        if choice == 5:
            print("Have a nice time.👋 ")
            break

        try:
            num1=float(input("Enter the first number: "))
            num2=float(input("Enter the second number: "))

        except ValueError:
            print("Invalid Value !!")
            continue


        if choice== 1:
            print("Result: ",add(num1,num2))
        elif choice == 2:
            print("Result",subtract(num1,num2))
        elif choice == 3:
            print("Result",multiply(num1,num2))
        elif choice == 4:
            if num2 == 0:
                print("Cant Divide By Zero.")
            else:
                print("Result",divide(num1,num2))
        else:
            print("Enter a valid choice !!")

if __name__== "__main__":
    main()