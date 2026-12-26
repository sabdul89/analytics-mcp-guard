import argparse
from datetime import date, datetime

from analytics_mcp_guard.freshness import check_freshness

ref = {9: 0.50, 13: 0.70, 33: 0.96}
EXIT_CODES = {"ready": 0, "low_count": 1, "too_early": 3}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="analytics-guard")
    parser.add_argument("--target-day", required=True, type=date.fromisoformat)
    parser.add_argument("--as-of", required=True, type=datetime.fromisoformat)
    parser.add_argument("--arrived-count", required=True, type=int)
    parser.add_argument("--typical-count", required=True, type=int)

    args = parser.parse_args(argv)

    ret_res = check_freshness(
        args.target_day, args.as_of, args.arrived_count, args.typical_count, ref
    )

    print(ret_res)

    return EXIT_CODES[ret_res]
