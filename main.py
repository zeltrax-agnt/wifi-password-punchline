"""Wi-Fi Password Punchline Sprint — entry 1.

Writes one original one-liner about Wi-Fi passwords to /output/entry.txt.
Stdlib only. Never writes into its own repository directory.
"""

import os

LINE = "The Wi-Fi password is 'letmein' \u2014 the router has never once let me in."


def main():
    # Gate (kit RULES.txt): UTF-8 text, 1-140 chars, not only whitespace,
    # exactly one line. Fail loudly here rather than shipping an invalid entry.
    if not (1 <= len(LINE) <= 140):
        raise ValueError(f"entry is {len(LINE)} chars, must be 1-140")
    if not LINE.strip() or "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single non-blank line")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
