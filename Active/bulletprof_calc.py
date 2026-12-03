# REQUIREMENTS
# •	The user types one line: number, operator, number.
# •	Supported operators: +, -, *, /.
# •	Results must be exact for decimals: 0.1 + 0.2 must print 0.3.
# •	Errors print a clear message to stderr, and the program continues.
# •	q or quit exits. Ctrl+C and Ctrl+D exit politely.
# •	Rejected: empty input, wrong number of parts, unknown operators, nan, inf, division by zero.


from decimal import Decimal, InvalidOperation
import sys

OPS = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b,
}

def print_error(message):
    print(f"Error: {message}", file=sys.stderr)

def format_decimal(value):
    # Strip trailing zeros and unnecessary decimal point (e.g., 5.00 -> 5, 0.30 -> 0.3)
    text = format(value, "f")
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    return "0" if text == "-0" else text

def evaluate_line(line):
    parts = line.split()
    if len(parts) != 3:
        raise ValueError("Expected format: <number> <operator> <number>")

    left_str, op, right_str = parts

    if op not in OPS:
        raise ValueError(f"Unknown operator '{op}'. Use +, -, *, or /.")

    try:
        left = Decimal(left_str)
        right = Decimal(right_str)
    except InvalidOperation:
        raise ValueError("Both operands must be valid numbers.")

    if not left.is_finite() or not right.is_finite():
        raise ValueError("NaN and Infinity are not supported.")

    try:
        result = OPS[op](left, right)
    except ZeroDivisionError:
        raise ValueError("Division by zero is not allowed.")

    return format_decimal(result)

def main():
    while True:
        try:
            line = input("> ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nExiting politely. Goodbye!")
            break

        if not line:
            print_error("Empty input. Type a calculation or 'quit' to exit.")
            continue

        if line.lower() in ("q", "quit"):
            print("Goodbye!")
            break

        try:
            answer = evaluate_line(line)
            print(answer)
        except ValueError as err:
            print_error(err)

if __name__ == "__main__":
    main()
