"""
CLI Calculator
A command-line calculator with input validation and history.
"""
# ── Constants ────────────────────────────────────────────────
SUPPORTED_OPS = ["+", "-", "*", "/", "**"]
MAX_HISTORY = 5
VERSION = "1.0"

def calculate(a, operator, b):
    """
    Perform arithmetic on two numbers using the given operator.
    Args:
    a (float): The left-hand operand.
    operator (str): One of +, -, *, /, **
    b (float): The right-hand operand.
    Returns:
    float: The result of the operation.
    Raises:
    ValueError: If operator is not supported.
    ZeroDivisionError: If dividing by zero.
    """
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "**":
        return a ** b
    elif operator == "/":
        if b == 0:
            raise ZeroDivisionError("Division by zero is not allowed.")
        return a / b
    else:
        raise ValueError(
        f"'{operator}' is not a supported operator. Use: + - * / **"
        )
        
def validate_input(num_str):
    """
    Validate and convert a string to a float.
    Args:
    num_str (str): The raw string from user input.
    Returns:
    tuple: (float, None) on success, or (None, str) on failure.
    Examples:
    validate_input("42") -> (42.0, None)
    validate_input("abc") -> (None, "'abc' is not a valid number.")
    """
    num_str = num_str.strip()
    if not num_str:
        return None, "Input cannot be empty."
    if " " in num_str:
        return None, "Enter a single number, not multiple."
    try:
        value = float(num_str)
        import math
        if math.isinf(value):
            return None, "Number is too large to calculate with."
        return value, None
    except ValueError:
        return None, f"'{num_str}' is not a valid number."
    
    
def  parse_expression(expression):
    """
    Parse a user expression string into (number, operator, number).
    Args:
    expression (str): Raw input e.g. '10 + 5' or '2 ** 8'.
    Returns:
    tuple: (float, str, float, None) on success,
    (None, None, None, error_str) on failure.
    """
    
    parts = expression.strip().split()
    # Handle ** which may be entered as '2 ** 8' (3 parts) or without spaces
    if len(parts) != 3:
        return None, None, None,
    "Format: e.g. 10 + 5"
    num1_str, operator, num2_str = parts
    # Validate operator first
    if operator not in SUPPORTED_OPS:
        return None, None, None,
    f"'{operator}' is not a supported operator. Use: + - * / **"
    # Validate both numbers
    a, err = validate_input(num1_str)
    if err:
        return None, None, None, err
    b, err = validate_input(num2_str)
    if err:
        return None, None, None, err
    return a, operator, b, None

def add_to_history(history, entry):
    """
    Add a calculation entry to history, keeping only the last MAX_HISTORY items.
    Args:
    history (list): The current history list (modified in place).
    entry (str): The formatted calculation string to store.
    Returns:
    None
    Examples:
    add_to_history(h, "10.0 + 5.0 = 15.0") # appends to list
    """
    
    if len(history) >= MAX_HISTORY:
        history.pop(0)
    history.append(entry)
        
        
def  show_history(history):
    if not history:
        print(" No calculations yet.")
        return
    print(" --- Last {} Calculations ---".format(len(history)))
    for i, entry in enumerate(history, start=1):
        print(f" [{i}] {entry}")
        
def show_banner():
    """Print the welcome banner when the calculator starts."""
    print("\n ==========================================")
    print(f" Python CLI Calculator v{VERSION}")
    print(" ==========================================")
    print(" Operators: + - * / **")
    print(" Commands: history help quit")
    print(" Format: ")
    print(" ==========================================")
def show_help():
    """Print a quick reference of operators and commands."""
    print("\n Supported Operators:")
    print(" + Addition e.g. 10 + 5")
    print(" - Subtraction e.g. 10 - 5")
    print(" * Multiplication e.g. 10 * 5")
    print(" / Division e.g. 10 / 5")
    print(" ** Exponentiation e.g. 2 ** 8")
    print("\n Commands:")
    print(" history Show last 5 calculations")
    print(" help Show this help message")
    print(" quit Exit the calculator\n")
        
        
def main(): 
    """
    Run the CLI calculator main loop.
    Creates a history list and enters a while loop, accepting
    expressions or commands until the user types 'quit'.
    Returns:
    None
    """
    show_banner()
    history = [] # stores last MAX_HISTORY calculations
    while True:
        try:
            user_input = input(" > ").strip().lower()
        except KeyboardInterrupt:
            print("\n Goodbye! Keep coding.")
            break
        # ── Handle special commands first ──────────────────────
        if user_input in ("quit", "q", "exit"):
            print(" Goodbye! Keep coding.")
            break
        if user_input == "history":
            show_history(history)
            continue
        if user_input in ("help", "h"):
            show_help()
            continue
        if not user_input:
            continue # ignore blank lines
        # ── Parse and evaluate expression ──────────────────────
        a, operator, b, err = parse_expression(user_input)
        if err:
            print(f" Error: {err}")
            continue
        try:
            result = calculate(a, operator, b)
            entry = f"{a} {operator} {b} = {result}"
            add_to_history(history, entry)
            print(f" Result: {result}")
           
        except ZeroDivisionError as e:
            print(f" Error: {e}")
        except ValueError as e:
            print(f" Error: {e}")    
    
# ── Entry point ─────────────────────────────────────────────
if __name__ == "__main__":
    main()
    