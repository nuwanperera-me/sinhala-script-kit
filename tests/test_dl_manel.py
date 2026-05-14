from sinhala_script_kit.converters import dl_manel_to_unicode, unicode_to_dl_manel


def test_dl_manel_to_unicode():
    result = dl_manel_to_unicode("f", preserve_unknown=False)
    assert len(result) > 0


def test_unicode_to_dl_manel():
    result = unicode_to_dl_manel("ක", normalize_input=False)
    assert len(result) > 0


def test_round_trip():
    original = "f"
    intermediate = dl_manel_to_unicode(original, preserve_unknown=False)
    result = unicode_to_dl_manel(intermediate, normalize_input=False)
    assert result == original


def test_empty_string():
    assert dl_manel_to_unicode("") == ""
    assert unicode_to_dl_manel("", normalize_input=False) == ""
