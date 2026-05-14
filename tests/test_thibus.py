from sinhala_script_kit.converters import thibus_to_unicode


def test_basic_conversion():
    result = thibus_to_unicode("µæ", preserve_unknown=False)
    assert "ක" in result


def test_consonant():
    result = thibus_to_unicode("µý", preserve_unknown=False)
    assert "බ" in result


def test_preserve_unknown():
    result = thibus_to_unicode("\x00Z", preserve_unknown=True)
    assert "Z" in result


def test_empty_string():
    assert thibus_to_unicode("") == ""
