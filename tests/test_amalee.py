from sinhala_script_kit.converters import amalee_to_unicode


def test_basic_conversion():
    result = amalee_to_unicode("f", preserve_unknown=False)
    assert len(result) > 0


def test_preserve_unknown():
    result = amalee_to_unicode("\x00Z", preserve_unknown=True)
    assert "Z" in result


def test_empty_string():
    assert amalee_to_unicode("") == ""
