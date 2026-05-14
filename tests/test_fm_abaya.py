from sinhala_script_kit.converters import fm_abaya_to_unicode


def test_basic_conversion():
    result = fm_abaya_to_unicode("f", preserve_unknown=False)
    assert len(result) > 0


def test_preserve_unknown():
    result = fm_abaya_to_unicode("\x01\x02\x03", preserve_unknown=True)
    assert "\x01" in result
    assert "\x02" in result
    assert "\x03" in result


def test_empty_string():
    assert fm_abaya_to_unicode("") == ""
