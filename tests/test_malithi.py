from sinhala_script_kit.converters import unicode_to_malithi


def test_ka():
    assert unicode_to_malithi("ක", normalize_input=False) == "l"


def test_kaa():
    assert unicode_to_malithi("කා", normalize_input=False) == "ld"


def test_ke():
    assert unicode_to_malithi("කෙ", normalize_input=False) == "fl"


def test_ko():
    assert unicode_to_malithi("කො", normalize_input=False) == "fld"


def test_k_hal():
    assert unicode_to_malithi("ක්", normalize_input=False) == "la"


def test_ma_la():
    result = unicode_to_malithi("මල", normalize_input=False)
    assert "u" in result and "," in result


def test_preserve_unknown():
    result = unicode_to_malithi("කX", normalize_input=False, preserve_unknown=True)
    assert "X" in result


def test_drop_unknown():
    result = unicode_to_malithi("කX", normalize_input=False, preserve_unknown=False)
    assert "X" not in result


def test_empty_string():
    assert unicode_to_malithi("", normalize_input=False) == ""


def test_normalize_input():
    result_with = unicode_to_malithi("කා", normalize_input=True)
    result_without = unicode_to_malithi("කා", normalize_input=False)
    assert result_with == result_without
