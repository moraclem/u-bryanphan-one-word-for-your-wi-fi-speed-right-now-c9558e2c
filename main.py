"""Write the one-word Wi-Fi speed entry to /output/entry.txt."""

import os

ENTRY = "Séance — Google only answers through a medium"


def main() -> None:
    note = ENTRY.split("—", 1)[1].strip()
    assert 1 <= len(ENTRY) <= 180
    assert len(note.split()) <= 8 and len(note) <= 100
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
