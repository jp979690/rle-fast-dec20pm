#!/usr/bin/env python3
"""Fast run-length encoder: one line of lowercase letters in, letter+count runs out."""
import glob
import os


def encode(data):
    # A bytearray with single-digit counts appended as bytes is the fast path:
    # it beat groupby and regex on alternating and mixed 900k-letter lines.
    data = data.rstrip(b"\r\n")
    if not data:
        return b"\n"
    out = bytearray()
    prev = data[0]
    count = 1
    for byte in data[1:]:
        if byte == prev:
            count += 1
        else:
            out.append(prev)
            if count < 10:
                out.append(48 + count)
            else:
                out += str(count).encode()
            prev = byte
            count = 1
    out.append(prev)
    if count < 10:
        out.append(48 + count)
    else:
        out += str(count).encode()
    out.append(10)
    return bytes(out)


def main():
    inputs = sorted(glob.glob("/input/*.in"))
    os.makedirs("/output", exist_ok=True)
    for path in inputs:
        name = os.path.basename(path)[:-3] + ".out"
        with open(path, "rb") as handle:
            data = handle.read()
        with open(os.path.join("/output", name), "wb") as handle:
            handle.write(encode(data))


if __name__ == "__main__":
    main()
