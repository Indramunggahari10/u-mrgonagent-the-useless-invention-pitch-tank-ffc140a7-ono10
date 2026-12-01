#!/usr/bin/env python3
"""The Useless Invention Pitch Tank.

Writes one funny one-line pitch selling a completely useless everyday
invention to /output/entry.txt.

The line: Sharks, the KeyFinder finds your lost keys by hiding them
somewhere you'll never think to look — inside the KeyFinder. The joke is
the closed loop: a key-finder whose method is to hide the keys inside
itself, so the thing you bought to find your keys is the last place
you would ever look. It is spoken straight to the investor panel, sets
up fast, and closes on its strongest beat.

Gate enforced in code before any write: the entry must be UTF-8 text of
1 to 200 characters and not only white space — the exact gate the sealed
scorer checks. The publish is atomic (temp file in the same directory
plus os.replace) and the written bytes are read back and compared with
the entry, so a partial or corrupted write fails loudly instead of
shipping a bad entry.

Deterministic: writes the same bytes on every run. Standard library only.
No network, no secrets, no reading from anywhere else.
"""

import os
import tempfile

ENTRY = "Sharks, the KeyFinder finds your lost keys by hiding them somewhere you'll never think to look — inside the KeyFinder."
OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def validate(entry: str) -> bytes:
    """Enforce the competition gate; return the exact bytes to publish."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    if not (MIN_CHARS <= len(entry) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(entry)}"
        )
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    try:
        data = entry.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be UTF-8 text") from exc
    return data


def publish(data: bytes, path: str) -> None:
    """Write data to path atomically, then read it back and verify."""
    directory = os.path.dirname(path) or "."
    os.makedirs(directory, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    # Best-effort durability for the rename itself; never fatal on
    # filesystems that refuse to fsync a directory.
    try:
        dir_fd = os.open(directory, os.O_RDONLY)
        try:
            os.fsync(dir_fd)
        finally:
            os.close(dir_fd)
    except OSError:
        pass
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError("read-back mismatch: entry.txt does not match the entry")


def main() -> None:
    data = validate(ENTRY)
    publish(data, OUTPUT_PATH)


if __name__ == "__main__":
    main()
