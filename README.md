# Binary

A lightweight Python terminal tool (`bin_lab.py`) for translating between text and 8-bit ASCII binary, decoding binary numbers, running basic binary and decimal math, and keeping `A–Z` and `1–10` binary references visible side by side.

## Features

- **4-Column Terminal View:** Displays your translator/math output on the left alongside `A–M` and `N–Z` (8-bit ASCII binary) and `1–10` (numeric binary and digit ASCII).
- **Text to 8-Bit Binary:** Type plain text (such as `hello world`) to see its 8-bit ASCII binary bytes.
- **Binary to Text & Numbers:** Type space-separated binary bytes (such as `01001000 01101001`) to decode text, or a single binary number (such as `1000000` or `01000000`) to see its decimal and hex values.
- **Binary & Decimal Math:** Type expressions like `1000*1000` or `9*9=` to see the result in binary, decimal, and ASCII text binary.
- **Zero Dependencies:** Uses only Python's built-in standard library.

## Requirements

- Python 3.8+
- A wide terminal window (around 120+ columns) for the full 4-column side-by-side view

## How to Run

Start the interactive terminal view:

```bash
python3 bin_lab.py
