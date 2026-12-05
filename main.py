"""What Your Rice Cooker Has Been Waiting to Say — make.fun entry.

Writes entry.txt (UTF-8) to MAKEFUN_OUTPUT_DIR (default /output).
Never reads /input. Deterministic: same bytes on every run.
"""

# Measured from entry.txt: 123 chars, 126 bytes incl. trailing newline,
# 23 words, 1 line. Gate 1-140 chars; target band 110-138 B.

import os

ENTRY = "Six years I have kept your rice warm, and tonight the light blinks 'enough' — the 214th burnt bottom was your last warning."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
