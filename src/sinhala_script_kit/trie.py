"""
trie.py — Trie-based longest-match scanner for script conversion rules.

The core data structure is a MappingTrie. Build it once from a list of
(pattern, replacement) pairs; then use scan() to tokenize any input string
using greedy longest-match left-to-right.

Algorithm:
    1. Build phase: insert every (pattern, replacement) pair character by
       character into the trie. Each trie node stores its children and an
       optional replacement value (set only at the terminal node of a pattern).

    2. Scan phase: walk the input left-to-right. At each position i, descend
       into the trie as far as the characters match, tracking the deepest node
       that has a replacement (longest match). When no further descent is
       possible, emit the replacement for the longest match and advance i by
       the matched length. If no rule matches at all, either emit the raw
       character (preserve_unknown=True) or skip it, then advance by 1.

Complexity:
    Build: O(sum of pattern lengths)
    Scan:  O(n × max_pattern_length) where n = len(input)
           In practice max_pattern_length ≈ 5–7 for Sinhala rules → very fast.

Why not sequential str.replace()?
    Sequential replace is O(n × rules) and is order-sensitive: earlier rules
    can corrupt later ones. A trie scanner is correct-by-construction for
    longest-match without caring about insertion order (except for exact ties,
    which are resolved by last-insert-wins in build() — callers should avoid
    true ties by auditing their rule lists).
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field


@dataclass
class _TrieNode:
    """A single node in the trie.

    Attributes:
        replacement: The output string if this node terminates a rule,
                     or None if it is a purely intermediate node.
        children:    Mapping from the next input character to the child node.
    """

    replacement: str | None = None
    children: dict[str, _TrieNode] = field(default_factory=dict)


class MappingTrie:
    """A trie that maps input patterns to replacement strings.

    Typical usage::

        trie = MappingTrie.from_rules([("ka", "ක"), ("k", "ක්")])
        tokens = trie.scan("ka")          # → ["ක"]
        tokens = trie.scan("k")           # → ["ක්"]
        tokens = trie.scan("kb", preserve_unknown=True)  # → ["ක්", "b"]

    The scanner is greedy: it always picks the *longest* rule that matches at
    the current position.
    """

    def __init__(self) -> None:
        self._root = _TrieNode()

    # ------------------------------------------------------------------
    # Build
    # ------------------------------------------------------------------

    def insert(self, pattern: str, replacement: str) -> None:
        """Insert a single (pattern, replacement) pair into the trie.

        If *pattern* is already present the replacement is overwritten
        (last-insert-wins). Callers should audit rule lists for conflicts and
        document any intentional overrides with an ``# AUDIT:`` comment.

        Args:
            pattern:     The input string to match (must be non-empty).
            replacement: The output string to emit when *pattern* is matched.

        Raises:
            ValueError: If *pattern* is empty.
        """
        if not pattern:
            raise ValueError("Cannot insert an empty pattern into the trie.")
        node = self._root
        for char in pattern:
            if char not in node.children:
                node.children[char] = _TrieNode()
            node = node.children[char]
        node.replacement = replacement

    @classmethod
    def from_rules(cls, rules: list[tuple[str, str]]) -> MappingTrie:
        """Build a MappingTrie from a list of (pattern, replacement) pairs.

        Duplicate patterns are resolved by last-insert-wins. Prefer auditing
        rule lists upstream rather than relying on this behaviour.

        Args:
            rules: Ordered list of (pattern, replacement) pairs.

        Returns:
            A fully built MappingTrie ready for scanning.
        """
        trie = cls()
        for pattern, replacement in rules:
            trie.insert(pattern, replacement)
        return trie

    # ------------------------------------------------------------------
    # Scan
    # ------------------------------------------------------------------

    def scan(
        self,
        text: str,
        *,
        preserve_unknown: bool = True,
    ) -> list[str]:
        """Tokenize *text* using greedy longest-match and return output tokens.

        At each position the scanner descends as deep as possible into the
        trie, remembering the deepest node that carried a replacement. That
        best match is emitted; the position advances by the matched length.
        If no rule matches, the raw character is emitted (or skipped) and the
        position advances by 1.

        Args:
            text:             Input string to convert.
            preserve_unknown: If True, characters that match no rule are
                              passed through unchanged. If False, they are
                              silently dropped.

        Returns:
            A list of output token strings. Join with ``"".join(tokens)`` to
            get the converted string.
        """
        tokens: list[str] = []
        i = 0
        n = len(text)

        while i < n:
            node = self._root
            best_replacement: str | None = None
            best_length = 0

            j = i
            while j < n and text[j] in node.children:
                node = node.children[text[j]]
                j += 1
                if node.replacement is not None:
                    best_replacement = node.replacement
                    best_length = j - i

            if best_replacement is not None:
                tokens.append(best_replacement)
                i += best_length
            else:
                if preserve_unknown:
                    tokens.append(text[i])
                i += 1

        return tokens

    def convert(
        self,
        text: str,
        *,
        preserve_unknown: bool = True,
    ) -> str:
        """Convert *text* and return the result as a single string.

        Convenience wrapper around :meth:`scan`.

        Args:
            text:             Input string to convert.
            preserve_unknown: Passed through to :meth:`scan`.

        Returns:
            Converted string.
        """
        return "".join(self.scan(text, preserve_unknown=preserve_unknown))

    def convert_with_stats(
        self,
        text: str,
        *,
        preserve_unknown: bool = True,
    ) -> tuple[str, Counter[str], Counter[str]]:
        """Convert *text* and return output plus audit counters.

        Args:
            text:             Input string to convert.
            preserve_unknown: Passed through to the scanner.

        Returns:
            A 3-tuple of:
              - The converted output string.
              - ``unmapped_chars``: Counter of characters that matched no rule.
              - ``applied_rules``:  Counter of input patterns that *did* fire,
                                    keyed by the original input pattern
                                    (i.e. the slice of *text* that was matched).
        """
        tokens: list[str] = []
        unmapped: Counter[str] = Counter()
        applied: Counter[str] = Counter()

        i = 0
        n = len(text)

        while i < n:
            node = self._root
            best_replacement: str | None = None
            best_length = 0

            j = i
            while j < n and text[j] in node.children:
                node = node.children[text[j]]
                j += 1
                if node.replacement is not None:
                    best_replacement = node.replacement
                    best_length = j - i

            if best_replacement is not None:
                tokens.append(best_replacement)
                applied[text[i : i + best_length]] += 1
                i += best_length
            else:
                unmapped[text[i]] += 1
                if preserve_unknown:
                    tokens.append(text[i])
                i += 1

        return "".join(tokens), unmapped, applied
