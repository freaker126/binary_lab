import re
import shutil
import sys


def text_to_ascii_binary(text: str) -> str:
    return " ".join(f"{byte:08b}" for byte in text.encode("utf-8"))


def binary_to_text(binary_str: str) -> str:
    tokens = binary_str.strip().split()
    chars = []
    for token in tokens:
        if not set(token) <= {"0", "1"}:
            raise ValueError(f"Invalid binary token: '{token}'")
        chars.append(chr(int(token, 2)))
    return "".join(chars)


def build_columns_reference() -> tuple[list[str], list[str], list[str]]:
    """Return three fixed reference columns: A-M, N-Z, and 1-10."""
    col_am = ["=== A-M (ASCII) ==="]
    for code in range(ord("A"), ord("M") + 1):
        col_am.append(f"{chr(code)}: {code:08b}")

    col_nz = ["=== N-Z (ASCII) ==="]
    for code in range(ord("N"), ord("Z") + 1):
        col_nz.append(f"{chr(code)}: {code:08b}")

    col_num = ["=== 1-10 (Num / ASCII) ==="]
    for n in range(1, 11):
        num_bin = f"{n:b}"
        if n <= 9:
            asc_bin = f"{ord(str(n)):08b}"
            col_num.append(f"{n:>2}: {num_bin:<5} | {asc_bin}")
        else:
            col_num.append(f"{n:>2}: {num_bin:<5} | 10={text_to_ascii_binary('10')}")

    return col_am, col_nz, col_num


def solve_binary_expr(expr: str) -> list[str]:
    """Solve binary expressions like '1000*1000', '1001*1001=', '1010+110'."""
    cleaned = expr.replace("=", "").strip()
    m = re.fullmatch(r"\s*([01]+)\s*([+\-*/xX])\s*([01]+)\s*", cleaned)
    if not m:
        raise ValueError("Use two binary numbers and an operator (+, -, *, /), e.g. 1000*1000")

    b1, op, b2 = m.group(1), m.group(2), m.group(3)
    n1, n2 = int(b1, 2), int(b2, 2)

    if op in {"*", "x", "X"}:
        res = n1 * n2
        sym = "*"
    elif op == "+":
        res = n1 + n2
        sym = "+"
    elif op == "-":
        res = n1 - n2
        sym = "-"
    else:
        if n2 == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        res = n1 // n2
        sym = "//"

    res_bin = f"{res:b}" if res >= 0 else f"-{abs(res):b}"
    ascii_line = f"{n1}{sym}{n2}={res}"
    return [
        f"Bin Math : {b1} {sym} {b2} = {res_bin}",
        f"Decimal  : {n1} {sym} {n2} = {res}",
        f"Text     : {ascii_line}",
        f"ASCII Bin: {text_to_ascii_binary(ascii_line)}",
    ]


def solve_decimal_expr(expr: str) -> list[str]:
    """Solve decimal expressions like '8*8', '9*9=', '9 * 9 = 81'."""
    cleaned = expr.replace("=", "").strip()
    m = re.fullmatch(r"\s*(\d+)\s*([+\-*/xX])\s*(\d+)\s*", cleaned)
    if not m:
        raise ValueError("Invalid math expression")

    n1, op, n2 = int(m.group(1)), m.group(2), int(m.group(3))
    if op in {"*", "x", "X"}:
        res = n1 * n2
        sym = "*"
    elif op == "+":
        res = n1 + n2
        sym = "+"
    elif op == "-":
        res = n1 - n2
        sym = "-"
    else:
        if n2 == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        res = n1 // n2
        sym = "//"

    ascii_line = f"{n1}{sym}{n2}={res}"
    return [
        f"Decimal  : {n1} {sym} {n2} = {res}",
        f"Num Bin  : {n1:b} {sym} {n2:b} = {res:b}",
        f"Text     : {ascii_line}",
        f"ASCII Bin: {text_to_ascii_binary(ascii_line)}",
    ]


def wrap_lines(lines: list[str], width: int) -> list[str]:
    wrapped: list[str] = []
    for line in lines:
        if not line:
            wrapped.append("")
            continue
        while len(line) > width:
            wrapped.append(line[:width])
            line = line[width:]
        wrapped.append(line)
    return wrapped


def render_four_columns(
    left_lines: list[str],
    col_am: list[str],
    col_nz: list[str],
    col_num: list[str],
) -> str:
    """Render 4 side-by-side columns with fixed-height alignment."""
    term_width = shutil.get_terminal_size((140, 35)).columns
    w_am = max(len(x) for x in col_am)
    w_nz = max(len(x) for x in col_nz)
    w_num = max(len(x) for x in col_num)
    sep = "  |  "
    fixed_ref_width = w_am + w_nz + w_num + (len(sep) * 3)
    w_left = max(36, term_width - fixed_ref_width)

    fixed_height = max(len(col_am), len(col_nz), len(col_num))
    c1 = wrap_lines(left_lines, w_left)[:fixed_height]
    c1 += [""] * (fixed_height - len(c1))

    c2 = col_am + [""] * (fixed_height - len(col_am))
    c3 = col_nz + [""] * (fixed_height - len(col_nz))
    c4 = col_num + [""] * (fixed_height - len(col_num))

    rows = []
    for i in range(fixed_height):
        rows.append(
            f"{c1[i]:<{w_left}}{sep}"
            f"{c2[i]:<{w_am}}{sep}"
            f"{c3[i]:<{w_nz}}{sep}"
            f"{c4[i]:<{w_num}}"
        )
    return "\n".join(rows)


def interactive_mode() -> None:
    col_am, col_nz, col_num = build_columns_reference()
    left_lines = [
        "=== TRANSLATOR & MATH ===",
        "Try: 1000*1000 | 1000000 | 9*9= | hi",
        "-" * 34,
        *solve_binary_expr("1000*1000"),
    ]

    while True:
        print("\033[2J\033[H", end="")
        print(render_four_columns(left_lines, col_am, col_nz, col_num))
        try:
            user_input = input("\nPrompt > ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye!")
            break

        if not user_input:
            continue
        if user_input.lower() in {"quit", "exit"}:
            print("Bye!")
            break

        left_lines = [
            "=== TRANSLATOR & MATH ===",
            f"Input    : {user_input}",
            "-" * 34,
        ]

        if re.fullmatch(r"\s*[01]+\s*[+\-*/xX]\s*[01]+\s*=?\s*", user_input):
            try:
                left_lines.extend(solve_binary_expr(user_input))
            except Exception as err:
                left_lines.append(f"Error    : {err}")

        elif re.fullmatch(r"\s*\d+\s*[+\-*/xX]\s*\d+\s*=?\s*", user_input):
            try:
                left_lines.extend(solve_decimal_expr(user_input))
            except Exception as err:
                left_lines.append(f"Error    : {err}")

        elif set(user_input) <= {"0", "1", " "} and " " in user_input.strip():
            try:
                left_lines.append(f"Decoded  : {binary_to_text(user_input)}")
            except Exception as err:
                left_lines.append(f"Error    : {err}")

        elif re.fullmatch(r"[01]+", user_input):
            val = int(user_input, 2)
            left_lines.append(f"Decimal  : {val}")
            left_lines.append(f"Hex      : 0x{val:X}")
            if len(user_input) == 8:
                ch = chr(val) if 32 <= val <= 126 else "(non-printable)"
                left_lines.append(f"ASCII Ch : {ch}")

        else:
            left_lines.append(f"ASCII Bin: {text_to_ascii_binary(user_input)}")


def main() -> None:
    if len(sys.argv) > 1:
        expr = " ".join(sys.argv[1:])
        if re.fullmatch(r"\s*[01]+\s*[+\-*/xX]\s*[01]+\s*=?\s*", expr):
            print("\n".join(solve_binary_expr(expr)))
        elif re.fullmatch(r"\s*\d+\s*[+\-*/xX]\s*\d+\s*=?\s*", expr):
            print("\n".join(solve_decimal_expr(expr)))
        elif re.fullmatch(r"[01]+", expr.strip()):
            print(int(expr.strip(), 2))
        else:
            print(text_to_ascii_binary(expr))
        return
    interactive_mode()


if __name__ == "__main__":
    main()