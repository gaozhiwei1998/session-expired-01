"""Entry for make.fun competition u-azazex-your-session-has-expired-the-one-line-6bbcc24e.

Writes one painful session-expired line to /output/entry.txt (gate: 199 characters).

Why this line: the pain is never the login itself, it is everything
the login throws away. The deleted form is the wound everyone
recognises, typed twice and trusted once. Proving you are human
to a machine that forgot you is the absurd final step. The notice
stays polite on the surface, which makes the cruelty underneath
funnier. It reads like a real system message that finally stopped
pretending to be sorry.
"""
import os

LINE = "Your session has expired: please log in again, retype the form we just deleted, and prove you are human to the machine that forgot you."


def write_entry(line, out_dir):
    """Validate the entry line and write it to entry.txt, returning its path."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty")
    if len(text) > 199:
        raise ValueError("entry line is over the 199-character gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
