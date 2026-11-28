def add_numbers(x, y):
  """
  This function adds two numbers together.

  Args:
    x: The first number.
    y: The second number.

  Returns:
    The sum of x and y.
  """
  sum = x + y
  return sum

# Get input from the user
try:
  num1 = float(input("Enter the first number: "))
  num2 = float(input("Enter the second number: "))

  # Calculate the sum
  result = add_numbers(num1, num2)

  # Print the result
  print("The sum is:", result)

except ValueError:
  print("Invalid input. Please enter numbers only.")