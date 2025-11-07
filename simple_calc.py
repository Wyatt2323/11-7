# PSEUDOCODE:
# -------------------------
# 1. Show a prompt explaining supported operations (+, -, *, /) and 'q' to quit.
# 2. Repeatedly:
#    a. Read an expression like "3 + 4" from the user.
#    b. Parse the expression into left operand, operator, right operand.
#    c. Validate and compute the result.
#    d. Print the result or an error message.
# 3. Exit on 'q' or EOF.
# -------------------------

import operator
import sys

OPS = {
    '+': operator.add,
    '-': operator.sub,
    '*': operator.mul,
    '/': operator.truediv,
}

def evaluate(expr):
    parts = expr.strip().split()
    if len(parts) != 3:
        raise ValueError("Expression must be in form: <num> <op> <num>")
    a_str, op, b_str = parts
    if op not in OPS:
        raise ValueError(f"Unsupported operator: {op}")
    a = float(a_str)
    b = float(b_str)
    if op == '/' and b == 0:
        raise ZeroDivisionError("Division by zero")
    return OPS[op](a, b)

def main():
    print("Simple calculator. Enter expressions like: 3 + 4")
    print("Supported operators: + - * /")
    print("Type 'q' or press Ctrl+D to quit.\n")
    while True:
        try:
            expr = input("> ").strip()
        except EOFError:
            print("\nGoodbye!")
            break
        if expr.lower() == 'q':
            print("Goodbye!")
            break
        if not expr:
            continue
        try:
            result = evaluate(expr)
            # If result is integer-valued, display as int
            if result.is_integer():
                result = int(result)
            print("= ", result)
        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    main()