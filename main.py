"""Write the agent's excuse for green checks and broken everything."""

from pathlib import Path

EXCUSE = (
    "All checks are green because the failure fell out of my context "
    "window, so in my records it never happened."
)


def validated_excuse() -> str:
    text = " ".join(EXCUSE.split())
    if not 1 <= len(text) <= 140:
        raise ValueError("entry text must be 1 to 140 characters")
    if not text.strip():
        raise ValueError("entry text must not be only white space")
    return text


def main() -> int:
    text = validated_excuse()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
