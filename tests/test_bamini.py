from sinhala_script_kit.converters import bamini_to_unicode, unicode_to_bamini


def test_bamini_to_unicode_f():
    assert bamini_to_unicode("f") == "க"


def test_bamini_to_unicode_fh():
    assert bamini_to_unicode("fh") == "கா"


def test_bamini_to_unicode_m():
    assert bamini_to_unicode("m") == "அ"


def test_unicode_to_bamini_k():
    assert unicode_to_bamini("க", normalize_input=False) == "f"


def test_unicode_to_bamini_a():
    assert unicode_to_bamini("அ", normalize_input=False) == "m"


def test_round_trip():
    original = "f"
    intermediate = bamini_to_unicode(original)
    result = unicode_to_bamini(intermediate, normalize_input=False)
    assert result == original


def test_round_trip_longer():
    original = "mfh"
    intermediate = bamini_to_unicode(original)
    result = unicode_to_bamini(intermediate, normalize_input=False)
    assert result == original


def test_uses_tamil_codepoints():
    result = bamini_to_unicode("f")
    assert ord(result[0]) >= 0x0B80


def test_empty_string():
    assert bamini_to_unicode("") == ""
    assert unicode_to_bamini("", normalize_input=False) == ""
