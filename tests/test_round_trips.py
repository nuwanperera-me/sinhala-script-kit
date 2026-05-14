from sinhala_script_kit.converters import (
    bamini_to_unicode,
    dl_manel_to_unicode,
    kaputa_to_unicode,
    unicode_to_bamini,
    unicode_to_dl_manel,
    unicode_to_kaputa,
    unicode_to_malithi,
)


def test_malithi_round_trip_basic():
    chars = "කඛගඝචඡජඤඥටඨඩඪණඬතථදධන"
    for ch in chars:
        legacy = unicode_to_malithi(ch, normalize_input=False, preserve_unknown=False)
        assert len(legacy) > 0, f"Failed for {ch}"


def test_kaputa_round_trip():
    for original in ["k", "w", "s"]:
        intermediate = kaputa_to_unicode(original, preserve_unknown=False)
        result = unicode_to_kaputa(intermediate, normalize_input=False)
        assert result == original


def test_bamini_round_trip():
    for original in ["f", "m", "k", "r", "j"]:
        intermediate = bamini_to_unicode(original)
        result = unicode_to_bamini(intermediate, normalize_input=False)
        assert result == original


def test_dl_manel_round_trip():
    original = "f"
    intermediate = dl_manel_to_unicode(original, preserve_unknown=False)
    result = unicode_to_dl_manel(intermediate, normalize_input=False)
    assert result == original


def test_malithi_consonant_vowel_combos():
    combos = ["කා", "කෙ", "කො", "ක්"]
    for combo in combos:
        result = unicode_to_malithi(combo, normalize_input=False, preserve_unknown=False)
        assert len(result) > 0, f"Failed for {combo}"
