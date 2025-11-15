#!/usr/bin/env python3
"""
Calculator CLI
A command-line calculator with basic and advanced operations.
"""

import sys
import math

class Calculator:
    def __init__(self):
        self.operations = {
            'add': self.add,
            'subtract': self.subtract,
            'multiply': self.multiply,
            'divide': self.divide,
            'power': self.power,
            'sqrt': self.sqrt,
            'percentage': self.percentage,
            'sin': self.sin,
            'cos': self.cos,
            'tan': self.tan,
            'log': self.log,
        }

    def add(self, *args):
        """Add numbers."""
        if len(args) < 2:
            return "Error: Need at least 2 numbers"
        return sum(args)

    def subtract(self, *args):
        """Subtract numbers."""
        if len(args) < 2:
            return "Error: Need at least 2 numbers"
        result = args[0]
        for num in args[1:]:
            result -= num
        return result

    def multiply(self, *args):
        """Multiply numbers."""
        if len(args) < 2:
            return "Error: Need at least 2 numbers"
        result = args[0]
        for num in args[1:]:
            result *= num
        return result

    def divide(self, *args):
        """Divide numbers."""
        if len(args) < 2:
            return "Error: Need at least 2 numbers"
        try:
            result = args[0]
            for num in args[1:]:
                result /= num
            return result
        except ZeroDivisionError:
            return "Error: Division by zero"

    def power(self, base, exponent):
        """Calculate power."""
        return base ** exponent

    def sqrt(self, number):
        """Calculate square root."""
        if number < 0:
            return "Error: Cannot calculate square root of negative number"
        return math.sqrt(number)

    def percentage(self, value, percent):
        """Calculate percentage."""
        return (value * percent) / 100

    def sin(self, angle):
        """Calculate sine (angle in degrees)."""
        return math.sin(math.radians(angle))

    def cos(self, angle):
        """Calculate cosine (angle in degrees)."""
        return math.cos(math.radians(angle))

    def tan(self, angle):
        """Calculate tangent (angle in degrees)."""
        return math.tan(math.radians(angle))

    def log(self, number, base=10):
        """Calculate logarithm."""
        if number <= 0:
            return "Error: Cannot calculate logarithm of non-positive number"
        return math.log(number, base)

    def evaluate_expression(self, expression):
        """Evaluate a mathematical expression."""
        try:
            # Basic safety check
            allowed_chars = set('0123456789+-*/()%. ')
            if not all(c in allowed_chars for c in expression):
                return "Error: Invalid characters in expression"
            
            result = eval(expression)
            return result
        except ZeroDivisionError:
            return "Error: Division by zero"
        except Exception as e:
            return f"Error: Invalid expression - {str(e)}"

def print_help():
    """Print help message."""
    help_text = """
Calculator CLI - Perform mathematical calculations

Usage:
    python calculator.py <operation> <numbers...>
    python calculator.py eval "<expression>"

Basic Operations:
    add <numbers...>              Add numbers
    subtract <numbers...>         Subtract numbers
    multiply <numbers...>         Multiply numbers
    divide <numbers...>           Divide numbers
    power <base> <exponent>       Calculate power
    sqrt <number>                 Calculate square root
    percentage <value> <percent>  Calculate percentage

Trigonometric Functions (angles in degrees):
    sin <angle>                   Calculate sine
    cos <angle>                   Calculate cosine
    tan <angle>                   Calculate tangent

Logarithmic:
    log <number> [base]           Calculate logarithm (default base 10)

Expression Evaluation:
    eval "<expression>"           Evaluate a mathematical expression

Examples:
    python calculator.py add 5 10 15
    python calculator.py multiply 4 7 2
    python calculator.py divide 100 5
    python calculator.py power 2 8
    python calculator.py sqrt 144
    python calculator.py percentage 200 15
    python calculator.py sin 30
    python calculator.py log 100
    python calculator.py eval "2 + 3 * 4"
    python calculator.py eval "(10 + 5) * 2"

Note: For eval command, use quotes around the expression.
    """
    print(help_text)

def main():
    if len(sys.argv) < 2:
        print_help()
        return

    calc = Calculator()
    operation = sys.argv[1].lower()

    if operation == 'help':
        print_help()
        return

    if operation == 'eval':
        if len(sys.argv) < 3:
            print("✗ Error: Please provide an expression.")
            return
        expression = ' '.join(sys.argv[2:])
        result = calc.evaluate_expression(expression)
        print(f"\n{expression} = {result}\n")
        return

    if operation not in calc.operations:
        print(f"✗ Error: Unknown operation '{operation}'")
        print_help()
        return

    # Parse numbers from arguments
    try:
        numbers = [float(arg) for arg in sys.argv[2:]]
    except ValueError:
        print("✗ Error: Invalid number format")
        return

    if not numbers:
        print("✗ Error: No numbers provided")
        return

    # Execute operation
    try:
        if operation in ['add', 'subtract', 'multiply', 'divide']:
            result = calc.operations[operation](*numbers)
        elif operation == 'power':
            if len(numbers) != 2:
                print("✗ Error: Power operation requires exactly 2 numbers (base and exponent)")
                return
            result = calc.operations[operation](numbers[0], numbers[1])
        elif operation == 'sqrt':
            if len(numbers) != 1:
                print("✗ Error: Square root operation requires exactly 1 number")
                return
            result = calc.operations[operation](numbers[0])
        elif operation == 'percentage':
            if len(numbers) != 2:
                print("✗ Error: Percentage operation requires exactly 2 numbers (value and percent)")
                return
            result = calc.operations[operation](numbers[0], numbers[1])
        elif operation in ['sin', 'cos', 'tan']:
            if len(numbers) != 1:
                print(f"✗ Error: {operation.upper()} operation requires exactly 1 number (angle in degrees)")
                return
            result = calc.operations[operation](numbers[0])
        elif operation == 'log':
            if len(numbers) == 1:
                result = calc.operations[operation](numbers[0])
            elif len(numbers) == 2:
                result = calc.operations[operation](numbers[0], numbers[1])
            else:
                print("✗ Error: Log operation requires 1 or 2 numbers (number and optional base)")
                return
        else:
            result = calc.operations[operation](*numbers)

        # Format output
        if isinstance(result, str) and result.startswith("Error"):
            print(f"\n✗ {result}\n")
        else:
            # Format the operation string
            if operation in ['add', 'subtract', 'multiply', 'divide']:
                op_symbols = {'add': '+', 'subtract': '-', 'multiply': '×', 'divide': '÷'}
                symbol = op_symbols[operation]
                expression = f" {symbol} ".join(str(n) for n in numbers)
                print(f"\n{expression} = {result}\n")
            elif operation == 'power':
                print(f"\n{numbers[0]} ^ {numbers[1]} = {result}\n")
            elif operation == 'sqrt':
                print(f"\n√{numbers[0]} = {result}\n")
            elif operation == 'percentage':
                print(f"\n{numbers[1]}% of {numbers[0]} = {result}\n")
            elif operation in ['sin', 'cos', 'tan']:
                print(f"\n{operation}({numbers[0]}°) = {result}\n")
            elif operation == 'log':
                if len(numbers) == 1:
                    print(f"\nlog₁₀({numbers[0]}) = {result}\n")
                else:
                    print(f"\nlog_{int(numbers[1])}({numbers[0]}) = {result}\n")
            else:
                print(f"\nResult: {result}\n")

    except Exception as e:
        print(f"\n✗ Error: {str(e)}\n")

if __name__ == '__main__':
    main()
