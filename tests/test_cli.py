from analytics_mcp_guard.cli import main

EXIT_CODES = {"ready": 0, "low_count": 1, "too_early": 3}


def test_low_count_exits_1() -> int:
    assert (
        main(
            [
                "--target-day",
                "2026-12-21",
                "--as-of",
                "2026-12-23T09:00+00:00",
                "--arrived-count",
                "700",
                "--typical-count",
                "1000",
            ]
        )
        == 1
    )
