import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
from main import Calculator, CalculatorUI


class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_numbers(self):
        self.assertEqual(self.calculator.add(10.5, 20.3), 30.8)
        self.assertEqual(self.calculator.getResult(), 30.8)

    def test_add_positive_and_negative_numbers(self):
        self.assertEqual(self.calculator.add(15.75, -5.25), 10.5)
        self.assertEqual(self.calculator.getResult(), 10.5)

    def test_subtract_positive_numbers(self):
        self.assertEqual(self.calculator.subtract(15.75, 5.25), 10.5)
        self.assertEqual(self.calculator.getResult(), 10.5)

    def test_subtract_negative_numbers(self):
        self.assertEqual(self.calculator.subtract(-5.5, -2.5), -3.0)
        self.assertEqual(self.calculator.getResult(), -3.0)

    def test_multiply_positive_numbers(self):
        self.assertEqual(self.calculator.multiply(2.5, 4.0), 10.0)
        self.assertEqual(self.calculator.getResult(), 10.0)

    def test_multiply_positive_and_negative_numbers(self):
        self.assertEqual(self.calculator.multiply(2.5, -4.0), -10.0)
        self.assertEqual(self.calculator.getResult(), -10.0)

    def test_divide_positive_numbers(self):
        self.assertEqual(self.calculator.divide(10.0, 2.0), 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_negative_numbers(self):
        self.assertEqual(self.calculator.divide(-10.0, -2.0), 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_by_zero_raises_value_error(self):
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(10.0, 0.0)
        self.assertEqual(str(context.exception), "Cannot divide by zero")

    def test_get_result(self):
        self.calculator.add(5, 3)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_clear(self):
        self.calculator.add(5, 3)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_initial_result_value(self):
        calculator = Calculator(5.0)
        self.assertEqual(calculator.getResult(), 5.0)
        calculator.clear()
        self.assertEqual(calculator.getResult(), 0.0)


class TestCalculatorUI(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()
        self.calculator_ui = CalculatorUI(self.calculator)

    @patch('builtins.input', side_effect=['1', '10.5', '20.3', '0'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_add_operation_from_menu(self, mock_stdout, mock_input):
        self.calculator_ui.start()
        expected_output = "Result: 30.8\nCurrent result: 30.8\nExiting calculator. Goodbye!\n"
        self.assertIn(expected_output, mock_stdout.getvalue())
        self.assertEqual(self.calculator.getResult(), 30.8)

    @patch('builtins.input', side_effect=['2', '15.75', '5.25', '0'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_subtract_operation_from_menu(self, mock_stdout, mock_input):
        self.calculator_ui.start()
        expected_output = "Result: 10.5\nCurrent result: 10.5\nExiting calculator. Goodbye!\n"
        self.assertIn(expected_output, mock_stdout.getvalue())
        self.assertEqual(self.calculator.getResult(), 10.5)

    @patch('builtins.input', side_effect=['3', '2.5', '4.0', '0'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_multiply_operation_from_menu(self, mock_stdout, mock_input):
        self.calculator_ui.start()
        expected_output = "Result: 10.0\nCurrent result: 10.0\nExiting calculator. Goodbye!\n"
        self.assertIn(expected_output, mock_stdout.getvalue())
        self.assertEqual(self.calculator.getResult(), 10.0)

    @patch('builtins.input', side_effect=['4', '10.0', '2.0', '0'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_divide_operation_from_menu(self, mock_stdout, mock_input):
        self.calculator_ui.start()
        expected_output = "Result: 5.0\nCurrent result: 5.0\nExiting calculator. Goodbye!\n"
        self.assertIn(expected_output, mock_stdout.getvalue())
        self.assertEqual(self.calculator.getResult(), 5.0)

    @patch('builtins.input', side_effect=['4', '10.0', '0.0', '0'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_divide_by_zero_from_menu(self, mock_stdout, mock_input):
        self.calculator_ui.start()
        expected_output = "Error: Cannot divide by zero\nCurrent result: 0.0\nExiting calculator. Goodbye!\n"
        self.assertIn(expected_output, mock_stdout.getvalue())
        self.assertEqual(self.calculator.getResult(), 0.0)

    @patch('builtins.input', side_effect=['5', '0'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_clear_operation_from_menu(self, mock_stdout, mock_input):
        self.calculator.add(5, 3)
        self.calculator_ui.start()
        expected_output = "Calculator cleared.\nCurrent result: 0.0\nExiting calculator. Goodbye!\n"
        self.assertIn(expected_output, mock_stdout.getvalue())
        self.assertEqual(self.calculator.getResult(), 0.0)

    @patch('builtins.input', side_effect=['6', '0'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_invalid_choice_from_menu(self, mock_stdout, mock_input):
        self.calculator_ui.start()
        expected_output = "Invalid choice. Please try again.\nCurrent result: 0.0\nExiting calculator. Goodbye!\n"
        self.assertIn(expected_output, mock_stdout.getvalue())
        self.assertEqual(self.calculator.getResult(), 0.0)

    @patch('builtins.input', side_effect=['1', 'abc', '10', 'def', '20', '0'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_invalid_number_input(self, mock_stdout, mock_input):
        self.calculator_ui.start()
        expected_output = "Invalid input. Please enter a valid number.\nResult: 30.0\nCurrent result: 30.0\nExiting calculator. Goodbye!\n"
        self.assertIn(expected_output, mock_stdout.getvalue())
        self.assertEqual(self.calculator.getResult(), 30.0)