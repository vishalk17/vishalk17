"""Update the years-of-experience badge in README.md.

- Counts full months since the start date (Jun 2023).
- One decimal, rounded DOWN so it never overstates: 42 months -> "3.5+", 44 -> "3.6+", 48 -> "4.0+".
- Rewrites only the <img> between the EXP:START / EXP:END markers.
"""
import datetime
import re
import sys

START = datetime.date(2023, 6, 1)
README = "README.md"


def label(today: datetime.date) -> str:
    months = (today.year - START.year) * 12 + (today.month - START.month)
    tenths = months * 10 // 12  # floor of years to one decimal
    return f"{tenths // 10}.{tenths % 10}+"


def main() -> int:
    today = datetime.datetime.now(datetime.timezone.utc).date()
    yrs = label(today)
    badge = (
        f'  <img src="https://img.shields.io/badge/{yrs.replace("+", "%2B")}_yrs-'
        f'production_platform-0b0f17?style=flat-square&labelColor=2563eb" '
        f'alt="{yrs} years"/>'
    )
    with open(README, encoding="utf-8") as f:
        text = f.read()
    new, count = re.subn(
        r"(<!-- EXP:START[^\n]*-->\n).*?(\n\s*<!-- EXP:END -->)",
        lambda m: m.group(1) + badge + m.group(2),
        text,
        flags=re.S,
    )
    if count != 1:
        print("EXP markers not found exactly once", file=sys.stderr)
        return 1
    if new != text:
        with open(README, "w", encoding="utf-8") as f:
            f.write(new)
        print(f"updated to {yrs}")
    else:
        print(f"already {yrs}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
