#Defined Functions
def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def multiply(x, y):
    if y == 0:
        return "Error: Cannot divide by zero"
    return x / y

def exponent(x, y):
    return x ** y

def root(x, y):
    if x < 0 and y % 2 == 0:
        return "Error: Cannot get even root of negative number"
    if y == 0:
        return "Error: Root degree cannot be zero"
    return x ** (1/y)

#Control loops
#First, define calculator function

def calculator():
    print("Welcome to Calculator")
    while True:
        print("\n--- Operations Menu ---")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Exponent (^)")
        print("6. N-th Root (square, cube, etc.)")
        print("7. Exit")

#Now, to get user input
        choice = input("Enter your choice (1/2/3/4/5/6/7): ")
        if choice == '7':
            print("Thanks for using calculator. Exiting Now.")
            break
        if choice in ('1', '2', '3', '4', '5', '6'):
            try:
                num1 = float(input("Enter the first number: "))
                
                if choice == '6':
                                 num2 = float(input("Enter the root degree (e.g. 2, 3, 4, etc.): "))
                else:
                                 num2 = float(input("Enter the second number: "))

            except ValueError:
                print("Invalid input, enter a valid number.")
                continue

            result = None
            
#Now, the control flow
            if choice == '1':
                result = add(num1, num2)
            elif choice == '2':
                result = subtract(num1, num2)
            elif choice == '3':
                result = multiply(num1, num2)
            elif choice == '4':
                result = divide(num1, num2)
            elif choice == '5':
                result = exponent(num1, num2)
            elif choice == '6':
                result = root(num1, num2)

#Now, display the result
            if result is not None:
                print(f"Result: {result}")

    else:
        print("Invalid choice. Please choose between 1 and 7.")

#To start the calculator

if __name__ == "__main__":
    calculator()














    
