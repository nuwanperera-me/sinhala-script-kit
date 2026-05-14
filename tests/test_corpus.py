from sinhala_script_kit.converters import (
    singlish_to_unicode,
    unicode_to_malithi,
)
from sinhala_script_kit.detect import detect_script

SINHALA_SENTENCES = [
    "ශ්‍රී ලංකාව",
    "මම ගෙදර යනවා",
    "කොළඹ",
    "සුබ උදෑසනක්",
    "ජය ශ්‍රී ලංකාව",
]


def test_malithi_converts_all_corpus():
    for sentence in SINHALA_SENTENCES:
        result = unicode_to_malithi(sentence, normalize_input=False)
        assert len(result) > 0


def test_detect_unicode_corpus():
    for sentence in SINHALA_SENTENCES:
        assert detect_script(sentence) == "unicode"


def test_singlish_basic():
    result = singlish_to_unicode(" mama gedara yanawa")
    assert len(result) > 0
