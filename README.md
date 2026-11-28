# Binary

A lightweight Python terminal tool (`bin_lab.py`) for translating between text and 8-bit ASCII binary, decoding binary numbers, running basic binary and decimal math, and keeping A–Z and 1–10 binary references visible side by side.

## Features

- **4-Column Terminal View:** Displays your translator and math output on the left alongside A–M and N–Z (8-bit ASCII binary) and 1–10 (numeric binary and digit ASCII).
- **Text to 8-Bit Binary:** Type plain text (such as `hello world`) to see its 8-bit ASCII binary bytes.
- **Binary to Text and Numbers:** Type space-separated binary bytes (such as `01001000 01101001`) to decode text, or a single binary number (such as `1000000` or `01000000`) to see its decimal and hex values.
- **Binary and Decimal Math:** Type expressions like `1000*1000` or `9*9=` to see the result in binary, decimal, and ASCII text binary.
- **Zero Dependencies:** Uses only Python's built-in standard library.

## Requirements

- Python 3.8+
- A wide terminal window (around 120+ columns) for the full 4-column side-by-side view

## How to Run

Start the interactive terminal view:

python3 bin_lab.py

Or pass an input directly from the command line:

python3 bin_lab.py hello world
python3 bin_lab.py 1000*1000
python3 bin_lab.py 1000000

## Example Inputs at Prompt >

| Input | What It Does |
| :--- | :--- |
| `hello world` | Converts text to 8-bit ASCII binary |
| `01001000 01101001` | Decodes space-separated binary bytes into text (`Hi`) |
| `1000000` | Converts binary `1000000` to decimal (`64`) and hex (`0x40`) |
| `1000*1000` | Multiplies binary `1000` (`8`) by `1000` (`8`) to get `1000000` (`64`) |
| `9*9=` | Shows `9 * 9 = 81`, numeric binary (`1001 * 1001 = 1010001`), and ASCII binary for `9*9=81` |
| `quit` | Exits the interactive prompt |

## License

This project is licensed under the [MIT License](LICENSE).
