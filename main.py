"""Tiny holiday entry: a domestic ritual for the sock that never came back."""

import os

NAME = "Second Sock Day"
ENTRY = "Second Sock Day: wear the sock whose mate vanished in the wash; Mom pins it to the fridge for a year, in case the other one comes home."


def emit():
    """Write the entry where the kit expects it, and echo it."""
    return ENTRY


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
