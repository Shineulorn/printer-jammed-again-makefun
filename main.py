"""The printer explains why it jammed on the seventh page."""

from pathlib import Path

# Six pages of trust-building, then the seventh-page twist.
PRINTER_LINE = (
    "I printed six pages to build trust, then jammed "
    "on the seventh as a plot twist."
)
CAP = 160


def jam() -> None:
    assert 1 <= len(PRINTER_LINE) <= CAP, len(PRINTER_LINE)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(PRINTER_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    jam()
