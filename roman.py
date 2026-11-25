"""
roman.py

Converts a Roman numeral string to its integer value.

This module is the "code under test" for the Roman Numerals assignment
(Week 1 - How Much Testing Is Enough?). Following the lesson from
roman.pdf, the goal is NOT to trust "testing by feeling" -- instead we
validate input strictly against the real rules of Roman numerals, so
that malformed numerals like "VX" or "XXC" are rejected instead of
silently producing a wrong number.
"""

import re

# The seven basic symbols and their values (Testing Fundamentals slides,
# "The Basic Symbols")
SYMBOL_VALUES = {
    "I": 1,
    "V": 5,
    "X": 10,
    "L": 50,
    "C": 100,
    "D": 500,
    "M": 1000,
}

# A Roman numeral (1-3999) must match this shape:
#   thousands   : 0-4 M's
#   hundreds    : CM | CD | 0-3 C's (optionally preceded by D)
#   tens        : XC | XL | 0-3 X's (optionally preceded by L)
#   ones        : IX | IV | 0-3 I's (optionally preceded by V)
# This is what rules out invalid combinations such as "VX" or "XXC",
# which the naive "add/subtract by scanning" algorithm alone would not.
_VALID_ROMAN_RE = re.compile(
    r"^M{0,3}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})$"
)


def convert(numeral: str) -> int:
    """Convert a Roman numeral string to an integer.

    Args:
        numeral: A Roman numeral, e.g. "XIV". Case-insensitive.

    Returns:
        The integer value of the numeral (1-3999).

    Raises:
        ValueError: if `numeral` is not a valid Roman numeral (empty,
            contains characters outside I, V, X, L, C, D, M, or breaks
            the subtractive-notation rules, e.g. "VX", "XXC", "IIII").
    """
    if not isinstance(numeral, str) or numeral == "":
        raise ValueError(f"Invalid Roman numeral: {numeral!r}")

    cleaned = numeral.upper()

    if not _VALID_ROMAN_RE.match(cleaned):
        raise ValueError(f"Invalid Roman numeral: {numeral!r}")

    total = 0
    prev_value = 0
    # Walk right to left: if a symbol is smaller than the one after it
    # (already processed), it was a subtractive pair, so subtract it.
    for char in reversed(cleaned):
        value = SYMBOL_VALUES[char]
        if value < prev_value:
            total -= value
        else:
            total += value
            prev_value = value

    return total


def is_valid(numeral: str) -> bool:
    """Return True if `numeral` is a valid Roman numeral, False otherwise.

    This never raises -- it's a safe check you can call before deciding
    whether to convert() the numeral.
    """
    try:
        convert(numeral)
        return True
    except ValueError:
        return False


if __name__ == "__main__":
    # Interactive check: type a Roman numeral, get told if it's valid,
    # and see its integer value if it is.
    user_input = input("Enter a Roman numeral: ").strip()

    if is_valid(user_input):
        print(f"'{user_input}' is a VALID Roman numeral -> {convert(user_input)}")
    else:
        print(f"'{user_input}' is NOT a valid Roman numeral.")
