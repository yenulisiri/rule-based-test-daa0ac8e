import unittest
from unittest.mock import patch, MagicMock, call
from io import StringIO
import sys
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add(self):
        result = self.calculator.add(5.5, 3.2)
        self.assertEqual(result, 8.7)
        self.assertEqual(self.calculator.result, 8.7)

    def test_add_negative_and_zero(self):
        result1 = self.calculator.add(-7.5, 7.5)
        self.assertEqual(result1, 0.0)
        self.assertEqual(self.calculator.result, 0.0)
        result2 = self.calculator.add(10.0, 0.0)
        self.assertEqual(result2, 10.0)
        self.assertEqual(self.calculator.result, 10.0)

    def test_subtract(self):
        result = self.calculator.subtract(10.5, 3.2)
        self.assertEqual(result, 7.3)
        self.assertEqual(self.calculator.result, 7.3)

    def test_subtract_negative_and_zero(self):
        result = self.calculator.subtract(-5.0, 2.5)
        self.assertEqual(result, -7.5)
        self.assertEqual(self.calculator.result, -7.5)

    def test_multiply(self):
        result = self.calculator.multiply(12.34, 5.67)
        self.assertAlmostEqual(result, 70.0978)
        self.assertAlmostEqual(self.calculator.result, 70.0978)

    def test_multiply_zero_negative(self):
        result = self.calculator.multiply(-10.5, 0.0)
        self.assertEqual(result, 0.0)
        self.assertEqual(self.calculator.result, 0.0)

    def test_divide(self):
        result = self.calculator.divide(10.0, 2.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.result, 5.0)

    def test_divide_negative(self):
        result = self.calculator.divide(-7.5, 2.5)
        self.assertEqual(result, -3.0)
        self.assertEqual(self.calculator.result, -3.0)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(100.0, 0.0)
        self.assertEqual(str(context.exception), "Cannot divide by zero.")

    def test_getResult(self):
        self.calculator.result = 15.0
        self.assertEqual(self.calculator.getResult(), 15.0)

    def test_clear(self):
        captured_output = StringIO()
        sys.stdout = captured_output
        self.calculator.result = 20.0
        self.calculator.clear()
        sys.stdout = sys.__stdout__
        self.assertEqual(self.calculator.result, 0.0)
        self.assertEqual(captured_output.getvalue().strip(), "Calculator cleared. Result set to 0.0.")

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)

    @patch('builtins.input', side_effect=['1', '5.5', '3.2', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_addition(self, mock_stdout, mock_input):
        self.ui.start()
        expected_output = [
            "Welcome to the Console Calculator Application!",
            "\n--- Calculator Menu ---",
            "Current Result: 0.00",
            "1. Addition",
            "2. Subtraction",
            "3. Multiplication",
            "4. Division",
            "5. Clear Result",
            "6. Exit",
            "-----------------------",
            "Enter your choice (1-6): ",
            "Enter first number: ",
            "Enter second number: ",
            "5.50 + 3.20 = 8.70",
            "\nPress Enter to continue...",
            "\n--- Calculator Menu ---",
            "Current Result: 8.70",
            "1. Addition",
            "2. Subtraction",
            "3. Multiplication",
            "4. Division",
            "5. Clear Result",
            "6. Exit",
            "-----------------------",
            "Enter your choice (1-6): ",
            "Thank you for using the calculator. Goodbye!"
        ]

        actual_output = mock_stdout.getvalue().splitlines()
        for i, expected_line in enumerate(expected_output):
            if i < len(actual_output):
                self.assertEqual(actual_output[i], expected_line)
            else:
                self.fail(f"Expected output not found: {expected_line}")

    @patch('builtins.input', side_effect=['2', '10.5', '3.2', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_subtraction(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("10.50 - 3.20 = 7.30", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['3', '12.34', '5.67', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_multiplication(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("12.34 * 5.67 = 70.10", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['4', '10.0', '2.0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_division(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("10.00 / 2.00 = 5.00", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['4', '10.0', '0.0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_division_by_zero(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Error: Cannot divide by zero.", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_clear(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Result has been cleared.", mock_stdout.getvalue())
        self.assertIn("Calculator cleared. Result set to 0.0.", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_invalid_choice(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Invalid choice. Please enter a number between 1 and 6.", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['1', 'abc', '5.0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_getNumberInput_invalid_input(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Invalid input. Please enter a valid number.", mock_stdout.getvalue())
        self.assertIn("Enter first number: ", mock_stdout.getvalue())

    def test_getNumberInput_valid_input(self):
        with patch('builtins.input', return_value='123.45'):
            result = self.ui.getNumberInput("Enter a number: ")
            self.assertEqual(result, 123.45)

    @patch('builtins.input', side_effect=['6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_exit(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Thank you for using the calculator. Goodbye!", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_performCalculation_add(self, mock_stdout, mock_input):
        self.ui.performCalculation('1')
        self.assertIn("5.00 + 3.00 = 8.00", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_performCalculation_clear(self, mock_stdout, mock_input):
        self.ui.performCalculation('5')
        self.assertIn("Result has been cleared.", mock_stdout.getvalue())
        self.assertEqual(self.calculator.getResult(), 0.0)

if __name__ == '__main__':
    unittest.main()