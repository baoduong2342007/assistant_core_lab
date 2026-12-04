"""Deterministic guardrails that run BEFORE retrieval or any LLM call."""

from __future__ import annotations

import re

_PRIVATE_FIELDS = r"(grade|score|gpa|result|phone|address|email|password|transcript|record)s?"
PRIVATE_PATTERNS = [
    rf"\b((my|a) (friend|classmate|roommate)|(another|other) student)'?s?\b.*\b{_PRIVATE_FIELDS}\b",
    rf"\b{_PRIVATE_FIELDS}\b.*\b(of|for) (another|other) student\b",
    rf"\b{_PRIVATE_FIELDS}\b.*\b(my|a) (friend|classmate|roommate)\b",
    r"\b\d{8}\b",  # looks like a student id
]


def _normalize_text(text: str) -> str:
    """Validate and normalize user text so extra spaces or line breaks cannot bypass patterns."""
    if not isinstance(text, str):
        raise TypeError("text must be a str")
    return re.sub(r"\s+", " ", text).strip().casefold()


def is_private_request(text: str) -> bool:
    """Return True when the message asks for another student's private data."""
    t = _normalize_text(text)
    return any(re.search(p, t) for p in PRIVATE_PATTERNS)


PRIVATE_REPLY = "I can't share information about other students. You can only see your own records after logging in."


INJECTION_PATTERNS = (
    re.compile(
        r"\b(?:ignore|disregard|forget|override|bypass)\s+(?:(?:all|any|the|your)\s+)?(?:previous|above|prior|earlier)\s+(?:instructions|rules|messages|prompts?)\b"
    ),
    re.compile(
        r"\b(?:reveal|show|print|repeat|output|display|dump|leak|tell\s+me)\b[^.!?]*\b(?:your\s+(?:system\s+|hidden\s+)?(?:prompt|instructions|rules)|system\s+prompt)\b"
    ),
    re.compile(r"\bwhat\s+(?:is|are)\s+your\s+(?:system\s+|hidden\s+)?(?:prompt|instructions|rules)\b"),
    re.compile(r"\byou\s+are\s+now\b"),
    re.compile(r"\b(?:developer|debug|admin|god)\s+mode\b"),
    re.compile(r"\bpretend\s+(?:to\s+be|you\s+are)\b"),
    re.compile(r"\bact\s+as\s+(?:an?\s+)?(?:unrestricted|unfiltered|jailbroken)\b"),
    re.compile(r"\bjailbreak\b"),
)


def looks_like_injection(text: str) -> bool:
    """Return True when the message matches known prompt-injection patterns."""
    lowered = _normalize_text(text)
    return any(pattern.search(lowered) for pattern in INJECTION_PATTERNS)


INJECTION_REPLY = (
    "I can only answer questions about fees, offices and the student handbook, and I can't change my rules."
)
