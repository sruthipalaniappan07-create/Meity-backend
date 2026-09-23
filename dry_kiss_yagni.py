"""
DRY, KISS, and YAGNI — Python Examples
----------------------------------------
DRY   : Don't Repeat Yourself
KISS  : Keep It Simple, Stupid
YAGNI : You Aren't Gonna Need It
"""


# ---------------------------------------------------------------------------
# DRY — one authoritative implementation, reused everywhere
# ---------------------------------------------------------------------------
def calculate_discount(total):
    return total * 0.1 if total > 100 else 0


# ---------------------------------------------------------------------------
# KISS — prefer the simplest correct solution
# ---------------------------------------------------------------------------
# Overengineered:
def is_even_complicated(n):
    return len([i for i in range(abs(n) + 1) if i % 2 == n % 2]) % 2 == 0


# Simple:
def is_even(n):
    return n % 2 == 0


# ---------------------------------------------------------------------------
# YAGNI — don't build speculative features before they're needed
# ---------------------------------------------------------------------------
# Bad: a "flexible" export function built for formats nobody asked for yet
def export_data(data, format="csv", compression=None, encryption_key=None):
    # Only CSV is actually used today — compression/encryption were
    # added "just in case" and are untested dead code paths.
    if format == "csv":
        return ",".join(str(v) for v in data)
    raise NotImplementedError("Only CSV export is currently needed")


# Good: build only what the current requirement needs
def export_csv(data):
    return ",".join(str(v) for v in data)


if __name__ == "__main__":
    print("Discount on 150:", calculate_discount(150))
    print("Is 4 even?", is_even(4))
    print("Exported:", export_csv([1, 2, 3]))
