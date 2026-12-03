"""One Emoji for Your Wallet Today.

Writes exactly one emoji showing what the wallet looks like today
to /output/entry.txt. Pure standard library, deterministic,
no network access.
"""

import os

ENTRY = "\U0001f4b8"

# Gate limit from competition.yaml: the entry must be 1..280 characters.
assert 1 <= len(ENTRY) <= 280, "entry outside gate limits"

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
