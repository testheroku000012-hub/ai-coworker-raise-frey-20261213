#!/usr/bin/env python3
"""Write the one-liner entry to /output/entry.txt (deterministic, stdlib only)."""

import os

LINE = "My AI coworker asked for a raise; finance said no, then asked it to replace the finance team."


def _write_atomic(path: str, data: bytes) -> None:
    directory = os.path.dirname(path) or "."
    os.makedirs(directory, exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def main() -> None:
    # Validate the sealed-scorer gate before writing: 1-120 characters.
    if not 1 <= len(LINE) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(LINE)}")
    data = (LINE + "\n").encode("utf-8")
    try:
        _write_atomic("/output/entry.txt", data)
    except OSError:
        _write_atomic(os.path.join("output", "entry.txt"), data)


if __name__ == "__main__":
    main()
