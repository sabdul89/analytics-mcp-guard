from datetime import UTC, date, datetime

from analytics_mcp_guard.freshness import check_freshness

ref = {9: 0.50, 13: 0.70, 33: 0.96}


def test_too_early_on_tuesday_morning():

    assert (
        check_freshness(
            date(2026, 12, 21), datetime(2026, 12, 22, 9, tzinfo=UTC), 500, 1000, ref
        )
        == "too_early"
    )


def test_ready_when_enough_time_and_count():
    result = check_freshness(
        target_day=date(2026, 12, 21),
        as_of=datetime(2026, 12, 23, 9, tzinfo=UTC),  # Wednesday 9 am, 33 hours after
        arrived_count=960,
        typical_count=1000,
        ref=ref,
    )
    assert result == "ready"


def test_low_count_when_enough_time_but_few_events():
    result = check_freshness(
        target_day=date(2026, 12, 21),
        as_of=datetime(2026, 12, 23, 9, tzinfo=UTC),
        arrived_count=700,
        typical_count=1000,
        ref=ref,
    )
    assert result == "low_count"


def test_ready_at_exactly_the_line():
    result = check_freshness(
        target_day=date(2026, 12, 21),
        as_of=datetime(2026, 12, 23, 9, tzinfo=UTC),  # Wednesday 9 am, 33 hours after
        arrived_count=800,
        typical_count=1000,
        ref=ref,
    )
    assert result == "ready"


def test_ready_when_count_is_normal_for_this_hour():
    result = check_freshness(
        target_day=date(2026, 12, 21),
        as_of=datetime(2026, 12, 22, 9, tzinfo=UTC),  # Tuesday 9 am
        arrived_count=650,
        typical_count=1000,
        ref={8: 0.65},
        min_share=0.65,
    )
    assert result == "ready"
