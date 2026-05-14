"""
test_package.py — Smoke test: verifies the package imports cleanly and
the public API surface is fully present. This is the "hello world" test
required by Step 1 of the PRD execution order.
"""

import importlib.metadata

import sinhala_script_kit as ssk


def test_public_api_exists() -> None:
    """All documented public names must be importable from the package root."""
    expected = [
        "normalize",
        "detect_script",
        "ConversionResult",
        "unicode_to_malithi",
        "unicode_to_isiwara",
        "unicode_to_dl_manel",
        "unicode_to_bamini",
        "unicode_to_kaputa",
        "malithi_to_unicode",
        "dl_manel_to_unicode",
        "bamini_to_unicode",
        "kaputa_to_unicode",
        "fm_abaya_to_unicode",
        "amalee_to_unicode",
        "thibus_to_unicode",
        "singlish_to_unicode",
        "singlish_phonetic_to_unicode",
        "convert_with_stats",
    ]
    for name in expected:
        assert hasattr(ssk, name), f"Missing public name: {name}"


def test_version_string() -> None:
    """Package should have a version attribute (set in pyproject.toml)."""
    version = importlib.metadata.version("sinhala-script-kit")
    assert version == "0.1.0"
