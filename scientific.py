import math

print("=" * 45)
print("          ALABS SCIENTIFIC CALCULATOR")
print("=" * 45)

print("""
BASIC ARITHMETIC

+ Addition

- Subtraction

* Multiplication
  /   Division
  %   Modulus
  //  Floor Division

SCIENTIFIC OPERATIONS
square       Square of a number
cube         Cube of a number
sqrt         Square root
cbrt         Cube root
power        Raise a number to a power
exp          Exponential (e^x)
log          Natural logarithm
log10        Logarithm base 10
round        Round a number

TRIGONOMETRIC OPERATIONS
sin          Sine
cos          Cosine
tan          Tangent

Type 'exit' to close the calculator.
""")
while True:
 	operator = input("Enter operator:").lower().strip()
 	break
if operator == "exit":
    print("Calculator closed.")
    
    

valid_operators = [
    "+", "-", "*", "/", "%", "//",
    "square", "cube", "sqrt", "cbrt",
    "power", "exp", "log", "log10",
    "round", "sin", "cos", "tan"
    
]
if operator not in valid_operators:
	
	print("Error:invalid operator!")

try:

    # BASIC ARITHMETIC

    if operator in ["+", "-", "*", "/", "%", "//"]:

        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if operator == "+":
            result = a + b

        elif operator == "-":
            result = a - b

        elif operator == "*":
            result = a * b

        elif operator == "/":
            if b == 0:
                raise ZeroDivisionError("Cannot divide by zero.")
            result = a / b

        elif operator == "%":
            if b == 0:
                raise ZeroDivisionError("Cannot calculate modulus by zero.")
            result = a % b

        elif operator == "//":
            if b == 0:
                raise ZeroDivisionError("Cannot floor divide by zero.")
            result = a // b

    # SCIENTIFIC OPERATIONS

    elif operator in [
        "square", "cube", "sqrt", "cbrt",
        "power", "exp", "log", "log10", "round"
    ]:

        a = float(input("Enter number: "))

        if operator == "square":
            result = a ** 2

        elif operator == "cube":
            result = a ** 3

        elif operator == "sqrt":
            if a < 0:
                raise ValueError("Square root requires a non-negative number.")
            result = math.sqrt(a)

        elif operator == "cbrt":
            result = math.copysign(abs(a) ** (1 / 3), a)

        elif operator == "power":
            b = float(input("Enter power: "))
            result = a ** b

        elif operator == "exp":
            result = math.exp(a)

        elif operator == "log":
            if a <= 0:
                raise ValueError("Logarithm requires a positive number.")
            result = math.log(a)

        elif operator == "log10":
            if a <= 0:
                raise ValueError("Logarithm requires a positive number.")
            result = math.log10(a)

        elif operator == "round":
            digits = int(input("Enter decimal places: "))
            result = round(a, digits)

    # TRIGONOMETRIC OPERATIONS

    elif operator in ["sin", "cos", "tan"]:

        angle = float(input("Enter angle in degrees: "))

        radians = math.radians(angle)

        if operator == "sin":
            result = math.sin(radians)

        elif operator == "cos":
            result = math.cos(radians)

        elif operator == "tan":

            if math.isclose(math.cos(radians), 0, abs_tol=1e-12):
                raise ValueError("Tangent is undefined at this angle.")

            result = math.tan(radians)

    print("\nResult:", result)

except ValueError as error:
    print("Input Error:", error)

except ZeroDivisionError as error:
    print("Math Error:", error)

except OverflowError:
    print("Math Error: Result is too large.")

except Exception as error:
    print("Unexpected Error:", error)