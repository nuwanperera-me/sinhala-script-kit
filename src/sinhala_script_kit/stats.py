"""
stats.py — ConversionResult dataclass for audit-grade conversion output.

When generating OCR training data, it is critical to know *which* characters
in your corpus fell through without a matching rule. Even a 1% unmapped rate
can introduce label noise that degrades model quality. ConversionResult
surfaces this at call time.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field


@dataclass
class ConversionResult:
    """The output of a conversion operation plus audit metadata.

    Attributes:
        output:         The converted string.
        unmapped_chars: Counter of input characters (or short sequences) that
                        matched no rule and were either passed through or
                        dropped, depending on ``preserve_unknown``.
        applied_rules:  Counter of input patterns (the *source* side of the
                        matched rule) that fired during the conversion, keyed
                        by the matched input slice.
        char_count:     Number of Unicode characters in the *input* string
                        (len of input, not output).
    """

    output: str
    unmapped_chars: Counter[str] = field(default_factory=Counter)
    applied_rules: Counter[str] = field(default_factory=Counter)
    char_count: int = 0

    @property
    def unmapped_rate(self) -> float:
        """Fraction of input characters that were unmapped (0.0–1.0).

        Returns 0.0 if the input was empty.
        """
        if self.char_count == 0:
            return 0.0
        return sum(self.unmapped_chars.values()) / self.char_count

    def has_unmapped(self) -> bool:
        """Return True if any input characters fell through unmatched."""
        return bool(self.unmapped_chars)
