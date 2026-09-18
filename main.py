"""
CSV Log Parser
--------------
Streams a CSV log file row by row (via a generator) and builds a
summary using collections.Counter, instead of loading everything into
a dict up front.
"""

import csv
from collections import Counter
from pathlib import Path


def iter_log_rows(path: Path):
    """Yield (timestamp, level, message) tuples, skipping bad rows."""
    with path.open(newline="") as f:
        reader = csv.reader(f)
        header = next(reader, None)

        for row_number, row in enumerate(reader, start=2):
            if len(row) != 3:
                print(f"Skipping malformed row {row_number}: {row}")
                continue
            timestamp, level, message = row
            yield timestamp, level.strip().upper(), message


def summarize(path: Path) -> Counter:
    counts = Counter()
    for _timestamp, level, _message in iter_log_rows(path):
        counts[level] += 1
    return counts


def most_common_level(counts: Counter):
    if not counts:
        return None
    level, _ = counts.most_common(1)[0]
    return level


def write_sample_log(path: Path):
    rows = [
        ("timestamp", "level", "message"),
        ("2026-09-18 10:00:00", "INFO", "App started"),
        ("2026-09-18 10:01:00", "WARNING", "Low disk space"),
        ("2026-09-18 10:02:00", "ERROR", "Failed to connect"),
        ("2026-09-18 10:03:00", "INFO", "Retrying connection"),
        ("2026-09-18 10:04:00", "INFO", "Connected successfully"),
    ]
    with path.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(rows)


if __name__ == "__main__":
    log_path = Path(__file__).parent / "app_log.csv"

    if not log_path.exists():
        write_sample_log(log_path)

    counts = summarize(log_path)

    print("Log summary by level:")
    for level, count in counts.items():
        print(f"  {level}: {count}")

    print("\nMost common level:", most_common_level(counts))
    print("Total entries:", sum(counts.values()))
