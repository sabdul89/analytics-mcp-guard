from datetime import date

from analytics_mcp_guard.generate import generate_events


def test_same_seed_guves_same_events():
    assert generate_events(date(2026, 12, 28), 3, 42) == generate_events(
        date(2026, 12, 28), 3, 42
    )


def test_diff_seed_gives_diff_events():
    assert generate_events(date(2026, 12, 28), 3, 42) != generate_events(
        date(2026, 12, 28), 3, 43
    )
