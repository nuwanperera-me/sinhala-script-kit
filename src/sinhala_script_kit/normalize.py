"""
normalize.py — NFC and ZWJ normalization for Sinhala Unicode text.

Sinhala conjunct consonants are formed with a Virama (U+0DCA) followed by
a Zero Width Joiner (U+200D) before the second consonant:
    e.g.  ශ + ් + ZWJ + ර + ී  =  ශ්‍රී

ZWJ is invisible, and tools like copy-paste or naïve string processing silently
drop it, breaking conjunct detection. This module provides utilities to:

    1. Apply Unicode NFC normalization.
    2. Preserve, strip, or canonically restore ZWJ in Sinhala conjunct contexts.

Usage::

    from sinhala_script_kit.normalize import normalize

    text = normalize("ශ්‍රී ලංකා")          # NFC + ZWJ preserved (default)
    text = normalize("...", zwj_mode="strip")   # remove all ZWJ
"""

from __future__ import annotations

import re
import unicodedata

# Sinhala Unicode block: U+0D80–U+0DFF
_SINHALA_START = 0x0D80
_SINHALA_END = 0x0DFF

# Special code points
_ZWJ = "\u200D"
_VIRAMA = "\u0DCA"  # Sinhala sign Al-Lakuna (virama / hal kirima)

# Sinhala consonants that can form conjuncts via virama+ZWJ
# These are all consonants in the Sinhala block U+0D9A–U+0DC6
_SINHALA_CONSONANTS = frozenset(chr(c) for c in range(0x0D9A, 0x0DC7))

# Pattern that matches a virama immediately followed by a Sinhala consonant,
# with ZWJ optionally between them. Used to restore missing ZWJ.
_VIRAMA_CONSONANT_RE = re.compile(
    rf"{_VIRAMA}(?!{_ZWJ})(?=[{''.join(_SINHALA_CONSONANTS)}])"
)


def normalize(text: str, *, zwj_mode: str = "nfc-zwj") -> str:
    """Normalize Sinhala Unicode text.

    Applies Unicode NFC normalization followed by ZWJ handling according to
    *zwj_mode*.

    Args:
        text:     Input string (any Unicode).
        zwj_mode: Controls how Zero Width Joiner (U+200D) characters are
                  treated after NFC normalization. Valid values:

                  ``"preserve"``
                      Leave all existing U+200D characters intact. Do not
                      add or remove any. Use when the source is trusted.

                  ``"strip"``
                      Remove *all* U+200D characters. Useful when targeting
                      legacy font encodings that do not use ZWJ.

                  ``"nfc-zwj"`` *(default)*
                      Apply NFC, then ensure ZWJ is present between a
                      virama and the following Sinhala consonant wherever
                      a conjunct is implied. This canonicalises text that
                      had ZWJ stripped or never inserted.

    Returns:
        Normalized string.

    Raises:
        ValueError: If *zwj_mode* is not one of the three valid values.
    """
    valid_modes = {"preserve", "strip", "nfc-zwj"}
    if zwj_mode not in valid_modes:
        raise ValueError(
            f"Invalid zwj_mode {zwj_mode!r}. Must be one of {valid_modes}."
        )

    # Step 1: Unicode NFC
    text = unicodedata.normalize("NFC", text)

    # Step 2: ZWJ handling
    if zwj_mode == "strip":
        text = text.replace(_ZWJ, "")
    elif zwj_mode == "nfc-zwj":
        # Remove any existing ZWJ first to avoid doubling, then restore.
        text = text.replace(_ZWJ, "")
        # Insert ZWJ between virama and the following Sinhala consonant.
        text = _VIRAMA_CONSONANT_RE.sub(rf"{_VIRAMA}{_ZWJ}", text)
    # "preserve": do nothing beyond NFC

    return text


def is_sinhala_char(char: str) -> bool:
    """Return True if *char* is in the Sinhala Unicode block (U+0D80–U+0DFF).

    Args:
        char: A single Unicode character.

    Returns:
        True if the character falls within the Sinhala Unicode block.
    """
    return _SINHALA_START <= ord(char) <= _SINHALA_END
