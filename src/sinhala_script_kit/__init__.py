"""
sinhala_script_kit — Sinhala script conversion toolkit.

Public API:
    unicode_to_malithi, unicode_to_isiwara,
    unicode_to_dl_manel, unicode_to_bamini, unicode_to_kaputa,
    malithi_to_unicode, dl_manel_to_unicode, bamini_to_unicode, kaputa_to_unicode,
    fm_abaya_to_unicode, amalee_to_unicode, thibus_to_unicode,
    singlish_to_unicode, singlish_phonetic_to_unicode,
    normalize, detect_script, convert_with_stats, ConversionResult
"""

from sinhala_script_kit.converters import (
    amalee_to_unicode,
    bamini_to_unicode,
    convert_with_stats,
    dl_manel_to_unicode,
    fm_abaya_to_unicode,
    kaputa_to_unicode,
    malithi_to_unicode,
    singlish_phonetic_to_unicode,
    singlish_to_unicode,
    thibus_to_unicode,
    unicode_to_bamini,
    unicode_to_dl_manel,
    unicode_to_isiwara,
    unicode_to_kaputa,
    unicode_to_malithi,
)
from sinhala_script_kit.detect import detect_script
from sinhala_script_kit.normalize import normalize
from sinhala_script_kit.stats import ConversionResult

__all__ = [
    "ConversionResult",
    "amalee_to_unicode",
    "bamini_to_unicode",
    "convert_with_stats",
    "detect_script",
    "dl_manel_to_unicode",
    "fm_abaya_to_unicode",
    "kaputa_to_unicode",
    "malithi_to_unicode",
    "normalize",
    "singlish_phonetic_to_unicode",
    "singlish_to_unicode",
    "thibus_to_unicode",
    "unicode_to_bamini",
    "unicode_to_dl_manel",
    "unicode_to_isiwara",
    "unicode_to_kaputa",
    "unicode_to_malithi",
]
