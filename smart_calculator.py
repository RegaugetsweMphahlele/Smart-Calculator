print("=" * 50)
print("Welcome to the smart calculator!")
print("=" * 50)
print()
print("This calculator will help you perform basic math operations.")
print("Follow the prompts below to use it. \n")

print("Enter your first number")
print("-" * 30)

user_input_1 = input("Enter the first number: ")
number_1 = float(user_input_1)

print(f"Great! You entered: {number_1}")
print(f"Data type of your input: {type(number_1)}")

print("\nEnter your second number")
print("-" * 30)

user_input_2 = input("Enter the second number: ")
number_2 = float(user_input_2)

print(f"Great! You entered: {number_2}")

print("\nChoose a mathematical operation")
print("-" * 30)
print("Here are your options:")
print("  +  or  add        : Addition")
print("  -  or  subtract   : Subtraction")
print("  *  or  multiply   : Multiplication")
print("  /  or  divide     : Division")

while True:
    print()  # Empty line for spacing
    operation_input = input("What operation would you like to perform? ")
    
    # Clean up the input
    operation_clean = operation_input.lower().strip()
    
    # Check if it's a valid operation
    if operation_clean in ["+", "add", "addition"]:
        operation_symbol = "+"
        operation_name = "Addition"
        break  # Exit the loop - we got valid input
    elif operation_clean in ["-", "subtract", "subtraction"]:
        operation_symbol = "-"
        operation_name = "Subtraction"
        break
    elif operation_clean in ["*", "multiply", "multiplication"]:
        operation_symbol = "*"
        operation_name = "Multiplication"
        break
    elif operation_clean in ["/", "divide", "division"]:
        operation_symbol = "/"
        operation_name = "Division"

        # Special check for division by zero
        if number_2 == 0:
            print("\n⚠️  WARNING: You cannot divide by zero!")
            print("Please enter a different second number.")
            
            # Get a new second number
            while True:
                try:
                    new_input = input("Enter a new second number (not zero): ")
                    number_2 = float(new_input)
                    if number_2 != 0:
                        print(f"Second number updated to: {number_2}")
                        break
                    else:
                        print("❌ Error: The number cannot be zero for division!")
                except:
                    print("❌ Error: Please enter a valid number.")
        break
    else:
        print("❌ Invalid operation. Please try again.")
        print("Hint: Enter +, -, *, / or the operation name")

print("\n" + "=" * 50)
print("PERFORMING CALCULATION...")
print("=" * 50)

# Initialize result variable
result = 0

if operation_symbol == "+":
    result = number_1 + number_2
    print(f"Adding {number_1} and {number_2}")
elif operation_symbol == "-":
    result = number_1 - number_2
    print(f"Subtracting {number_2} from {number_1}")
elif operation_symbol == "*":
    result = number_1 * number_2
    print(f"Multiplying {number_1} and {number_2}")
elif operation_symbol == "/":
    result = number_1 / number_2
    print(f"Dividing {number_1} by {number_2}")

print("\n" + "=" * 50)
print("📊 CALCULATION RESULT")
print("=" * 50)

# Using f-strings for formatted output
print(f"First Number:    {number_1:>10}")  # :>10 aligns text to right
print(f"Second Number:   {number_2:>10}")
print(f"Operation:       {operation_name:>10} ({operation_symbol})")
print("-" * 50)
print(f"RESULT: {number_1} {operation_symbol} {number_2} = {result}")
print("=" * 50)

print("\n" + "=" * 50)
print("🎓 LEARNING MODE")
print("=" * 50)

# Show the actual calculation
print("\nHere's what happened in the code:")

if operation_symbol == "+":
    print(f"  result = {number_1} + {number_2}")
    print(f"  result = {result}")
elif operation_symbol == "-":
    print(f"  result = {number_1} - {number_2}")
    print(f"  result = {result}")
elif operation_symbol == "*":
    print(f"  result = {number_1} * {number_2}")
    print(f"  result = {result}")
elif operation_symbol == "/":
    print(f"  result = {number_1} / {number_2}")
    print(f"  result = {result}")

    print("\n" + "=" * 50)
print("🏁 PROGRAM COMPLETE")
print("=" * 50)
