import math
number = float(input("Enter a positive number: "))
if number <= 0:
        print("Please enter a number greater than 0.")
else:
     # Calculations using math module
    square_root = math.sqrt(number)
    natural_log = math.log(number)
    sine_value = math.sin(number)
    # Display the results
    print(f"\nResults for the number {number}:")
    print(f"Square Root: {square_root}")
    print(f"Logarithm: {natural_log}")
    print(f"Sine:-: {sine_value}")
