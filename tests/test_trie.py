"""
test_trie.py — Thorough unit tests for MappingTrie and its longest-match scanner.

The trie is the load-bearing piece of the entire package. These tests must
pass before any real conversion logic is written (PRD Step 2).
"""

from __future__ import annotations

import pytest

from sinhala_script_kit.trie import MappingTrie

# ---------------------------------------------------------------------------
# Build tests
# ---------------------------------------------------------------------------

class TestInsert:
    def test_insert_single_rule(self) -> None:
        t = MappingTrie()
        t.insert("a", "X")
        assert t.convert("a") == "X"

    def test_insert_empty_pattern_raises(self) -> None:
        t = MappingTrie()
        with pytest.raises(ValueError, match="empty pattern"):
            t.insert("", "X")

    def test_last_insert_wins_on_duplicate(self) -> None:
        t = MappingTrie()
        t.insert("a", "X")
        t.insert("a", "Y")
        assert t.convert("a") == "Y"

    def test_from_rules_builds_correctly(self) -> None:
        t = MappingTrie.from_rules([("ab", "1"), ("a", "2")])
        assert t.convert("ab") == "1"
        assert t.convert("a") == "2"


# ---------------------------------------------------------------------------
# Scan / longest-match tests
# ---------------------------------------------------------------------------

class TestLongestMatch:
    def test_prefers_longer_match(self) -> None:
        """'ka' rule must beat 'k' rule when input is 'ka'."""
        t = MappingTrie.from_rules([("k", "ක්"), ("ka", "ක")])
        assert t.convert("ka") == "ක"

    def test_falls_back_to_shorter_match(self) -> None:
        """If 'ka' is not a rule but 'k' is, 'k' must match."""
        t = MappingTrie.from_rules([("k", "ක්")])
        assert t.convert("k") == "ක්"

    def test_three_level_depth(self) -> None:
        """Longest match among rules of lengths 1, 2, 3."""
        t = MappingTrie.from_rules([("a", "1"), ("ab", "2"), ("abc", "3")])
        assert t.convert("abc") == "3"
        assert t.convert("ab") == "2"
        assert t.convert("a") == "1"

    def test_adjacent_matches(self) -> None:
        """Two adjacent patterns must both fire."""
        t = MappingTrie.from_rules([("ka", "ක"), ("la", "ල")])
        assert t.convert("kala") == "කල"

    def test_overlapping_prefix_does_not_consume_next(self) -> None:
        """After matching 'ka', scanner must resume at the char after 'a'."""
        t = MappingTrie.from_rules([("ka", "ක"), ("a", "අ")])
        # 'k' starts a match; 'ka' fires; 'a' is next and fires independently
        assert t.convert("kaa") == "කඅ"


# ---------------------------------------------------------------------------
# preserve_unknown tests
# ---------------------------------------------------------------------------

class TestPreserveUnknown:
    def test_unknown_preserved_by_default(self) -> None:
        t = MappingTrie.from_rules([("a", "X")])
        assert t.convert("aZa") == "XZX"

    def test_unknown_dropped_when_preserve_false(self) -> None:
        t = MappingTrie.from_rules([("a", "X")])
        assert t.convert("aZa", preserve_unknown=False) == "XX"

    def test_empty_string(self) -> None:
        t = MappingTrie.from_rules([("a", "X")])
        assert t.convert("") == ""

    def test_all_unknown(self) -> None:
        t = MappingTrie.from_rules([("a", "X")])
        assert t.convert("zzz") == "zzz"
        assert t.convert("zzz", preserve_unknown=False) == ""


# ---------------------------------------------------------------------------
# scan() returns list of tokens
# ---------------------------------------------------------------------------

class TestScan:
    def test_returns_list(self) -> None:
        t = MappingTrie.from_rules([("a", "X"), ("b", "Y")])
        assert t.scan("ab") == ["X", "Y"]

    def test_unknown_in_list(self) -> None:
        t = MappingTrie.from_rules([("a", "X")])
        assert t.scan("aZa") == ["X", "Z", "X"]

    def test_unknown_dropped_from_list(self) -> None:
        t = MappingTrie.from_rules([("a", "X")])
        assert t.scan("aZa", preserve_unknown=False) == ["X", "X"]


# ---------------------------------------------------------------------------
# convert_with_stats tests
# ---------------------------------------------------------------------------

class TestConvertWithStats:
    def test_returns_tuple(self) -> None:
        t = MappingTrie.from_rules([("a", "X")])
        output, unmapped, applied = t.convert_with_stats("a")
        assert output == "X"
        assert dict(unmapped) == {}
        assert applied["a"] == 1

    def test_unmapped_counted(self) -> None:
        t = MappingTrie.from_rules([("a", "X")])
        output, unmapped, applied = t.convert_with_stats("aZZa")
        assert output == "XZZX"
        assert unmapped["Z"] == 2
        assert applied["a"] == 2

    def test_applied_rules_by_pattern(self) -> None:
        """applied_rules keys are the *input* slices that matched."""
        t = MappingTrie.from_rules([("ka", "ක"), ("la", "ල")])
        _, _, applied = t.convert_with_stats("kalaka")
        assert applied["ka"] == 2
        assert applied["la"] == 1

    def test_empty_input(self) -> None:
        t = MappingTrie.from_rules([("a", "X")])
        output, unmapped, applied = t.convert_with_stats("")
        assert output == ""
        assert len(unmapped) == 0
        assert len(applied) == 0


# ---------------------------------------------------------------------------
# Sinhala-specific smoke tests (using real Unicode codepoints)
# ---------------------------------------------------------------------------

class TestSinhalaUnicode:
    """Verify the trie handles multi-byte Unicode characters correctly."""

    def test_sinhala_char_as_pattern(self) -> None:
        t = MappingTrie.from_rules([("ක", "ka")])
        assert t.convert("ක") == "ka"

    def test_multi_codepoint_sinhala_pattern(self) -> None:
        """ZWJ conjunct: ශ + ් + ZWJ + ර (4 codepoints) → single token."""
        t = MappingTrie.from_rules([("ශ්\u200Dර", "shra"), ("ශ", "sha")])
        assert t.convert("ශ්\u200Dර") == "shra"

    def test_conjunct_beats_bare_consonant(self) -> None:
        """The conjunct rule must win over the bare consonant rule."""
        t = MappingTrie.from_rules([("ශ", "sha"), ("ශ්\u200Dර", "shra")])
        assert t.convert("ශ්\u200Dර") == "shra"
        assert t.convert("ශ") == "sha"
