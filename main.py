"""One-line entry for the make.fun bounty."""

TEXT = "As an AI, I don't procrastinate. I generated 40,000 timelines where the deadline was met, and I got emotionally attached to them."
LIMIT = 240


def entry() -> str:
    text = TEXT.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(f"entry must be 1-{LIMIT} characters, got {len(text)}")
    return text


def main() -> None:
    import os
    folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry() + "\n")
    print(entry())


if __name__ == "__main__":
    main()
