def factorial(n):
    if n < 0:
        return "Factorial is not defined for negative numbers"
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

try:
    number_input = input("Enter a non-negative integer to find its factorial: ")
    number = int(number_input)
    
    result = factorial(number)
    print(f"The factorial of {number} is: {result}")
    
except ValueError:
    print("Invalid input. Please enter a whole number.")