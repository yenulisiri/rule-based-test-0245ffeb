# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "The system shall perform addition of two floating-point numbers (FR-001).",
      "The system shall perform subtraction of two floating-point numbers (FR-002).",
      "The system shall perform multiplication of two floating-point numbers (FR-003).",
      "The system shall perform division of two floating-point numbers (FR-004).",
      "The system shall maintain the current calculation result (FR-005).",
      "The system shall provide functionality to reset the calculator state (FR-006).",
      "The system shall display a menu with available operations (FR-007).",
      "The system shall handle user menu selection and number input (FR-008).",
      "The system shall execute selected operations and display results (FR-009).",
      "The system shall manage application startup and termination (FR-010)."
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
      "Users shall be able to return to main menu after each operation.",
      "Application shall follow object-oriented design principles.",
      "Business logic shall be separated from user interface.",
      "Code shall include appropriate comments and documentation."
    ],
    "constraints": [
      "Application limited to basic arithmetic operations.",
      "No support for complex mathematical functions.",
      "Single-user application (no concurrent usage).",
      "No data persistence between application sessions.",
      "Limited to floating-point number precision.",
      "Application is a standalone console application that operates independently without external dependencies or network connectivity requirements.",
      "Platform: Cross-platform (Windows, macOS, Linux).",
      "Runtime: Python 3.x environment.",
      "Interface: Command-line terminal/console."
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
        "type": "association",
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
          "message": "startApplication()"
        },
        {
          "order": 2,
          "from": "CalculatorUI",
          "to": "User",
          "message": "displayWelcomeMessage()"
        },
        {
          "order": 3,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "mainApplicationLoop()"
        },
        {
          "order": 4,
          "from": "CalculatorUI",
          "to": "User",
          "message": "showMenu(current_result)"
        },
        {
          "order": 5,
          "from": "User",
          "to": "CalculatorUI",
          "message": "selectOperation(\"1\" for Addition)"
        },
        {
          "order": 6,
          "from": "CalculatorUI",
          "to": "User",
          "message": "requestNumber(\"Enter first number:\")"
        },
        {
          "order": 7,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enterNumber(num1)"
        },
        {
          "order": 8,
          "from": "CalculatorUI",
          "to": "User",
          "message": "requestNumber(\"Enter second number:\")"
        },
        {
          "order": 9,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enterNumber(num2)"
        },
        {
          "order": 10,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "add(num1, num2)"
        },
        {
          "order": 11,
          "from": "Calculator",
          "to": "CalculatorUI",
          "message": "return sum"
        },
        {
          "order": 12,
          "from": "CalculatorUI",
          "to": "User",
          "message": "displayCalculationResult(\"num1 + num2 = sum\")"
        },
        {
          "order": 13,
          "from": "CalculatorUI",
          "to": "User",
          "message": "showMenu(new_result)"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "Primary User",
          "alias": "User"
        }
      ],
      "system_boundary": {
        "name": "Calculator Application",
        "use_cases": [
          {
            "name": "Perform Addition",
            "alias": "UC_Add"
          },
          {
            "name": "Perform Subtraction",
            "alias": "UC_Subtract"
          },
          {
            "name": "Perform Multiplication",
            "alias": "UC_Multiply"
          },
          {
            "name": "Perform Division",
            "alias": "UC_Divide"
          },
          {
            "name": "Clear Calculator State",
            "alias": "UC_Clear"
          },
          {
            "name": "Exit Application",
            "alias": "UC_Exit"
          }
        ]
      },
      "associations": [
        {
          "from": "User",
          "to": "UC_Add"
        },
        {
          "from": "User",
          "to": "UC_Subtract"
        },
        {
          "from": "User",
          "to": "UC_Multiply"
        },
        {
          "from": "User",
          "to": "UC_Divide"
        },
        {
          "from": "User",
          "to": "UC_Clear"
        },
        {
          "from": "User",
          "to": "UC_Exit"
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

![Python Tests](https://github.com/yenulisiri/rule-based-test-0245ffeb/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-0245ffeb/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
