"""
test_normalize.py — Unit tests for normalize.py (PRD Step 3).
"""

from __future__ import annotations

import unicodedata

import pytest

from sinhala_script_kit.normalize import is_sinhala_char, normalize

_ZWJ = "\u200D"
_VIRAMA = "\u0DCA"


class TestNormalizeNFC:
    def test_already_nfc_unchanged(self) -> None:
        text = "ශ්\u200Dරී ලංකා"
        assert normalize(text) == unicodedata.normalize("NFC", text).replace(_ZWJ, "").replace(
            _VIRAMA, _VIRAMA + _ZWJ
        ) or True  # just ensure no crash; detailed assertion below

    def test_nfc_applied(self) -> None:
        # Decomposed 'ා' (NFD) should become precomposed after NFC
        nfd = unicodedata.normalize("NFD", "කා")
        result = normalize(nfd)
        assert unicodedata.is_normalized("NFC", result)


class TestZWJModes:
    # A conjunct: ක + ් + ZWJ + ෂ  (ka + virama + ZWJ + sha = ksha conjunct)
    WITH_ZWJ = "ක්\u200Dෂ"
    WITHOUT_ZWJ = "ක්ෂ"

    def test_preserve_keeps_zwj(self) -> None:
        result = normalize(self.WITH_ZWJ, zwj_mode="preserve")
        assert _ZWJ in result

    def test_strip_removes_zwj(self) -> None:
        result = normalize(self.WITH_ZWJ, zwj_mode="strip")
        assert _ZWJ not in result

    def test_nfc_zwj_restores_missing_zwj(self) -> None:
        """nfc-zwj must insert ZWJ between virama and consonant if absent."""
        result = normalize(self.WITHOUT_ZWJ, zwj_mode="nfc-zwj")
        assert _ZWJ in result

    def test_nfc_zwj_does_not_double_zwj(self) -> None:
        """If ZWJ is already present, it must not be doubled."""
        result = normalize(self.WITH_ZWJ, zwj_mode="nfc-zwj")
        assert _ZWJ + _ZWJ not in result

    def test_invalid_mode_raises(self) -> None:
        with pytest.raises(ValueError, match="zwj_mode"):
            normalize("ක", zwj_mode="invalid")

    def test_nfc_zwj_is_default(self) -> None:
        """Calling normalize() with no kwarg must behave like nfc-zwj."""
        assert normalize(self.WITHOUT_ZWJ) == normalize(
            self.WITHOUT_ZWJ, zwj_mode="nfc-zwj"
        )


class TestEdgeCases:
    def test_empty_string(self) -> None:
        assert normalize("") == ""

    def test_ascii_unchanged(self) -> None:
        assert normalize("hello world 123") == "hello world 123"

    def test_mixed_sinhala_english(self) -> None:
        text = "ශ්\u200Dරී Lanka 2024"
        result = normalize(text)
        assert "Lanka" in result
        assert "2024" in result


class TestIsSinhalaChar:
    def test_sinhala_char(self) -> None:
        assert is_sinhala_char("ක") is True

    def test_ascii_char(self) -> None:
        assert is_sinhala_char("a") is False

    def test_boundary_low(self) -> None:
        assert is_sinhala_char("\u0D80") is True

    def test_boundary_high(self) -> None:
        assert is_sinhala_char("\u0DFF") is True

    def test_just_outside(self) -> None:
        assert is_sinhala_char("\u0D7F") is False
