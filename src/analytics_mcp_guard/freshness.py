from datetime import date, datetime, time, timedelta


def check_freshness(
    target_day: date,
    as_of: datetime,
    arrived_count: int,
    typical_count: int,
    ref: dict[int, float],
    min_share: float = 0.95,
    min_count_ratio: float = 0.80,
) -> str:
    day_end = datetime.combine(
        target_day + timedelta(days=1), time.min, tzinfo=as_of.tzinfo
    )
    hours_after = (as_of - day_end).total_seconds() / 3600

    passed = [h for h in ref if h <= hours_after]
    expected_share = ref[max(passed)] if passed else 0.0

    if expected_share < min_share:
        return "too_early"
    if arrived_count < typical_count * min_count_ratio:
        return "low_count"
    return "ready"  # your code here
