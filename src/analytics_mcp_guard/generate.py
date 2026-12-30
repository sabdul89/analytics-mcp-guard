import random
from datetime import UTC, date, datetime, time, timedelta


def generate_events(day: date, n_users: int, seed: int) -> list[dict]:
    """
    generates one visit event per user as of a random time
    """

    rng = random.Random(seed)
    midnight = datetime.combine(day + timedelta(seconds=0), time.min, tzinfo=UTC)

    events = []

    for user_id in range(n_users):
        seconds = rng.randrange(24 * 60 * 60)
        event_time = midnight + timedelta(seconds=seconds)
        events.append(
            {"user_id": user_id, "event_time": event_time, "event_stage": "visit"}
        )

    return events
