"""
detect.py — Heuristic script detection for input strings.

Helps callers decide which conversion function to apply when the input
encoding is unknown (e.g., in a mixed OCR corpus).
"""

from __future__ import annotations

import unicodedata

# Sinhala Unicode block
_SINHALA_START = 0x0D80
_SINHALA_END = 0x0DFF

# Legacy ASCII font encodings use byte values 0x80–0xFF almost exclusively
# for Sinhala glyphs, so their strings consist largely of characters in that
# range when decoded as latin-1/cp1252.
_LEGACY_LOW = 0x80
_LEGACY_HIGH = 0xFF

# Singlish is romanized Sinhala: ASCII letters only, no Sinhala block chars.
_ASCII_LETTERS = frozenset("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")


def detect_script(text: str) -> str:
    """Heuristic detection of the script / encoding used in *text*.

    This is a best-effort classifier suitable for routing strings to the
    correct conversion function. It is NOT a guaranteed classifier — short
    strings, mixed content, or unusual encodings may be misclassified.

    Categories returned:

    ``"unicode"``
        The majority of non-ASCII, non-space characters fall in the Sinhala
        Unicode block (U+0D80–U+0DFF).

    ``"singlish"``
        The string is pure ASCII letters (and punctuation/digits). Likely
        romanized Sinhala input.

    ``"legacy_ascii"``
        The majority of non-ASCII characters fall in the 0x80–0xFF range,
        consistent with a legacy font encoding decoded as latin-1/cp1252.

    ``"mixed"``
        The string contains a significant mix of two or more of the above
        categories, or could not be confidently classified.

    Args:
        text: Input string of any length.

    Returns:
        One of ``"unicode"``, ``"singlish"``, ``"legacy_ascii"``, ``"mixed"``.
    """
    if not text or not text.strip():
        return "mixed"

    sinhala_count = 0
    legacy_count = 0
    ascii_letter_count = 0
    other_count = 0

    for char in text:
        cp = ord(char)
        if _SINHALA_START <= cp <= _SINHALA_END:
            sinhala_count += 1
        elif _LEGACY_LOW <= cp <= _LEGACY_HIGH:
            legacy_count += 1
        elif char in _ASCII_LETTERS:
            ascii_letter_count += 1
        elif not (char.isspace() or char.isdigit() or unicodedata.category(char) == "Po"):
            other_count += 1

    total = sinhala_count + legacy_count + ascii_letter_count + other_count
    if total == 0:
        return "mixed"

    sinhala_frac = sinhala_count / total
    legacy_frac = legacy_count / total
    ascii_frac = ascii_letter_count / total

    _THRESHOLD = 0.6

    if sinhala_frac >= _THRESHOLD:
        return "unicode"
    if legacy_frac >= _THRESHOLD:
        return "legacy_ascii"
    if ascii_frac >= _THRESHOLD and sinhala_count == 0 and legacy_count == 0:
        return "singlish"
    return "mixed"
