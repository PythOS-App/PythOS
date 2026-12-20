import ast
import ftxtdeps as ftd
import math
import operator
import time
import logdeps as log

# Supported operators mapped to their Python functions
OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,  # Integer division (//)
    ast.Mod: operator.mod,            # Modulo (%)
    ast.Pow: operator.pow,            # Indices (** or ^)
    ast.USub: operator.neg,           # Negative numbers (e.g., -5)
    ast.UAdd: operator.pos,           # Positive numbers (e.g., +5)
}

# Safe allow-list of mathematical functions
FUNCTIONS = {
    "sqrt": math.sqrt,
    "sin": math.sin,
    "cos": math.cos,
    "tan": math.tan,
    "asin": math.asin,
    "acos": math.acos,
    "atan": math.atan,
    "log": math.log10,      # Base-10 logarithm
    "ln": math.log,         # Natural logarithm
    "abs": abs,
    "round": round,
    "ceil": math.ceil,
    "floor": math.floor,
    "rad": math.radians,    # Degrees -> Radians (useful for sin/cos)
    "deg": math.degrees,    # Radians -> Degrees
}

# Safe allow-list of mathematical constants
CONSTANTS = {
    "pi": math.pi,
    "e": math.e,
    "tau": math.tau,
}

def evaluate_node(node):
    # Recursively evaluates an AST node following BIDMAS rules.
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value

    elif isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
        left = evaluate_node(node.left)
        right = evaluate_node(node.right)
        return OPERATORS[type(node.op)](left, right)

    elif isinstance(node, ast.UnaryOp) and type(node.op) in OPERATORS:
        operand = evaluate_node(node.operand)
        return OPERATORS[type(node.op)](operand)

    # Handle mathematical constants (e.g., pi, e)
    elif isinstance(node, ast.Name):
        func_name = node.id.lower()
        if func_name in CONSTANTS:
            return CONSTANTS[func_name]
        log.addEntry(3, "calc", f"Unknown constant: '{node.id}'")
        raise ValueError(f"Unknown constant: '{node.id}'")

    # Handle mathematical function calls (e.g., sqrt(16), sin(pi / 2))
    elif isinstance(node, ast.Call):
        # Ensure it's a direct function call (like sqrt(x)) and not an attribute (like os.system())
        if not isinstance(node.func, ast.Name):
            log.addEntry(3, "calc", "Invalid function call.")
            raise ValueError("Invalid function call.")
        
        func_name = node.func.id.lower()
        if func_name not in FUNCTIONS:
            log.addEntry(3, "calc", f"Unsupported function: '{node.func.id}'")
            raise ValueError(f"Unsupported function: '{node.func.id}'")
        
        # Disallow keyword arguments (e.g., round(x, ndigits=2)) for simplicity and safety
        if node.keywords:
            log.addEntry(3, "calc", "Keyword arguments are not supported.")
            raise ValueError("Keyword arguments are not supported.")

        # Evaluate each argument inside the parentheses recursively
        args = [evaluate_node(arg) for arg in node.args]
        return FUNCTIONS[func_name](*args)

    else:
        log.addEntry(3, "calc", f"Unsupported operation or syntax: {ast.dump(node)}")
        raise ValueError("Unsupported operation or syntax.")

def calculate(expression):
    # Replace '^' with '**' so users can type indices either way
    expression = expression.replace('^', '**')
    # Parse the string into an AST (automatically handles BIDMAS)
    tree = ast.parse(expression, mode='eval')
    return evaluate_node(tree.body)

def appLoop():
    time.sleep(0.25)  # Give VS Code's terminal time to finish launching
    
    while True:
        ftd.Screen.CLEAR()
        print(f"{ftd.Style.BOLD}PythOS Calculator{ftd.Style.RESET}")
        print(f"{ftd.Style.DIM}Type 'exit' to close.{ftd.Style.RESET}\n")
        
        user_input = input("> ").strip()
        log.addEntry(1, "calc", f"User input: {user_input}")
        
        if user_input.lower() == 'exit':
            ftd.Screen.CLEAR()
            break
        if not user_input:
            continue

        try:
            result = calculate(user_input)
            # Clean up tiny floating-point inaccuracies (e.g., sin(pi) -> 0 instead of 1.22e-16)
            if isinstance(result, float) and math.isclose(result, round(result), abs_tol=1e-12):
                result = round(result)
            # Display whole numbers cleanly without '.0'
            if isinstance(result, float) and result.is_integer():
                result = int(result)
                
            print(f"= {result}\n")
            input(f"{ftd.Style.DIM}Press Enter to continue...{ftd.Style.RESET}")
            
        except ZeroDivisionError:
            log.addEntry(3, "calc", "Attempted division by zero.")
            input("Error: Cannot divide by zero. Press Enter...")
        except OverflowError:
            log.addEntry(3, "calc", "Number too large to calculate.")
            input("Error: Number too large to calculate. Press Enter...")
        except ValueError as e:
            # Catches both custom syntax/function errors and math domain errors (like sqrt(-1))
            log.addEntry(3, "calc", f"Value error: {e}")
            input(f"Error: {e}. Press Enter...")
        except (SyntaxError, TypeError):
            log.addEntry(3, "calc", "Invalid mathematical expression.")
            input("Error: Invalid mathematical expression. Press Enter...")

if __name__ == "__main__":
    appLoop()
