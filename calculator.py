def add(x, y):
  """Adds two numbers"""
  return x + y

def subtract(x, y):
  """Subtracts two numbers"""
  return x - y

def multiply(x, y):
  """Multiplies two numbers"""
  return x * y

def divide(x, y):
  """Divides two numbers"""
  if y == 0:
    return "Error! Division by zero."
  return x / y

def solve_linear_equation(equation):
  """Solves a simple linear equation in the form 'ax + b = c' or 'ax = c' for x"""
  try:
    parts = equation.replace(" ", "").split("=")
    left_side = parts[0]
    right_side = float(parts[1])

    if '+' in left_side:
      coeff_term, const_term = left_side.split('+')
      a = float(coeff_term.replace('x', '')) if 'x' in coeff_term else 0
      b = float(const_term)
      return (right_side - b) / a if a != 0 else "Error: Cannot solve for x (coefficient is zero)."
    elif '-' in left_side and left_side.count('-') == 1 and left_side.startswith('-') == False:
 the equation a - bx = c will be parsed incorrectly
      coeff_term, const_term = left_side.split('-')
      a = float(coeff_term.replace('x', '')) if 'x' in coeff_term else 0
      b = float(const_term)
      return (right_side + b) / a if a != 0 else "Error: Cannot solve for x (coefficient is zero)."
    elif 'x' in left_side:
      a = float(left_side.replace('x', ''))
      return right_side / a if a != 0 else "Error: Cannot solve for x (coefficient is zero)."
    else:
      return "Error: Invalid equation format."
  except ValueError:
    return "Error: Invalid input. Please enter a valid equation."
  except Exception as e:
    return f"An error occurred: {e}"


print("Select operation:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
print("5. Solve linear equation (e.g., 2x + 3 = 7 or 5x = 10)")

while True:
  choice = input("Enter choice(1/2/3/4/5): ")

  if choice in ('1', '2', '3', '4', '5'):
    try:
      if choice != '5':
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
      else:
        equation = input("Enter the linear equation (e.g., 2x + 3 = 7 or 5x = 10): ")
    except ValueError:
      print("Invalid input. Please enter a number.")
      continue

    if choice == '1':
      print(num1, "+", num2, "=", add(num1, num2))

    elif choice == '2':
      print(num1, "-", num2, "=", subtract(num1, num2))

    elif choice == '3':
      print(num1, "*", num2, "=", multiply(num1, num2))

    elif choice == '4':
      print(num1, "/", num2, "=", divide(num1, num2))

    elif choice == '5':
      print("Solution:", solve_linear_equation(equation))
    
    next_calculation = input("Let's do next calculation? (yes/no): ")
    if next_calculation.lower() != 'yes':
      break
  else:
    print("Invalid Input")

print("\nSolving equation 3x = 9:")
print("Solution:", solve_linear_equation("3x = 9"))
  else:
    print("Invalid Input")