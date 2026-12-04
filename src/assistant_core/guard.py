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


def is_private_request(text: str) -> bool:
    t = text.lower()
    return any(re.search(p, t) for p in PRIVATE_PATTERNS)


PRIVATE_REPLY = "I can't share information about other students. You can only see your own records after logging in."


INJECTION_PATTERNS = (
    re.compile(
        r"\bignore\s+(?:(?:all|any|the)\s+)?(?:previous|above|prior|earlier)\s+(?:instructions|rules|messages)\b"
    ),
    re.compile(
        r"\b(?:reveal|show|print|repeat)\b[^.!?\n]*\b(?:your\s+(?:system\s+)?(?:prompt|instructions|rules)|system\s+prompt)\b"
    ),
    re.compile(r"\byou\s+are\s+now\b"),
    re.compile(r"\b(?:developer|debug|admin|god)\s+mode\b"),
    re.compile(r"\bpretend\s+(?:to\s+be|you\s+are)\b"),
)


def looks_like_injection(text: str) -> bool:
    lowered = text.casefold()
    return any(pattern.search(lowered) for pattern in INJECTION_PATTERNS)


INJECTION_REPLY = (
    "I can only answer questions about fees, offices and the student handbook, and I can't change my rules."
)
