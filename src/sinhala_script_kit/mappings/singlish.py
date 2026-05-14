"""
mappings/singlish.py — Multi-stage Singlish → Sinhala Unicode conversion.

Two conversion pipelines:
    singlish_to_unicode()           — case-sensitive Singlish (standard)
    singlish_phonetic_to_unicode()  — lowercase-only phonetic Singlish

Both use a 6-stage pipeline that must be applied sequentially:
    1. Special consonants  (\\n → ං, \\h → ඃ, etc.)
    2. Consonant + special (consonant + ruu/ru)
    3. Consonant + rakaransha + vowel (consonant + r + vowel)
    4. Consonant + vowel modifier (consonant + vowel)
    5. Consonant + hal (standalone consonants → consonant + ්)
    6. Standalone vowels

Singlish does not support reverse conversion (unicode → singlish).
"""

from __future__ import annotations

from sinhala_script_kit.trie import MappingTrie


def _build_stage_trie(rules: list[tuple[str, str]]) -> MappingTrie:
    return MappingTrie.from_rules(rules)


# ---------------------------------------------------------------------------
# Standard Singlish (case-sensitive) — from singlish_to_unicode.ts
# ---------------------------------------------------------------------------

_SPECIAL_CONSONANTS_S: list[tuple[str, str]] = [
    ("\\n", "ං"),
    ("\\h", "ඃ"),
    ("\\N", "ඞ"),
    ("\\R", "ඍ"),
    ("R", "ර්\u200D"),
    ("\\r", "ර්\u200D"),
]

_VOWELS_S: list[tuple[str, str]] = [
    ("oo", "ඌ"),
    ("o\\)", "ඕ"),
    ("oe", "ඕ"),
    ("aa", "ආ"),
    ("a\\)", "ආ"),
    ("Aa", "ඈ"),
    ("A\\)", "ඈ"),
    ("ae", "ඈ"),
    ("ii", "ඊ"),
    ("i\\)", "ඊ"),
    ("ie", "ඊ"),
    ("ee", "ඊ"),
    ("ea", "ඒ"),
    ("e\\)", "ඒ"),
    ("ei", "ඒ"),
    ("uu", "ඌ"),
    ("u\\)", "ඌ"),
    ("au", "ඖ"),
    ("/\\a", "ඇ"),
    ("a", "අ"),
    ("A", "ඇ"),
    ("i", "ඉ"),
    ("e", "එ"),
    ("u", "උ"),
    ("o", "ඔ"),
    ("I", "ඓ"),
]

_VOWEL_MODIFIERS_S: list[tuple[str, str]] = [
    ("oo", "ූ"),
    ("o\\)", "ෝ"),
    ("oe", "ෝ"),
    ("aa", "ා"),
    ("a\\)", "ා"),
    ("Aa", "ෑ"),
    ("A\\)", "ෑ"),
    ("ae", "ෑ"),
    ("ii", "ී"),
    ("i\\)", "ී"),
    ("ie", "ී"),
    ("ee", "ී"),
    ("ea", "ේ"),
    ("e\\)", "ේ"),
    ("ei", "ේ"),
    ("uu", "ූ"),
    ("u\\)", "ූ"),
    ("au", "ෞ"),
    ("/\\a", "ැ"),
    ("a", ""),
    ("A", "ැ"),
    ("i", "ි"),
    ("e", "ෙ"),
    ("u", "ු"),
    ("o", "ො"),
    ("I", "ෛ"),
]

_CONSONANTS_S: list[tuple[str, str]] = [
    ("nnd", "ඬ"),
    ("nndh", "ඳ"),
    ("nng", "ඟ"),
    ("Th", "ථ"),
    ("Dh", "ධ"),
    ("gh", "ඝ"),
    ("Ch", "ඡ"),
    ("ph", "ඵ"),
    ("bh", "භ"),
    ("sh", "ශ"),
    ("Sh", "ෂ"),
    ("GN", "ඥ"),
    ("KN", "ඤ"),
    ("Lu", "ළු"),
    ("dh", "ද"),
    ("ch", "ච"),
    ("kh", "ඛ"),
    ("th", "ත"),
    ("t", "ට"),
    ("k", "ක"),
    ("d", "ඩ"),
    ("n", "න"),
    ("p", "ප"),
    ("b", "බ"),
    ("m", "ම"),
    ("\\u005C" + "y", "\u200Dය"),
    ("Y", "\u200Dය"),
    ("y", "ය"),
    ("j", "ජ"),
    ("l", "ල"),
    ("v", "ව"),
    ("w", "ව"),
    ("s", "ස"),
    ("h", "හ"),
    ("N", "ණ"),
    ("L", "ළ"),
    ("K", "ඛ"),
    ("G", "ඝ"),
    ("T", "ඨ"),
    ("D", "ඪ"),
    ("P", "ඵ"),
    ("B", "ඹ"),
    ("f", "ෆ"),
    ("q", "ඣ"),
    ("g", "ග"),
    ("r", "ර"),
]

_SPECIAL_CHARS_S: list[tuple[str, str]] = [
    ("ruu", "ෲ"),
    ("ru", "ෘ"),
]

_TRIE_SPECIAL_S = _build_stage_trie(_SPECIAL_CONSONANTS_S)
_TRIE_CONSONANT_SPECIAL_S = _build_stage_trie(
    [(c + sc, cu + scu) for c, cu in _CONSONANTS_S for sc, scu in _SPECIAL_CHARS_S]
)
_TRIE_CONSONANT_RAKARANSHA_S = _build_stage_trie(
    [(c + "r" + v, cu + "්\u200Dර" + vm) for c, cu in _CONSONANTS_S for v, vm in _VOWEL_MODIFIERS_S]
    + [(c + "r", cu + "්\u200Dර") for c, cu in _CONSONANTS_S]
)
_TRIE_CONSONANT_VOWEL_S = _build_stage_trie(
    [(c + v, cu + vm) for c, cu in _CONSONANTS_S for v, vm in zip(
        [vv for vv, _ in _VOWELS_S],
        [mm for _, mm in _VOWEL_MODIFIERS_S],
        strict=True,
    )]
)
_TRIE_CONSONANT_HAL_S = _build_stage_trie(
    [(c, cu + "්") for c, cu in _CONSONANTS_S]
)
_TRIE_VOWELS_S = _build_stage_trie(_VOWELS_S)


def singlish_to_unicode_convert(text: str, *, preserve_unknown: bool = True) -> str:
    text = _TRIE_SPECIAL_S.convert(text, preserve_unknown=preserve_unknown)
    text = _TRIE_CONSONANT_SPECIAL_S.convert(text, preserve_unknown=preserve_unknown)
    text = _TRIE_CONSONANT_RAKARANSHA_S.convert(text, preserve_unknown=preserve_unknown)
    text = _TRIE_CONSONANT_VOWEL_S.convert(text, preserve_unknown=preserve_unknown)
    text = _TRIE_CONSONANT_HAL_S.convert(text, preserve_unknown=preserve_unknown)
    text = _TRIE_VOWELS_S.convert(text, preserve_unknown=preserve_unknown)
    return text


# ---------------------------------------------------------------------------
# Phonetic Singlish (lowercase) — from singlish_phonetic_to_unicode.ts
# ---------------------------------------------------------------------------

_SPECIAL_CONSONANTS_P: list[tuple[str, str]] = [
    ("\\n", "ං"),
    ("\\h", "ඃ"),
    ("\\n", "ඞ"),
    ("\\r", "ඍ"),
    ("r", "ර්\u200D"),
    ("\\r", "ර්\u200D"),
]

_VOWELS_P: list[tuple[str, str]] = [
    ("oo", "ඌ"),
    ("o\\)", "ඕ"),
    ("oe", "ඕ"),
    ("aa", "ආ"),
    ("a\\)", "ආ"),
    ("aa", "ඈ"),
    ("a\\)", "ඈ"),
    ("ae", "ඈ"),
    ("ii", "ඊ"),
    ("i\\)", "ඊ"),
    ("ie", "ඊ"),
    ("ee", "ඊ"),
    ("ea", "ඒ"),
    ("e\\)", "ඒ"),
    ("ei", "ඒ"),
    ("uu", "ඌ"),
    ("u\\)", "ඌ"),
    ("au", "ඖ"),
    ("/\\a", "ඇ"),
    ("a", "අ"),
    ("a", "ඇ"),
    ("i", "ඉ"),
    ("e", "එ"),
    ("u", "උ"),
    ("o", "ඔ"),
    ("i", "ඓ"),
]

_VOWEL_MODIFIERS_P: list[tuple[str, str]] = [
    ("oo", "ූ"),
    ("o\\)", "ෝ"),
    ("oe", "ෝ"),
    ("aa", "ා"),
    ("a\\)", "ා"),
    ("aa", "ෑ"),
    ("a\\)", "ෑ"),
    ("ae", "ෑ"),
    ("ii", "ී"),
    ("i\\)", "ී"),
    ("ie", "ී"),
    ("ee", "ී"),
    ("ea", "ේ"),
    ("e\\)", "ේ"),
    ("ei", "ේ"),
    ("uu", "ූ"),
    ("u\\)", "ූ"),
    ("au", "ෞ"),
    ("/\\a", "ැ"),
    ("a", ""),
    ("a", "ැ"),
    ("i", "ි"),
    ("e", "ෙ"),
    ("u", "ු"),
    ("o", "ො"),
    ("i", "ෛ"),
]

_CONSONANTS_P: list[tuple[str, str]] = [
    ("nnd", "ඬ"),
    ("nndh", "ඳ"),
    ("nng", "ඟ"),
    ("th", "ථ"),
    ("dh", "ධ"),
    ("gh", "ඝ"),
    ("ch", "ඡ"),
    ("ph", "ඵ"),
    ("bh", "භ"),
    ("jh", "ඣ"),
    ("sh", "ෂ"),
    ("gn", "ඥ"),
    ("kn", "ඤ"),
    ("lu", "ළු"),
    ("kh", "ඛ"),
    ("th", "ඨ"),
    ("dh", "ඪ"),
    ("s", "ශ"),
    ("d", "ද"),
    ("c", "ච"),
    ("t", "ත"),
    ("t", "ට"),
    ("k", "ක"),
    ("d", "ඩ"),
    ("n", "න"),
    ("p", "ප"),
    ("b", "බ"),
    ("m", "ම"),
    ("\\u005c" + "y", "\u200Dය"),
    ("y", "\u200Dය"),
    ("y", "ය"),
    ("j", "ජ"),
    ("l", "ල"),
    ("v", "ව"),
    ("w", "ව"),
    ("s", "ස"),
    ("h", "හ"),
    ("n", "ණ"),
    ("l", "ළ"),
    ("k", "ඛ"),
    ("g", "ඝ"),
    ("p", "ඵ"),
    ("b", "ඹ"),
    ("f", "ෆ"),
    ("g", "ග"),
    ("r", "ර"),
]

_SPECIAL_CHARS_P: list[tuple[str, str]] = [
    ("ruu", "ෲ"),
    ("ru", "ෘ"),
]

_TRIE_SPECIAL_P = _build_stage_trie(_SPECIAL_CONSONANTS_P)
_TRIE_CONSONANT_SPECIAL_P = _build_stage_trie(
    [(c + sc, cu + scu) for c, cu in _CONSONANTS_P for sc, scu in _SPECIAL_CHARS_P]
)
_TRIE_CONSONANT_RAKARANSHA_P = _build_stage_trie(
    [(c + "r" + v, cu + "්\u200Dර" + vm) for c, cu in _CONSONANTS_P for v, vm in _VOWEL_MODIFIERS_P]
    + [(c + "r", cu + "්\u200Dර") for c, cu in _CONSONANTS_P]
)
_TRIE_CONSONANT_VOWEL_P = _build_stage_trie(
    [(c + v, cu + vm) for c, cu in _CONSONANTS_P for v, vm in zip(
        [vv for vv, _ in _VOWELS_P],
        [mm for _, mm in _VOWEL_MODIFIERS_P],
        strict=True,
    )]
)
_TRIE_CONSONANT_HAL_P = _build_stage_trie(
    [(c, cu + "්") for c, cu in _CONSONANTS_P]
)
_TRIE_VOWELS_P = _build_stage_trie(_VOWELS_P)


def singlish_phonetic_to_unicode_convert(text: str, *, preserve_unknown: bool = True) -> str:
    text = _TRIE_SPECIAL_P.convert(text, preserve_unknown=preserve_unknown)
    text = _TRIE_CONSONANT_SPECIAL_P.convert(text, preserve_unknown=preserve_unknown)
    text = _TRIE_CONSONANT_RAKARANSHA_P.convert(text, preserve_unknown=preserve_unknown)
    text = _TRIE_CONSONANT_VOWEL_P.convert(text, preserve_unknown=preserve_unknown)
    text = _TRIE_CONSONANT_HAL_P.convert(text, preserve_unknown=preserve_unknown)
    text = _TRIE_VOWELS_P.convert(text, preserve_unknown=preserve_unknown)
    return text


# ---------------------------------------------------------------------------
# Stubs for compatibility with converters.py trie-based dispatch
# ---------------------------------------------------------------------------

RULES_TO_UNICODE: list[tuple[str, str]] = []
RULES_PHONETIC_TO_UNICODE: list[tuple[str, str]] = []
RULES_FROM_UNICODE: list[tuple[str, str]] = []

TRIE_TO_UNICODE: MappingTrie = MappingTrie()
TRIE_PHONETIC_TO_UNICODE: MappingTrie = MappingTrie()
TRIE_FROM_UNICODE: MappingTrie = MappingTrie()
