"""
KidZone Math Engine

Offline mathematics engine for KidZone AI.
"""

import math
import re


def solve_math(question):

    """
    Solves mathematics questions.
    """

    question = question.lower().strip()

    # --------------------------------
    # Percentage
    # --------------------------------

    match = re.search(r'(\d+)\s*%\s*of\s*(\d+)', question)

    if match:

        percent = float(match.group(1))
        number = float(match.group(2))

        answer = (percent / 100) * number

        return f"📊 {percent}% of {number} = {answer:g}"

    # --------------------------------
    # Square Root
    # --------------------------------

    match = re.search(r'(square root of|sqrt)\s*(\d+)', question)

    if match:

        number = float(match.group(2))

        return f"√{number:g} = {math.sqrt(number):g}"

    # --------------------------------
    # Power
    # --------------------------------

    match = re.search(r'(\d+)\s*(\^|\*\*)\s*(\d+)', question)

    if match:

        a = float(match.group(1))
        b = float(match.group(3))

        return f"{a:g}^{b:g} = {a**b:g}"

    # --------------------------------
    # Multiplication Table
    # --------------------------------

    match = re.search(r'table of (\d+)', question)

    if match:

        n = int(match.group(1))

        lines = []

        for i in range(1, 13):

            lines.append(f"{n} × {i} = {n*i}")

        return "📚 Multiplication Table\n\n" + "\n".join(lines)
        # --------------------------------
    # Even / Odd
    # --------------------------------

    match = re.search(r'(even|odd)\s+(\d+)', question)

    if match:

        number = int(match.group(2))

        if number % 2 == 0:
            return f"🔢 {number} is an EVEN number."
        else:
            return f"🔢 {number} is an ODD number."

    # --------------------------------
    # Area of Rectangle
    # Example:
    # area 5 8
    # --------------------------------

    match = re.search(r'area\s+(\d+)\s+(\d+)', question)

    if match:

        length = float(match.group(1))
        width = float(match.group(2))

        area = length * width

        return (
            f"📐 Area of rectangle\n\n"
            f"Length = {length:g}\n"
            f"Width = {width:g}\n\n"
            f"Area = {area:g}"
        )

    # --------------------------------
    # Perimeter of Rectangle
    # Example:
    # perimeter 8 5
    # --------------------------------

    match = re.search(r'perimeter\s+(\d+)\s+(\d+)', question)

    if match:

        length = float(match.group(1))
        width = float(match.group(2))

        perimeter = 2 * (length + width)

        return (
            f"📏 Perimeter of rectangle\n\n"
            f"Length = {length:g}\n"
            f"Width = {width:g}\n\n"
            f"Perimeter = {perimeter:g}"
        )

    # --------------------------------
    # Basic Arithmetic
    # --------------------------------

    expression = question.replace("x", "*").replace("×", "*").replace("÷", "/")

    try:

        if re.fullmatch(r"[0-9\.\+\-\*\/\(\)\s]+", expression):

            answer = eval(expression, {"__builtins__": {}}, {})

            if isinstance(answer, float):

                if answer.is_integer():

                    answer = int(answer)

            return f"🧮 Answer: {answer}"

    except Exception:

        pass

    # --------------------------------
    # No Maths Found
    # --------------------------------

    return None