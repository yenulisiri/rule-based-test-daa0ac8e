class Calculator:
    def __init__(self, result: float=0.0):
        self.result = result
    def add(self, a: float, b: float) -> float:
        self.result = a + b
        return self.result
    def subtract(self, a: float, b: float) -> float:
        self.result = a - b
        return self.result
    def multiply(self, a: float, b: float) -> float:
        self.result = a * b
        return self.result
    def divide(self, a: float, b: float) -> float:
        if b == 0:
            raise ValueError("Cannot divide by zero.")
        self.result = a / b
        return self.result
    def getResult(self) -> float:
        return self.result
    def clear(self) -> None:
        self.result = 0.0
        print("Calculator cleared. Result set to 0.0.")

class CalculatorUI:
    def __init__(self, calculator: Calculator=None, uses 1=None):
        self.calculator = calculator
        self.uses 1 = uses 1
    def start(self) -> None:
        print("Welcome to the Console Calculator Application!")
        while True:
            self.showMenu()
            choice = input("Enter your choice (1-6): ").strip()
            if choice == '6':
                print("Thank you for using the calculator. Goodbye!")
                break
            elif choice in ['1', '2', '3', '4', '5']:
                self.performCalculation(choice)
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")
            print("\nPress Enter to continue...")
            input() # Pause for user to see output before clearing/menu redraw
    def showMenu(self) -> None:
        print("\n--- Calculator Menu ---")
        print(f"Current Result: {self.calculator.getResult():.2f}")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Clear Result")
        print("6. Exit")
        print("-----------------------")
    def getNumberInput(self, prompt: str) -> float:
        while True:
            try:
                value = float(input(prompt))
                return value
            except ValueError:
                print("Invalid input. Please enter a valid number.")
    def performCalculation(self, choice: str) -> None:
        if choice == '5':
            self.calculator.clear()
            print("Result has been cleared.")
            return
        num1 = self.getNumberInput("Enter first number: ")
        num2 = self.getNumberInput("Enter second number: ")
        try:
            operator_symbol = ""
            if choice == '1':
                result = self.calculator.add(num1, num2)
                operator_symbol = "+"
            elif choice == '2':
                result = self.calculator.subtract(num1, num2)
                operator_symbol = "-"
            elif choice == '3':
                result = self.calculator.multiply(num1, num2)
                operator_symbol = "*"
            elif choice == '4':
                result = self.calculator.divide(num1, num2)
                operator_symbol = "/"
            print(f"{num1:.2f} {operator_symbol} {num2:.2f} = {result:.2f}")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    calculator = Calculator()
    try:
        calculator_ui = CalculatorUI(calculator)
    except TypeError:
        calculator_ui = CalculatorUI()
    if hasattr(calculator_ui, 'calculator') and getattr(calculator_ui, 'calculator', None) is None:
        setattr(calculator_ui, 'calculator', calculator)
    if hasattr(calculator_ui, 'start') and callable(getattr(calculator_ui, 'start')):
        calculator_ui.start()

