#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

Writes one newspaper headline to /output/entry.txt.
Pure stdlib, deterministic, no network.
"""

HEADLINE = (
    "CRYPTO, 17, DIES AFTER LONG ILLNESS; "
    "SURVIVED BY 400 MILLION WALLETS AND NOT A SINGLE DOLLAR"
)

import os


def main() -> None:
    text = HEADLINE.strip()
    assert 1 <= len(text) <= 200, "headline must be 1-200 characters"
    assert text == text.strip() and "\n" not in text, "headline must be one line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
