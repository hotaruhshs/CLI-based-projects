# Calculator CLI

A command-line calculator with support for basic arithmetic, advanced mathematical operations, and expression evaluation.

## Features

- Basic arithmetic operations (add, subtract, multiply, divide)
- Advanced operations (power, square root, percentage)
- Trigonometric functions (sin, cos, tan)
- Logarithmic functions
- Expression evaluation
- Clean and formatted output

## Usage

### Basic Operations

```bash
# Addition
python calculator.py add 5 10 15 20

# Subtraction
python calculator.py subtract 100 25 10

# Multiplication
python calculator.py multiply 4 7 2

# Division
python calculator.py divide 100 5 2
```

### Advanced Operations

```bash
# Power (base ^ exponent)
python calculator.py power 2 8

# Square root
python calculator.py sqrt 144

# Percentage (percent% of value)
python calculator.py percentage 200 15
```

### Trigonometric Functions

```bash
# Sine (angle in degrees)
python calculator.py sin 30

# Cosine
python calculator.py cos 60

# Tangent
python calculator.py tan 45
```

### Logarithm

```bash
# Log base 10 (default)
python calculator.py log 100

# Log with custom base
python calculator.py log 8 2
```

### Expression Evaluation

```bash
# Evaluate expressions (use quotes)
python calculator.py eval "2 + 3 * 4"
python calculator.py eval "(10 + 5) * 2"
python calculator.py eval "100 / 4 + 10"
```

### Help

```bash
python calculator.py help
```

## Requirements

- Python 3.6+
- No external dependencies (uses only standard library)

## Examples

```bash
$ python calculator.py add 5 10 15
5.0 + 10.0 + 15.0 = 30.0

$ python calculator.py power 2 10
2.0 ^ 10.0 = 1024.0

$ python calculator.py sqrt 144
√144.0 = 12.0

$ python calculator.py percentage 200 15
15.0% of 200.0 = 30.0

$ python calculator.py sin 30
sin(30.0°) = 0.5

$ python calculator.py eval "2 + 3 * 4"
2 + 3 * 4 = 14.0
```
