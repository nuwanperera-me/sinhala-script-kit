from sinhala_script_kit.detect import detect_script


def test_unicode_sinhala():
    assert detect_script("කර දෙන්න") == "unicode"


def test_singlish_ascii():
    assert detect_script("kara denna") == "singlish"


def test_legacy_ascii():
    text = "".join(chr(c) for c in range(0x80, 0x100))
    assert detect_script(text) == "legacy_ascii"


def test_empty_string():
    assert detect_script("") == "mixed"


def test_whitespace_only():
    assert detect_script("   ") == "mixed"


def test_mixed_content():
    assert detect_script("Hello කර world") == "mixed"


def test_digits_and_punctuation_not_counted():
    assert detect_script("12345") == "mixed"


def test_mostly_unicode_with_some_english():
    assert detect_script("කර දෙන්න කර දෙන්න කර දෙන්න hello") == "unicode"


def test_pure_sinhala_long():
    assert detect_script("ශ්‍රී ලංකාව ප්‍රජාතාන්ත්‍රික සමාජවාදී ජනරජයකි") == "unicode"
