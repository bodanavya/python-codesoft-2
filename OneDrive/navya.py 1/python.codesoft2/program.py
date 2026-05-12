# Simple Calculator Program

def calculator():
    """
    A simple calculator that performs basic arithmetic operations.
    """
    print("=" * 50)
    print("       SIMPLE CALCULATOR")
    print("=" * 50)
    
    try:
        # Get first number
        num1 = float(input("\nEnter first number: "))
        
        # Get second number
        num2 = float(input("Enter second number: "))
        
        # Display operation choices
        print("\nSelect an operation:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        
        # Get operation choice
        operation = input("\nEnter your choice (1/2/3/4) or (+/-/*/): ")
        
        # Perform calculation based on operation
        if operation in ['1', '+']:
            result = num1 + num2
            op_symbol = '+'
        elif operation in ['2', '-']:
            result = num1 - num2
            op_symbol = '-'
        elif operation in ['3', '*']:
            result = num1 * num2
            op_symbol = '*'
        elif operation in ['4', '/']:
            if num2 == 0:
                print("\n❌ Error: Cannot divide by zero!")
                return
            result = num1 / num2
            op_symbol = '/'
        else:
            print("\n❌ Invalid operation! Please select a valid operation.")
            return
        
        # Display result
        print("\n" + "=" * 50)
        print(f"Calculation: {num1} {op_symbol} {num2} = {result}")
        print("=" * 50)
        
    except ValueError:
        print("\n❌ Error: Please enter valid numbers!")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")

if __name__ == "__main__":
    calculator()
    
    # Ask if user wants to perform another calculation
    while True:
        again = input("\nDo you want to perform another calculation? (yes/no): ").lower()
        if again in ['yes', 'y']:
            calculator()
        elif again in ['no', 'n']:
            print("\nThank you for using the calculator! Goodbye!")
            break
        else:
            print("Please enter 'yes' or 'no'.")