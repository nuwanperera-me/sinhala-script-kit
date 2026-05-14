"""
converters.py — Public conversion functions.

These are thin wrappers that:
    1. Optionally normalize the input (NFC + ZWJ).
    2. Dispatch to the appropriate pre-built MappingTrie.
    3. Return the converted string.

All functions share the same signature:

    def <name>(
        text: str,
        *,
        normalize_input: bool = True,
        preserve_unknown: bool = True,
    ) -> str

``normalize_input``:
    When True (default), the input is passed through :func:`normalize` before
    conversion. Set to False only when you have already normalized upstream
    and want to avoid the overhead.

``preserve_unknown``:
    When True (default), characters that match no rule are passed through
    unchanged. Set to False to silently drop unmapped characters (useful for
    strict OCR label generation where unknown glyphs should not contaminate
    output).

For audit-grade conversion (unmapped character reporting), use
:func:`convert_with_stats` instead.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from sinhala_script_kit.mappings import (
    amalee,
    bamini,
    dl_manel,
    fm_abaya,
    isiwara,
    kaputa,
    malithi,
    singlish,
    thibus,
)
from sinhala_script_kit.normalize import normalize as _normalize
from sinhala_script_kit.stats import ConversionResult

if TYPE_CHECKING:
    from sinhala_script_kit.trie import MappingTrie


def _convert(
    text: str,
    trie: MappingTrie,
    *,
    normalize_input: bool,
    preserve_unknown: bool,
    zwj_mode: str = "nfc-zwj",
) -> str:
    if normalize_input:
        text = _normalize(text, zwj_mode=zwj_mode)
    return trie.convert(text, preserve_unknown=preserve_unknown)


# ---------------------------------------------------------------------------
# unicode → legacy
# ---------------------------------------------------------------------------

def unicode_to_malithi(
    text: str,
    *,
    normalize_input: bool = True,
    preserve_unknown: bool = True,
) -> str:
    """Convert Sinhala Unicode text to FM Malithi legacy encoding."""
    return _convert(
        text,
        malithi.TRIE_FROM_UNICODE,
        normalize_input=normalize_input,
        preserve_unknown=preserve_unknown,
    )


def unicode_to_isiwara(
    text: str,
    *,
    normalize_input: bool = True,
    preserve_unknown: bool = True,
) -> str:
    """Convert Sinhala Unicode text to Isiwara legacy encoding."""
    return _convert(
        text,
        isiwara.TRIE_FROM_UNICODE,
        normalize_input=normalize_input,
        preserve_unknown=preserve_unknown,
    )


def unicode_to_dl_manel(
    text: str,
    *,
    normalize_input: bool = True,
    preserve_unknown: bool = True,
) -> str:
    """Convert Sinhala Unicode text to DL-Manel legacy encoding."""
    return _convert(
        text,
        dl_manel.TRIE_FROM_UNICODE,
        normalize_input=normalize_input,
        preserve_unknown=preserve_unknown,
    )


def unicode_to_bamini(
    text: str,
    *,
    normalize_input: bool = True,
    preserve_unknown: bool = True,
) -> str:
    """Convert Sinhala Unicode text to Bamini legacy encoding."""
    return _convert(
        text,
        bamini.TRIE_FROM_UNICODE,
        normalize_input=normalize_input,
        preserve_unknown=preserve_unknown,
    )


def unicode_to_kaputa(
    text: str,
    *,
    normalize_input: bool = True,
    preserve_unknown: bool = True,
) -> str:
    """Convert Sinhala Unicode text to Kaputa legacy encoding."""
    return _convert(
        text,
        kaputa.TRIE_FROM_UNICODE,
        normalize_input=normalize_input,
        preserve_unknown=preserve_unknown,
    )


# ---------------------------------------------------------------------------
# legacy → unicode
# ---------------------------------------------------------------------------

def malithi_to_unicode(
    text: str,
    *,
    normalize_input: bool = False,  # legacy text is not Unicode; skip NFC
    preserve_unknown: bool = True,
) -> str:
    """Convert FM Malithi legacy-encoded text to Sinhala Unicode."""
    return _convert(
        text,
        malithi.TRIE_TO_UNICODE,
        normalize_input=normalize_input,
        preserve_unknown=preserve_unknown,
        zwj_mode="nfc-zwj",
    )


def dl_manel_to_unicode(
    text: str,
    *,
    normalize_input: bool = False,
    preserve_unknown: bool = True,
) -> str:
    """Convert DL-Manel legacy-encoded text to Sinhala Unicode."""
    return _convert(
        text,
        dl_manel.TRIE_TO_UNICODE,
        normalize_input=normalize_input,
        preserve_unknown=preserve_unknown,
        zwj_mode="nfc-zwj",
    )


def bamini_to_unicode(
    text: str,
    *,
    normalize_input: bool = False,
    preserve_unknown: bool = True,
) -> str:
    """Convert Bamini legacy-encoded text to Sinhala Unicode."""
    return _convert(
        text,
        bamini.TRIE_TO_UNICODE,
        normalize_input=normalize_input,
        preserve_unknown=preserve_unknown,
        zwj_mode="nfc-zwj",
    )


def kaputa_to_unicode(
    text: str,
    *,
    normalize_input: bool = False,
    preserve_unknown: bool = True,
) -> str:
    """Convert Kaputa legacy-encoded text to Sinhala Unicode."""
    return _convert(
        text,
        kaputa.TRIE_TO_UNICODE,
        normalize_input=normalize_input,
        preserve_unknown=preserve_unknown,
        zwj_mode="nfc-zwj",
    )


def fm_abaya_to_unicode(
    text: str,
    *,
    normalize_input: bool = False,
    preserve_unknown: bool = True,
) -> str:
    """Convert FM-Abaya legacy-encoded text to Sinhala Unicode (one-way)."""
    return _convert(
        text,
        fm_abaya.TRIE_TO_UNICODE,
        normalize_input=normalize_input,
        preserve_unknown=preserve_unknown,
        zwj_mode="nfc-zwj",
    )


def amalee_to_unicode(
    text: str,
    *,
    normalize_input: bool = False,
    preserve_unknown: bool = True,
) -> str:
    """Convert Amalee legacy-encoded text to Sinhala Unicode (one-way)."""
    return _convert(
        text,
        amalee.TRIE_TO_UNICODE,
        normalize_input=normalize_input,
        preserve_unknown=preserve_unknown,
        zwj_mode="nfc-zwj",
    )


def thibus_to_unicode(
    text: str,
    *,
    normalize_input: bool = False,
    preserve_unknown: bool = True,
) -> str:
    """Convert Thibus legacy-encoded text to Sinhala Unicode (one-way)."""
    return _convert(
        text,
        thibus.TRIE_TO_UNICODE,
        normalize_input=normalize_input,
        preserve_unknown=preserve_unknown,
        zwj_mode="nfc-zwj",
    )


# ---------------------------------------------------------------------------
# Singlish → unicode
# ---------------------------------------------------------------------------

def singlish_to_unicode(
    text: str,
    *,
    normalize_input: bool = False,
    preserve_unknown: bool = True,
) -> str:
    """Convert Singlish (romanized Sinhala) to Sinhala Unicode."""
    return singlish.singlish_to_unicode_convert(text, preserve_unknown=preserve_unknown)


def singlish_phonetic_to_unicode(
    text: str,
    *,
    normalize_input: bool = False,
    preserve_unknown: bool = True,
) -> str:
    """Convert Singlish phonetic (lowercase-only romanized Sinhala) to Unicode."""
    return singlish.singlish_phonetic_to_unicode_convert(text, preserve_unknown=preserve_unknown)


# ---------------------------------------------------------------------------
# Audit-grade conversion
# ---------------------------------------------------------------------------

def convert_with_stats(
    text: str,
    target: str,
    *,
    normalize_input: bool = True,
    preserve_unknown: bool = True,
) -> ConversionResult:
    """Convert *text* to *target* encoding and return a :class:`ConversionResult`.

    This function is identical to calling the corresponding ``unicode_to_*``
    or ``*_to_unicode`` function, but additionally returns unmapped character
    counts and rule-application counts — critical for OCR label quality audits.

    Args:
        text:             Input string.
        target:           Target encoding name. Must be one of:
                          ``"malithi"``, ``"isiwara"``, ``"dl_manel"``,
                          ``"bamini"``, ``"kaputa"``,
                          ``"malithi_to_unicode"``, ``"dl_manel_to_unicode"``,
                          ``"bamini_to_unicode"``, ``"kaputa_to_unicode"``,
                          ``"fm_abaya_to_unicode"``, ``"amalee_to_unicode"``,
                          ``"thibus_to_unicode"``,
                          ``"singlish"``, ``"singlish_phonetic"``.
        normalize_input:  Whether to normalize before conversion.
        preserve_unknown: Whether to pass through unmatched characters.

    Returns:
        A :class:`ConversionResult` with output, unmapped_chars, applied_rules,
        and char_count.

    Raises:
        ValueError: If *target* is not a recognized encoding name.
    """
    _TRIE_MAP = {
        "malithi": (malithi.TRIE_FROM_UNICODE, True),
        "isiwara": (isiwara.TRIE_FROM_UNICODE, True),
        "dl_manel": (dl_manel.TRIE_FROM_UNICODE, True),
        "bamini": (bamini.TRIE_FROM_UNICODE, True),
        "kaputa": (kaputa.TRIE_FROM_UNICODE, True),
        "malithi_to_unicode": (malithi.TRIE_TO_UNICODE, False),
        "dl_manel_to_unicode": (dl_manel.TRIE_TO_UNICODE, False),
        "bamini_to_unicode": (bamini.TRIE_TO_UNICODE, False),
        "kaputa_to_unicode": (kaputa.TRIE_TO_UNICODE, False),
        "fm_abaya_to_unicode": (fm_abaya.TRIE_TO_UNICODE, False),
        "amalee_to_unicode": (amalee.TRIE_TO_UNICODE, False),
        "thibus_to_unicode": (thibus.TRIE_TO_UNICODE, False),
        "singlish": (singlish.TRIE_TO_UNICODE, False),
        "singlish_phonetic": (singlish.TRIE_PHONETIC_TO_UNICODE, False),
    }

    if target not in _TRIE_MAP:
        raise ValueError(
            f"Unknown target {target!r}. "
            f"Valid targets: {sorted(_TRIE_MAP.keys())}"
        )

    trie, is_from_unicode = _TRIE_MAP[target]

    if normalize_input and is_from_unicode:
        text = _normalize(text, zwj_mode="nfc-zwj")

    output, unmapped, applied = trie.convert_with_stats(
        text, preserve_unknown=preserve_unknown
    )

    return ConversionResult(
        output=output,
        unmapped_chars=unmapped,
        applied_rules=applied,
        char_count=len(text),
    )
