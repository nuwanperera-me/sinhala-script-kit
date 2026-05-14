from sinhala_script_kit.converters import singlish_phonetic_to_unicode, singlish_to_unicode


def test_ka():
    assert singlish_to_unicode("ka") == "ක"


def test_kaa():
    assert singlish_to_unicode("kaa") == "කා"


def test_k_consonant_hal():
    assert singlish_to_unicode("k") == "ක්"


def test_a_standalone_vowel():
    assert singlish_to_unicode("a") == "අ"


def test_aa_standalone_vowel():
    assert singlish_to_unicode("aa") == "ආ"


def test_sh():
    assert singlish_to_unicode("sh") == "ශ්"


def test_sha_with_vowel():
    assert singlish_to_unicode("sha") == "ශ"


def test_th_vs_t():
    assert singlish_to_unicode("th") == "ත්"
    assert singlish_to_unicode("tha") == "ත"
    assert singlish_to_unicode("ta") == "ට"


def test_multi_consonant_word():
    result = singlish_to_unicode("mal")
    assert "ම" in result and "ල" in result


def test_preserve_unknown():
    result = singlish_to_unicode("ka9", preserve_unknown=True)
    assert "9" in result


def test_drop_unknown():
    result = singlish_to_unicode("ka9", preserve_unknown=False)
    assert "9" not in result


def test_phonetic_ka():
    result = singlish_phonetic_to_unicode("ka")
    assert len(result) > 0


def test_phonetic_a():
    result = singlish_phonetic_to_unicode("a")
    assert len(result) > 0


def test_empty_string():
    assert singlish_to_unicode("") == ""
