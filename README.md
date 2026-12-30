# analytics-mcp-guard

An analytics agent that has to prove the data is healthy before it is allowed to blame the users.

> **Status: early development.** The freshness check, its command line, CI and a basic funnel event generator exist today. The rest is on the roadmap below.

## The problem

A conversion metric drops and someone asks why. An agent that reads the numbers at face value may blame user behavior when the real cause is late events, a broken join key or a changed metric definition.

This project simulates that situation on synthetic data. The goal is an agent that checks data health first, then explains only what is left.

## What works today

`check_freshness` answers one question: is a given day ready to analyze?

It returns one of three results.

| Result | Meaning |
| --- | --- |
| `too_early` | Too little time has passed for most events to have arrived |
| `low_count` | Enough time has passed, but the count is below usual |
| `ready` | Enough time has passed and the count looks normal |

`low_count` does not say why. Events may be missing, or fewer people may have acted.

### Example

```python
from datetime import UTC, date, datetime

from analytics_mcp_guard.freshness import check_freshness

# hours after the day ended -> share of events usually received
ref = {9: 0.50, 13: 0.70, 33: 0.96}

result = check_freshness(
    target_day=date(2026, 12, 21),
    as_of=datetime(2026, 12, 23, 9, tzinfo=UTC),
    arrived_count=960,
    typical_count=1000,
    ref=ref,
)
print(result)  # ready
```

| Input | Meaning | Default |
| --- | --- | --- |
| `target_day` | The day being analyzed | required |
| `as_of` | The current time, with a time zone | required |
| `arrived_count` | Events received so far for that day | required |
| `typical_count` | Usual final count for that kind of day | required |
| `ref` | Arrival reference table | required |
| `min_share` | Usual share needed before analyzing | `0.95` |
| `min_count_ratio` | Lowest acceptable share of the usual count | `0.80` |

The day ends at midnight in the time zone of `as_of`.

### Known limits

- The reference table and typical count are supplied by the caller. Nothing builds them from history yet.
- The reference table assumes events are delayed as they were in the past.
- A drop smaller than the `min_count_ratio` margin still returns `ready`.

## Setup

Requires Python 3.11 or later and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run pytest
```

Before committing:

```bash
uv run ruff format
uv run ruff check
uv run pytest
```

## Design principles

- Logic lives in the package. The CLI and MCP server will only call it.
- Inputs, including the current time, are passed in, so tests need no database or clock.
- Every rule has a test, including its boundaries.
- All data is synthetic.

## Project layout

```text
src/analytics_mcp_guard/
  freshness.py
tests/
  test_freshness.py
  test_smoke.py
```

## Roadmap

- [x] Package setup, linting and tests
- [x] Freshness check
- [x] Command-line interface
- [x] Continuous integration
- [ ] Synthetic data with late events and one real dip
- [ ] DuckDB, reference table from history, cohort comparison
- [ ] MCP server with caller roles
- [ ] Health gate
- [ ] Golden cases and a scripted agent
- [ ] Skill SDK for new diagnostics
- [ ] Join key and time zone faults, SQL guard
- [ ] Real model, trace replay, cost and latency