#!/usr/bin/env python3
"""Deterministic clarity linter for the Feynman Technique Agent Skill.

Audits an explanation for hand-waving/weasel words, undefined acronyms,
and overly long sentences using only the Python 3 standard library.
"""

import argparse
import json
import re
import sys
from typing import Any, Dict, List, Set, Tuple

WEASEL_WORDS: Set[str] = {
    "basically",
    "simply",
    "just",
    "handles",
    "manages",
    "processes",
    "optimizes",
    "leverages",
    "utilizes",
    "seamlessly",
    "magic",
    "automagically",
    "stuff",
}

MAX_SENTENCE_WORDS = 28


def parse_allowed_terms(raw: str) -> Set[str]:
    if not raw:
        return set()
    return {term.strip().upper() for term in raw.split(",") if term.strip()}


def find_weasel_words(text: str) -> Tuple[List[str], int]:
    pattern = re.compile(
        r"\b(" + "|".join(re.escape(w) for w in sorted(WEASEL_WORDS)) + r")\b",
        re.IGNORECASE,
    )
    matches = [m.group(1).lower() for m in pattern.finditer(text)]
    # Preserve order of first appearance while deduplicating
    seen: Set[str] = set()
    unique: List[str] = []
    for word in matches:
        if word not in seen:
            seen.add(word)
            unique.append(word)
    return unique, len(matches)


def find_defined_acronyms(text: str) -> Set[str]:
    defined: Set[str] = set()
    # Pattern 1: "Full Name (ACRONYM)"
    for m in re.finditer(r"\(([A-Z]{2,})s?\)", text):
        defined.add(m.group(1))
    # Pattern 2: "ACRONYM (Full Name or definition)"
    for m in re.finditer(r"\b([A-Z]{2,})s?\s*\([^)]+\)", text):
        defined.add(m.group(1))
    return defined


def find_undefined_acronyms(text: str, allowed_terms: Set[str]) -> List[str]:
    defined = find_defined_acronyms(text)
    seen: Set[str] = set()
    undefined: List[str] = []
    for m in re.finditer(r"\b([A-Z]{2,})s?\b", text):
        acronym = m.group(1)
        if acronym in allowed_terms or acronym in defined:
            continue
        if acronym not in seen:
            seen.add(acronym)
            undefined.append(acronym)
    return undefined


def analyze_sentences(text: str) -> Dict[str, Any]:
    raw_chunks = re.split(r"\n+", text.strip())
    sentences: List[str] = []
    for chunk in raw_chunks:
        chunk = chunk.strip()
        if not chunk:
            continue
        parts = re.split(r"(?<=[.!?])\s+", chunk)
        for part in parts:
            cleaned = part.strip()
            if cleaned:
                sentences.append(cleaned)

    if not sentences:
        return {"avg_words_per_sentence": 0.0, "long_sentences": []}

    word_counts: List[int] = []
    long_sentences: List[Dict[str, Any]] = []

    for sentence in sentences:
        words = re.findall(r"\b[\w'-]+\b", sentence)
        count = len(words)
        if count == 0:
            continue
        word_counts.append(count)
        if count > MAX_SENTENCE_WORDS:
            long_sentences.append({"word_count": count, "sentence": sentence})

    avg = round(sum(word_counts) / len(word_counts), 1) if word_counts else 0.0
    return {
        "avg_words_per_sentence": avg,
        "long_sentences": long_sentences,
    }


def build_top_fix(
    weasel_words: List[str],
    undefined_acronyms: List[str],
    long_sentences: List[Dict[str, Any]],
) -> str:
    if weasel_words:
        flagged = ", ".join(f"'{w}'" for w in weasel_words[:3])
        return (
            f"Replace hand-waving words ({flagged}) with concrete physical verbs "
            f"(e.g., reads, copies, compares, waits, rejects)."
        )
    if undefined_acronyms:
        flagged = ", ".join(undefined_acronyms[:3])
        return (
            f"Define or replace undefined acronyms ({flagged}) in plain English "
            f"before using them."
        )
    if long_sentences:
        worst = max(long_sentences, key=lambda item: item["word_count"])
        return (
            f"Break up your {worst['word_count']}-word sentence into shorter "
            f"steps (under {MAX_SENTENCE_WORDS} words each)."
        )
    return "Clarity audit passed. Explanation is concrete and jargon-free."


def audit_text(text: str, allowed_terms: Set[str]) -> Dict[str, Any]:
    if not text or not text.strip():
        return {
            "clarity_score": 0,
            "pass": False,
            "weasel_words": [],
            "undefined_acronyms": [],
            "avg_words_per_sentence": 0.0,
            "long_sentences": [],
            "top_fix": "Provide a non-empty explanation to audit.",
        }

    weasel_words, weasel_count = find_weasel_words(text)
    undefined_acronyms = find_undefined_acronyms(text, allowed_terms)
    sentence_stats = analyze_sentences(text)
    long_sentences = sentence_stats["long_sentences"]
    avg_words = sentence_stats["avg_words_per_sentence"]

    score = 100
    score -= weasel_count * 12
    score -= len(undefined_acronyms) * 10
    score -= len(long_sentences) * 8
    if avg_words > 22:
        score -= 5
    clarity_score = max(0, min(100, score))

    passed = clarity_score >= 80 and len(weasel_words) == 0
    top_fix = build_top_fix(weasel_words, undefined_acronyms, long_sentences)

    return {
        "clarity_score": clarity_score,
        "pass": passed,
        "weasel_words": weasel_words,
        "undefined_acronyms": undefined_acronyms,
        "avg_words_per_sentence": avg_words,
        "long_sentences": long_sentences,
        "top_fix": top_fix,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Audit an explanation for weasel words, undefined acronyms, and long sentences."
    )
    parser.add_argument(
        "--text",
        type=str,
        default=None,
        help="Explanation text to audit. If omitted, reads from stdin.",
    )
    parser.add_argument(
        "--allowed-terms",
        type=str,
        default="",
        help="Comma-separated list of allowed acronyms (e.g. 'API,SQL').",
    )
    args = parser.parse_args()

    if args.text is not None:
        text = args.text
    elif not sys.stdin.isatty():
        text = sys.stdin.read()
    else:
        parser.error("Provide explanation text via --text or stdin.")
        return 2

    allowed_terms = parse_allowed_terms(args.allowed_terms)
    result = audit_text(text, allowed_terms)
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
