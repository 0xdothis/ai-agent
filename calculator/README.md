# Calculator Project

## Overview
This is a Python-based command-line calculator application that evaluates mathematical expressions using basic arithmetic operators (+, -, *, /) with proper operator precedence.

## Project Structure
```
.
├── README.md
├── lorem.txt
├── main.py
├── tests.py
└── pkg/
    ├── __init__.py
    ├── calculator.py
    ├── render.py
    └── morelorem.txt
```

## Installation
The project requires Python 3.6+ and no external dependencies. To use:

1. Clone the repository
2. Ensure you have Python installed (recommended: latest version)

## Usage
Run the calculator using the main script:

```bash
uv run main.py "<expression>"
```

Examples:
```bash
uv run main.py "3 + 5"          # Output: {"expression": "3 + 5", "result": 8}
uv run main.py "10 * 2 / 4"     # Output: {"expression": "10 * 2 / 4", "result": 5}
uv run main.py "15 / 3"         # Output: {"expression": "15 / 3", "result": 5}
```

## How It Works
1. **Main Script** (`main.py`):
   - Parses command-line arguments
   - Initializes the Calculator class
   - Evaluates expressions using the calculator
   - Formats results as JSON output

2. **Calculator Logic** (`pkg/calculator.py`):
   - Uses a dictionary to map operators to lambda functions
   - Implements operator precedence ( * and / have higher precedence than + and - )
   - Uses a stack-based approach to evaluate infix expressions
   - Handles whitespace and token validation

3. **Output Formatting** (`pkg/render.py`):
   - Formats results as JSON objects with "expression" and "result" fields
   - Automatically converts integer results to integers for cleaner output

## Features
- Supports basic arithmetic operations (+, -, *, /)
- Proper operator precedence handling
- Whitespace tolerance
- Error handling for invalid expressions
- JSON-formatted output
- Comprehensive test suite

## Testing
The project includes a comprehensive test suite using Python's unittest framework:

```bash
uv run tests.py
```

Tests cover:
- Basic operations (addition, subtraction, multiplication, division)
- Nested expressions with proper precedence
- Complex mathematical expressions
- Edge cases (empty expressions, invalid operators, insufficient operands)
- Error handling for various invalid inputs

## Example Output
For `uv main.py "8 + 4 * 2"`:
```json
{
  "expression": "8 + 4 * 2",
  "result": 16
}
```

The calculator evaluates multiplication before addition, resulting in 8 + 8 = 16.
