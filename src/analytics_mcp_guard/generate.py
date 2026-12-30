import random
from datetime import UTC, date, datetime, time, timedelta


NEXT_STEPS = [  # 1. here, above the function
    ("signup", 0.60),
    ("identity_verified", 0.80),
    ("return_started", 0.70),
    ("filing_submitted", 0.75),
]


def generate_events(day: date, n_users: int, seed: int) -> list[dict]:
    """
    generates one visit event per user as of a random time
    """

    rng = random.Random(seed)
    midnight = datetime.combine(day, time.min, tzinfo=UTC)

    events = []

    for user_id in range(n_users):
        seconds = rng.randrange(24 * 60 * 60)
        event_time = midnight + timedelta(seconds=seconds)
        events.append(
            {"user_id": user_id, "event_time": event_time, "event_stage": "visit"}
        )

        for stage, share in NEXT_STEPS:
            if rng.random() >= share:
                break
            event_time = event_time + timedelta(minutes=rng.randrange(1, 10))

            events.append(
                {"user_id": user_id, "event_time": event_time, "event_stage": stage}
            )

    return events
