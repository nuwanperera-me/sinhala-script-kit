from sinhala_script_kit.converters import kaputa_to_unicode, unicode_to_kaputa


def test_kaputa_to_unicode_k():
    result = kaputa_to_unicode("k", preserve_unknown=False)
    assert len(result) > 0


def test_kaputa_to_unicode_w():
    result = kaputa_to_unicode("w", preserve_unknown=False)
    assert len(result) > 0


def test_unicode_to_kaputa():
    result = unicode_to_kaputa("ක", normalize_input=False)
    assert len(result) > 0


def test_round_trip_basic():
    original = "k"
    intermediate = kaputa_to_unicode(original, preserve_unknown=False)
    result = unicode_to_kaputa(intermediate, normalize_input=False)
    assert result == original


def test_empty_string():
    assert kaputa_to_unicode("") == ""
    assert unicode_to_kaputa("", normalize_input=False) == ""
