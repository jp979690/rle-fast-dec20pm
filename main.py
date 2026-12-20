#!/usr/bin/env python3
"""Run-length encode the input line as fast as a plain Python loop can.

Benchmarks on 900,000-letter lines (alternating, mixed runs, one long run)
put a bytearray loop ahead of itertools.groupby and regex finditer, so the
encoder below appends single-digit counts as raw bytes and only formats
longer counts with str().
"""
from pathlib import Path


def encode_line(raw: bytes) -> bytes:
    """Encode one line of lowercase letters as letter+count runs.

    A run of one still writes its count, and a letter that returns
    after another letter starts a fresh run in its own place.
    """
    letters = raw.rstrip(b"\r\n")
    if not letters:
        return b"\n"
    encoded = bytearray()
    current = letters[0]
    run_length = 1
    for letter in letters[1:]:
        if letter == current:
            run_length += 1
            continue
        encoded.append(current)
        if run_length < 10:
            encoded.append(48 + run_length)
        else:
            encoded.extend(str(run_length).encode("ascii"))
        current = letter
        run_length = 1
    encoded.append(current)
    if run_length < 10:
        encoded.append(48 + run_length)
    else:
        encoded.extend(str(run_length).encode("ascii"))
    encoded.append(10)
    return bytes(encoded)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    for input_path in sorted(Path("/input").glob("*.in")):
        answer = encode_line(input_path.read_bytes())
        (output_dir / (input_path.stem + ".out")).write_bytes(answer)


if __name__ == "__main__":
    main()
