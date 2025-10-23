# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "The system shall perform addition of two floating-point numbers.",
      "The system shall perform subtraction of two floating-point numbers.",
      "The system shall perform multiplication of two floating-point numbers.",
      "The system shall perform division of two floating-point numbers, raising ValueError when dividing by zero.",
      "The system shall maintain the current calculation result, storing the result of the last performed operation and providing a method to retrieve it.",
      "The system shall provide functionality to reset the calculator state by setting the stored result to 0.0 upon user selection of a clear option.",
      "The system shall display a menu with available operations (Addition, Subtraction, Multiplication, Division, Clear, Exit) and the current result.",
      "The system shall handle user menu selection (accepting choices 1-6) and floating-point number input, including validation of input format and handling invalid entries.",
      "The system shall execute selected operations, get two numbers from the user, perform the operation, and display the result in the format 'num1 operator num2 = result'.",
      "The system shall manage application startup by displaying a welcome message and entering a main loop, and manage termination gracefully with a goodbye message when 'Exit' is selected."
    ],
    "non_functional_requirements": [
      "Operations shall complete within 1 second.",
      "Application shall not exceed 50MB of RAM.",
      "Application shall start within 3 seconds.",
      "System shall handle all input errors gracefully without crashing.",
      "Arithmetic operations shall maintain floating-point precision.",
      "System shall continue operation after handling errors.",
      "Menu options shall be clearly labeled and numbered.",
      "System shall provide immediate feedback for all user actions.",
      "Error messages shall be clear and informative.",
      "Users shall be able to return to the main menu after each operation.",
      "Application shall follow object-oriented design principles.",
      "Business logic shall be separated from the user interface.",
      "Code shall include appropriate comments and documentation."
    ],
    "constraints": [
      "The Calculator Application is a standalone console application, operating independently without external dependencies or network connectivity requirements.",
      "The application must run on cross-platform operating environments (Windows, macOS, Linux).",
      "The application must run in a Python 3.x environment.",
      "The interface is limited to a command-line terminal/console.",
      "The application is limited to basic arithmetic operations (addition, subtraction, multiplication, division).",
      "There is no support for complex mathematical functions.",
      "It is a single-user application with no concurrent usage support.",
      "There is no data persistence between application sessions.",
      "Calculations are limited to floating-point number precision."
    ],
    "uml_entities": [
      {
        "name": "Calculator",
        "attributes": [
          "result: float"
        ],
        "methods": [
          "__init__()",
          "add(a: float, b: float): float",
          "subtract(a: float, b: float): float",
          "multiply(a: float, b: float): float",
          "divide(a: float, b: float): float",
          "getResult(): float",
          "clear(): void"
        ]
      },
      {
        "name": "CalculatorUI",
        "attributes": [
          "calculator: Calculator"
        ],
        "methods": [
          "__init__()",
          "start(): void",
          "showMenu(): void",
          "getNumberInput(prompt: str): float",
          "performCalculation(choice: str): void"
        ]
      }
    ],
    "relationships": [
      {
        "from": "CalculatorUI",
        "to": "Calculator",
        "type": "aggregation",
        "label": "uses"
      }
    ],
    "sequence_diagram": {
      "participants": [
        {
          "name": "User",
          "type": "actor"
        },
        {
          "name": "CalculatorUI",
          "type": "boundary"
        },
        {
          "name": "Calculator",
          "type": "entity"
        }
      ],
      "messages": [
        {
          "order": 1,
          "from": "User",
          "to": "CalculatorUI",
          "message": "start()"
        },
        {
          "order": 2,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "showMenu()"
        },
        {
          "order": 3,
          "from": "CalculatorUI",
          "to": "User",
          "message": "Display menu & current result"
        },
        {
          "order": 4,
          "from": "User",
          "to": "CalculatorUI",
          "message": "Enter choice '1' (Addition)"
        },
        {
          "order": 5,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "getNumberInput(\"Enter first number:\")"
        },
        {
          "order": 6,
          "from": "User",
          "to": "CalculatorUI",
          "message": "Enter number1 (e.g., \"5.0\")"
        },
        {
          "order": 7,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "getNumberInput(\"Enter second number:\")"
        },
        {
          "order": 8,
          "from": "User",
          "to": "CalculatorUI",
          "message": "Enter number2 (e.g., \"3.0\")"
        },
        {
          "order": 9,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "add(number1, number2)"
        },
        {
          "order": 10,
          "from": "Calculator",
          "to": "Calculator",
          "message": "store result = number1 + number2"
        },
        {
          "order": 11,
          "from": "Calculator",
          "to": "CalculatorUI",
          "message": "return sum (result)"
        },
        {
          "order": 12,
          "from": "CalculatorUI",
          "to": "User",
          "message": "Display \"number1 + number2 = result\""
        },
        {
          "order": 13,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "showMenu()"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "User",
          "alias": "A1"
        }
      ],
      "system_boundary": {
        "name": "Calculator Application",
        "use_cases": [
          {
            "name": "Start Application",
            "alias": "UC1"
          },
          {
            "name": "View Calculator Menu",
            "alias": "UC2"
          },
          {
            "name": "Select Menu Option",
            "alias": "UC3"
          },
          {
            "name": "Enter Numerical Input",
            "alias": "UC4"
          },
          {
            "name": "Perform Addition",
            "alias": "UC5"
          },
          {
            "name": "Perform Subtraction",
            "alias": "UC6"
          },
          {
            "name": "Perform Multiplication",
            "alias": "UC7"
          },
          {
            "name": "Perform Division",
            "alias": "UC8"
          },
          {
            "name": "Clear Current Result",
            "alias": "UC9"
          },
          {
            "name": "Exit Application",
            "alias": "UC10"
          }
        ]
      },
      "associations": [
        {
          "from": "A1",
          "to": "UC1"
        },
        {
          "from": "A1",
          "to": "UC2"
        },
        {
          "from": "A1",
          "to": "UC3"
        },
        {
          "from": "A1",
          "to": "UC4"
        },
        {
          "from": "A1",
          "to": "UC5"
        },
        {
          "from": "A1",
          "to": "UC6"
        },
        {
          "from": "A1",
          "to": "UC7"
        },
        {
          "from": "A1",
          "to": "UC8"
        },
        {
          "from": "A1",
          "to": "UC9"
        },
        {
          "from": "A1",
          "to": "UC10"
        }
      ]
    }
  }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-daa0ac8e/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-daa0ac8e/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
