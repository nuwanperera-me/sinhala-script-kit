from sinhala_script_kit.converters import unicode_to_isiwara


def test_ka():
    assert unicode_to_isiwara("ක", normalize_input=False) == "Y"


def test_kaa():
    assert unicode_to_isiwara("කා", normalize_input=False) == "Y£"


def test_ke():
    assert unicode_to_isiwara("කෙ", normalize_input=False) == "»Y"


def test_ko():
    assert unicode_to_isiwara("කො", normalize_input=False) == "»Y£"


def test_sa():
    assert unicode_to_isiwara("ස", normalize_input=False) == "~"


def test_empty_string():
    assert unicode_to_isiwara("", normalize_input=False) == ""


def test_preserve_unknown():
    result = unicode_to_isiwara("කZ", normalize_input=False, preserve_unknown=True)
    assert "Z" in result


def test_drop_unknown():
    result = unicode_to_isiwara("කZ", normalize_input=False, preserve_unknown=False)
    assert "Z" not in result
