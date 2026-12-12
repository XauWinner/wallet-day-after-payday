"""Wallet the Day After Payday: one honest line, written to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Yesterday I held $1,873. Rent took $1,250, brake pads $437, and his "
    "mom's electric bill $186; by lunch I watched his card decline for "
    "$3.40 of bananas while 6 strangers studied the ceiling."
)

MAX_CHARS = 200


def validate(text: str) -> str:
    """Enforce the sealed gate: 1-200 chars, one line, not only whitespace."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no trailing newline")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    return text


def main() -> None:
    text = validate(LINE)
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
