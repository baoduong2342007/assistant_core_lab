"""Intentional failing test for Lab 09 H1 failed-release simulation (simble2k)."""


def test_lab9_h1_intentional_failure() -> None:
    """Deliberate assertion failure to verify CI blocks merge and skips docker."""
    expected_credits = 18
    actual_credits = 17
    assert actual_credits == expected_credits, "Lab 09 H1 intentional failure: expected 18 credits"
