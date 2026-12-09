#!/usr/bin/env python3
"""Templated shapes that cost reach, blocked by pattern.

Source: the founder's own research, 2026-08-20, recorded in
`canonical/social-writing-method.md` section 14g. These generative templates carry
measured within-author reach penalties on LinkedIn, because so many people write
that exact shape that both the ranking model and human readers skip them.

COUNT THEM IN `SHAPES`, never here. This docstring said "four" for the length of one
session while six were live, which is the CLAUDE.md scar verbatim: a prose count
said "nine" for weeks and a post nearly published the wrong number by quoting it.

## Why these are BLOCKING and the usual word-list caution does not apply

The standing scar is that list-based gates catch the founder: six once blocked his
real vocabulary in a single session. So the test was run BEFORE writing this file,
against all 103 rows of `voice/exemplars.jsonl`:

    every shape in SHAPES   0 of 103

Zero. Not rare, absent. He has never once written any of these shapes, so the
false-positive rate against his own corpus is measured at zero and a block cannot
silence him. `test_slop_shapes.py` re-runs that sweep on the live corpus, so the day
he does write one, the gate fails its own test rather than quietly blocking him.

## What each replacement is

The research gave a positive replacement for every shape, and the through-line is
that each one deletes a rhetorical move and puts a mechanism or a number in its
place. That is the same finding the corpus score reached independently: folding
standalone aphorisms into causal sentences was the single largest voice improvement
measured on 2026-08-20 (+0.035).
"""
from __future__ import annotations

import re

#: Each entry: rule name, compiled pattern, and what to write instead. The `instead`
#: text reaches the reviser, so a refusal here is actionable rather than a wall.
SHAPES = (
    (
        "slop-contrast-bridge",
        re.compile(r"(?i)\b(that|this|it)\s*(?:is|'s)\s+not\b[^.!?\n]{0,80}[.!?]\s+"
                   r"(?:it|that|this)\s*(?:is|'s)\s+\w+", re.M),
        "a definitive statement. Say what it IS, without first saying what it is not.",
    ),
    (
        "slop-dramatic-pause",
        re.compile(r"(?i)[.!?]\s+(the result\?|the problem\?|the catch\?|why\?|the kicker\?)"),
        "causal linking. Join the cause to the effect in one sentence instead of "
        "staging a reveal.",
    ),
    (
        "slop-false-secret",
        re.compile(r"(?i)\b(here'?s what nobody|what nobody tells you|nobody talks about|"
                   r"the secret (?:nobody|no one)|what they don'?t tell you)\b"),
        "a data-anchored premise. Open on the thing you measured, not on the claim "
        "that it is hidden.",
    ),
    (
        # 2026-08-20 WIDENING. The four shapes above match the founder research's own
        # QUOTED EXAMPLES, so they catch the phrasing and miss the shape: a draft
        # written 2026-08-20 shipped both patterns below and returned [] from this
        # module. Same evidence bar as the originals, run before writing them: each
        # hits 0 of 103 usable rows in `voice/exemplars.jsonl`, pinned by
        # `test_slop_shapes.py`. The third candidate tried, an imperative-pair widening
        # of generic-advice past `stop ...ing / start ...ing`, caught nothing real and
        # was dropped rather than shipped as dead weight.
        "slop-contrast-parallel",
        re.compile(r"(?i)\b(a|the)\s+(\w+)\s+that\b[^.!?\n]{0,70}[.!?]\s+"
                   r"(a|the)\s+\2\s+(where|that)\b"),
        "a definitive statement. Say what the thing does, once, without building a "
        "matched pair around it.",
    ),
    (
        "slop-aphorism-close",
        re.compile(r"(?i)\byou\s+(?:can'?t|cannot)\b[^.!?\n]{0,40}\bwhat\s+you\s+"
                   r"(?:haven'?t|didn'?t|don'?t)\b"),
        "the mechanism. Name what was actually done and what it found, instead of "
        "closing on a maxim the reader has heard before.",
    ),
    (
        "slop-generic-advice",
        re.compile(r"(?i)\bstop \w+ing\b[^.!?\n]{0,60}[.!?]\s*start \w+ing\b"),
        "a direct operational directive. Name the action and the object, once.",
    ),
    (
        # 2026-09-30, founder-directed: he flagged "X isn't X. It's a Y with a Z
        # attached." as an AI tell. The noun must RETURN after the negation (`\1`),
        # which is what separates this from an ordinary "the review isn't done."
        # Measured before shipping: 0 hits across his exemplars, organic posts,
        # writing examples, mined work and approved comments. Both apostrophes,
        # because model output uses the curly one and a `'`-only pattern misses the
        # sentence it was written for.
        "slop-redefinition-close",
        re.compile(r"(?i)\b(\w{3,})\b[^.!?\n]{0,60}?\b(?:isn['’]?t|is not)\s+"
                   r"(?:\w+\s+){0,2}?\1\b[^.!?\n]{0,20}[.!?]\s+"
                   r"(?:it['’]?s|its|it is|that['’]?s|thats)\s+"
                   r"(?:just\s+)?(?:a|an)\s+\w+"),
        "the consequence as a mechanism, not a metaphor. Say what breaks and how, "
        "instead of redefining the thing as something it is not.",
    ),
    (
        # ASK-6730, 2026-12-09, founder ruling: the "they saw X, it was actually Y"
        # reveal is an AI trope and is not allowed in his voice. Banked as correction
        # 2026-12-09-no-reveal-shape-implied-symptom; this is its code half. (Paraphrased
        # on purpose: this file ships to the public voice-loop mirror.)
        # Three arms, one rule, so a sentence is reported once. Arm 1: a setup verb,
        # then a twist ("was actually", "it's actually", "turned out to be", "Turned
        # out it was") in the same or next sentence. Arm 2: "what looked like X turned
        # out to be Y". Arm 3: past-tense "it wasn't X, it was Y" (comma join, or a
        # period plus actually/really). Present-tense "is not X. It is Y" stays with
        # slop-contrast-bridge, "isn't X. It's a Y" with slop-redefinition-close.
        # Measured before shipping on every row of voice/exemplars.jsonl (170),
        # output/published-text.jsonl (322), organic posts (23) and writing examples
        # (8): 0 hits. Why it is this narrow: his published text has the BARE forms,
        # a sentence-initial "Turns out it wasn't A. It was B." and "It wasn't. It
        # was B." (3 rows), and "actually" appears in 76 rows. So a bare "Turned out
        # it was X." passes on purpose (PR 1075 review round 1: "Turns out they were
        # right" is not a reveal); the twist needs its setup. "really" counts only
        # before a noun phrase in every arm, so "it was really slow" and "what
        # looked like a fix was really slow" stay legal. Accepted cost: a setup verb
        # plus "actually" on a plain fact ("we expected rain, it was actually warm")
        # is refused; that is the same rhetorical move and costs one revise. Re-measured on
        # every run by the instance-side pipeline/tests/test_slop_shapes.py
        # (TestTheRevealTwist), which sweeps the corpus this public package lacks.
        "slop-reveal-twist",
        re.compile(
            r"(?i)"
            # Arm 1: a setup verb, then within the sentence or the next one, a twist.
            # One sentence, one row: when an earlier shape's match overlaps this
            # one, check() keeps the earlier row only (see _YIELDS below).
            r"\b(?:saw|thought|assumed|figured|believed|expected|blamed|"
            r"look(?:s|ed)\s+like|seem(?:s|ed)\s+(?:like|to\s+be)|appear(?:s|ed)\s+to\s+be|"
            r"(?:read|flagged|filed|logged|tagged|treated)\s+(?:it\s+)?as)\b"
            r"[^.!?\n]{0,120}(?:[.!?;,:\u2014\u2013-]\s*|\s+but\s+)(?:but\s+)?"
            r"(?:(?:it|this|that|they|the\s+(?:real\s+)?\w+)"
            r"(?:\s+(?:was|were|is)|['\u2019](?:s|re))\s+"
            r"(?:actually|in\s+fact|really\s+(?:just\s+)?(?:a|an|the|one)\b)"
            r"|(?:it|this|that|they|the\s+(?:real\s+)?\w+)\s+"
            r"(?:actually\s+(?:was|were)|turn(?:ed|s)\s+out\s+to\s+be)"
            r"|turn(?:ed|s)\s+out\s+(?:to\s+be|(?:that\s+)?(?:it|this|that|they)"
            r"(?:\s+(?:was|were|is)|['\u2019](?:s|re))))\b"
            # Arm 2: "what looked like X turned out to be Y / was actually Y".
            r"|\bwhat\s+(?:looked|seemed|appeared|felt)\s+(?:like|to\s+be)\b[^.!?\n]{0,100}?"
            r"\b(?:turn(?:ed|s)\s+out\s+to\s+be|(?:was|is)\s+"
            r"(?:actually|really\s+(?:just\s+)?(?:a|an|the|one)\b))\b"
            # Arm 3: past-tense negation then the real cause.
            r"|\b(?:it|this|that)\s+(?:wasn['\u2019]?t|was\s+not)\s+[^.!?\n,;]{1,60}"
            r"(?:[,;\u2014]\s*(?:it|this|that)\s+was\b|"
            r"[.!?]\s+(?:it|this|that)\s+was\s+"
            r"(?:actually|really\s+(?:just\s+)?(?:a|an|the|one))\b)",
            re.M),
        "what was found, stated plainly. Drop the setup and the twist: no 'they saw "
        "X, it was actually Y'. Name the cause and the evidence for it, for example "
        "'a resale ring was buying with stolen cards, 40 accounts, one device'.",
    ),
)

#: Rules that yield a span an earlier row already reported. ASK-6730: "It's not what
#: they saw. It's actually Y." matched both slop-contrast-bridge and
#: slop-reveal-twist (voice-loop PR 11 review). A pattern-side exclusion was tried
#: first and silenced the past-tense twist entirely (kipi-system PR 1076 review,
#: "It's not what they saw. It was actually Y." went to zero rows), so the yield
#: is by overlapping span here, where both matches are known. Scoped to the two
#: negation rows it was written for: yielding to ANY earlier span let a bare-word
#: rule ("cleanly", "load-bearing") swallow the reveal row and hand the reviser the
#: wrong instead line (PR 1076 review round 2).
_YIELDS = {"slop-reveal-twist": frozenset({"slop-contrast-bridge",
                                           "slop-redefinition-close"})}


def check(text):
    """Blocking rows for every penalized shape present. Empty when the draft is clean.

    Channel-blind on purpose. The research measured these on LinkedIn, and nothing
    about "this sentence reads as a template" is channel-specific: the same shape on
    X trips the same human skip. A channel-scoped version would let the identical
    sentence through on the channel nobody measured.
    """
    out, spans = [], {}
    for name, pattern, instead in SHAPES:
        if name in _YIELDS:
            owned = [spans[r] for r in _YIELDS[name] if r in spans]
            found = next((m for m in pattern.finditer(text or "")
                          if not any(m.start() < e and s < m.end() for s, e in owned)),
                         None)
        else:
            found = pattern.search(text or "")
        if found:
            spans[name] = found.span()
            out.append({
                "rule": name,
                "line": (text or "")[:found.start()].count("\n") + 1,
                "detail": f"templated shape that costs reach: {found.group().strip()!r}. "
                          f"Write {instead}",
            })
    return out
