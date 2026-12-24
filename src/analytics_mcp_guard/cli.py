import argparse
from datetime import date, datetime

from analytics_mcp_guard.freshness import check_freshness

ref = {9: 0.50, 13: 0.70, 33: 0.96}


def main() -> None:
    parser = argparse.ArgumentParser(prog="analytics-guard")
    parser.add_argument("--target-day", required=True, type=date.fromisoformat)
    parser.add_argument("--as-of", required=True, type=datetime.fromisoformat)
    parser.add_argument("--arrived-count", required=True, type=int)
    parser.add_argument("--typical-count", required=True, type=int)

    args = parser.parse_args()
    print(
        check_freshness(
            args.target_day, args.as_of, args.arrived_count, args.typical_count, ref
        )
    )
