"""Update the years-of-experience badge in README.md.

- Counts full months since the start date (Jun 2023).
- Rounds DOWN to the nearest half year: 3y6m-3y11m -> "3.5+", 4y0m-4y5m -> "4+".
- Rewrites only the <img> between the EXP:START / EXP:END markers.
"""
import datetime
import re
import sys

START = datetime.date(2023, 6, 1)
README = "README.md"


def label(today: datetime.date) -> str:
    months = (today.year - START.year) * 12 + (today.month - START.month)
    half_years = months // 6
    years = half_years / 2
    text = f"{years:g}+"  # 3.5 -> "3.5+", 4.0 -> "4+"
    return text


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
