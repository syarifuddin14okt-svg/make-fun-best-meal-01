#!/usr/bin/env python3
"""The Best Meal You Ever Had — one sentence, at most 200 characters.

Writes the sentence to /output/entry.txt and asserts the gate:
UTF-8 text, 1-200 characters, not whitespace-only, one sentence.
"""

import os

LINE = "At two in the morning, on the tailgate of my uncle's pickup, I ate cold fried chicken straight from the box, grease on my fingers, while the whole street finally went quiet."

def verify_output():
    with open("/output/entry.txt", "rb") as f:
        data = f.read()
    assert data.decode("utf-8") == LINE, "output bytes differ from LINE"
    print(f"verified {len(data)} bytes, byte-identical")

def main():
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    assert LINE.strip(), "line must not be whitespace-only"
    assert LINE.endswith("."), "line must end with a full stop"
    assert LINE.count(".") == 1, "line must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to /output/entry.txt")
    verify_output()

if __name__ == "__main__":
    main()
