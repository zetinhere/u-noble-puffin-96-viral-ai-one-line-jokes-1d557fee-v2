#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes one original one-line joke to /output/entry.txt.

Candidate pool (all written for this bounty, scored against the judge's
brief: original one-liner first, then funnier, sharper surprise, truer
observation, cleaner punchline):

  1. "My AI has read the entire internet and still thinks my password
     needs one more special character."
     True, but the punchline is a familiar password gripe — low surprise.
  2. "I asked my AI to write my dating profile; it listed 'emotionally
     available' under known bugs."
     Sharp twist, but dating-profile jokes are a crowded opening.
  3. "I told my AI to be more human; now it ghosts my emails and blames
     the Wi-Fi."
     True and relatable, but the twist is telegraphed by "more human".
  4. "My AI assistant is fluent in 40 languages and still can't
     understand what I mean by 'just fix it'."
     True, clean, but the surprise lands soft.
  5. "My AI learned from the whole internet, which explains why it
     argues like a comment section."  <-- SHIPPED
     Best of the pool: the premise (trained on the whole internet) is a
     true, recognizable observation, and the punchline reframes it in one
     unexpected image. Tight, one clause of setup, one clause of twist,
     no extra explanation. Deliberately different in structure from the
     field's common "I asked my AI..." opening.

Shipped line: 91 chars, 1 line, UTF-8.
"""

JOKE = "My AI learned from the whole internet, which explains why it argues like a comment section."


def main() -> None:
    import os

    # Gate self-check: mirror the sealed scorer (1-280 chars, one line,
    # UTF-8, not only whitespace) so a bad line fails loudly, never ships.
    text = JOKE.strip()
    assert 1 <= len(text) <= 280, f"joke is {len(text)} chars"
    assert "\n" not in text, "joke must be a single line"
    text.encode("utf-8")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
