"""
test_roman.py

Tests for roman.convert(), written the way Lab 1 (Testing Fundamentals)
teaches: plain `assert` statements, one behavior per test, the AAA
pattern (Arrange, Act, Assert), and pytest.raises() for error cases.

The test cases themselves are NOT chosen "by feeling". They come from
the category list in roman.pdf ("But How Many Cases Are There, Really?"):

    1. A single digit          (I = 1, V = 5)
    2. Multiple (same) digits  (II = 2, III = 3)
    3. Different digits added  (VI = 6, XVI = 16)
    4. Subtractive notation    (IV = 4, IX = 9)
    5. Digit + subtractive     (XIX = 19)
    6. Invalid input           (VX, XXC, ...)

Plus boundary cases (smallest/largest valid numerals) and edge cases
(empty string, lowercase, bad characters), because "normal, boundary,
and invalid" is exactly the systematic approach the course asks us to
practice instead of relying on intuition alone.
"""

import pytest

from roman import convert


# ---------------------------------------------------------------------
# 1. Single digit
# ---------------------------------------------------------------------

def test_single_digit_one():
    numeral = "I"                  # Arrange
    result = convert(numeral)      # Act
    assert result == 1             # Assert


def test_single_digit_five():
    numeral = "V"
    result = convert(numeral)
    assert result == 5


def test_single_digit_ten():
    numeral = "X"
    result = convert(numeral)
    assert result == 10


# ---------------------------------------------------------------------
# 2. Multiple (repeated) digits
# ---------------------------------------------------------------------

def test_repeated_digit_two():
    numeral = "II"
    result = convert(numeral)
    assert result == 2


def test_repeated_digit_three():
    numeral = "III"
    result = convert(numeral)
    assert result == 3


def test_repeated_digit_thirty():
    numeral = "XXX"
    result = convert(numeral)
    assert result == 30


# ---------------------------------------------------------------------
# 3. Different digits added together (largest to smallest, left to right)
# ---------------------------------------------------------------------

def test_different_digits_six():
    numeral = "VI"
    result = convert(numeral)
    assert result == 6


def test_different_digits_sixteen():
    numeral = "XVI"
    result = convert(numeral)
    assert result == 16


def test_different_digits_large_combo():
    numeral = "MCLXVI"        # 1000 + 100 + 50 + 10 + 5 + 1
    result = convert(numeral)
    assert result == 1166


# ---------------------------------------------------------------------
# 4. Subtractive notation
# ---------------------------------------------------------------------

def test_subtractive_four():
    numeral = "IV"
    result = convert(numeral)
    assert result == 4


def test_subtractive_nine():
    numeral = "IX"
    result = convert(numeral)
    assert result == 9


def test_subtractive_forty():
    numeral = "XL"
    result = convert(numeral)
    assert result == 40


def test_subtractive_ninety():
    numeral = "XC"
    result = convert(numeral)
    assert result == 90


def test_subtractive_four_hundred():
    numeral = "CD"
    result = convert(numeral)
    assert result == 400


def test_subtractive_nine_hundred():
    numeral = "CM"
    result = convert(numeral)
    assert result == 900


# ---------------------------------------------------------------------
# 5. Digit + subtractive combined
# ---------------------------------------------------------------------

def test_digit_plus_subtractive_nineteen():
    numeral = "XIX"
    result = convert(numeral)
    assert result == 19


def test_digit_plus_subtractive_year():
    numeral = "MCMXCIV"       # 1994
    result = convert(numeral)
    assert result == 1994


def test_digit_plus_subtractive_another_year():
    numeral = "MMXXIV"        # 2024
    result = convert(numeral)
    assert result == 2024


# ---------------------------------------------------------------------
# Boundary cases: smallest and largest valid Roman numerals
# ---------------------------------------------------------------------

def test_boundary_smallest_value():
    numeral = "I"
    result = convert(numeral)
    assert result == 1


def test_boundary_largest_value():
    numeral = "MMMCMXCIX"      # 3999, the largest standard Roman numeral
    result = convert(numeral)
    assert result == 3999


def test_case_insensitive_lowercase():
    numeral = "xiv"
    result = convert(numeral)
    assert result == 14


# ---------------------------------------------------------------------
# 6. Invalid input
# ---------------------------------------------------------------------

def test_invalid_empty_string_raises():
    with pytest.raises(ValueError):
        convert("")


def test_invalid_non_roman_character_raises():
    with pytest.raises(ValueError):
        convert("ABC")


def test_invalid_repeated_v_raises():
    # V, L, and D can never repeat.
    with pytest.raises(ValueError):
        convert("VV")


def test_invalid_too_many_repeats_raises():
    # I, X, C, M may repeat at most three times in a row.
    with pytest.raises(ValueError):
        convert("IIII")


def test_invalid_out_of_order_subtraction_raises():
    # A smaller symbol may only precede the NEXT larger symbol, not
    # skip over one (e.g. V before X, not V before... ) -- "VX" is not
    # a real numeral even though a naive left-to-right sum would accept it.
    with pytest.raises(ValueError):
        convert("VX")


def test_invalid_skipped_subtraction_raises():
    # X may subtract from L or C, but not skip ahead further; "XXC"
    # is invalid because C can only be preceded by X or nothing, not XX.
    with pytest.raises(ValueError):
        convert("XXC")


def test_invalid_non_string_raises():
    with pytest.raises(ValueError):
        convert(None)
