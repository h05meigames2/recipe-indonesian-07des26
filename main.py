"""Ayam Geprek Sambal Bawang — make.fun bounty entry.

Writes one concrete Indonesian recipe to /output/entry.txt: the dish,
its ingredients with amounts, and clear steps a home cook can follow.
Deterministic, Python 3 standard library only, no network access.

Bounty: One Perfect Dish: The Indonesian Recipe Bounty
Slug: u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3
Gate: /output/entry.txt must be UTF-8 text of 1-1000 characters, not only
whitespace.
"""

import os
import sys

ENTRY_TEXT = """AYAM GEPREK SAMBAL BAWANG

Ayam goreng tepung renyah digeprek di atas sambal bawang mentah yang pedas segar, dimakan dengan nasi hangat. Kulitnya berderak saat digeprek, sambalnya meledak pedas di lidah. Sekali coba, susah berhenti.

BAHAN (2 porsi):
- 2 potong paha ayam (300 g)
- 100 g tepung terigu, 1 sdt bawang putih bubuk, 1/2 sdt garam, 1/2 sdt merica
- 1 butir telur, kocok lepas
- 10 cabai rawit merah, 3 siung bawang putih, 1/2 sdt garam, 1 sdt gula
- 3 sdm minyak panas
- Minyak goreng secukupnya
- Nasi hangat dan mentimun untuk penyajian

LANGKAH:
1. Lumuri ayam dengan garam dan merica, diamkan 15 menit.
2. Celup ke telur, gulingkan ke tepung berbumbu sampai rata.
3. Goreng dalam minyak panas api sedang 8-10 menit sampai kuning keemasan dan renyah; tiriskan.
4. Ulek cabai, bawang putih, garam, dan gula kasar-kasar; siram minyak panas, aduk.
5. Geprek ayam di atas sambal sampai agak pipih, sajikan segera dengan nasi hangat."""

MIN_CHARS = 1
MAX_CHARS = 1000


def validate(text):
    """Return a list of problems with ``text``; empty when it is valid.

    Valid means: 1-1000 characters, not only whitespace, no tabs or
    control characters, no doubled spaces, no leading/trailing
    whitespace — and, as a recipe, it must contain a BAHAN section, a
    LANGKAH section, concrete amounts, and numbered steps.
    """
    problems = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if len(text) < MIN_CHARS:
        problems.append("entry is empty")
    if len(text) > MAX_CHARS:
        problems.append("entry is longer than 1000 characters")
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    if "\t" in text:
        problems.append("entry contains a tab")
    if any(ord(ch) < 32 and ch not in "\n" for ch in text):
        problems.append("entry contains a control character")
    if "  " in text:
        problems.append("entry contains doubled spaces")
    if text.strip() == "":
        problems.append("entry is only whitespace")
    if "BAHAN" not in text:
        problems.append("entry has no BAHAN (ingredients) section")
    if "LANGKAH" not in text:
        problems.append("entry has no LANGKAH (steps) section")
    if not any(ch.isdigit() for ch in text):
        problems.append("entry has no amounts (no digits found)")
    numbered = [line for line in text.splitlines()
                if line[:2] in ("1.", "2.", "3.", "4.", "5.")]
    if len(numbered) < 3:
        problems.append("entry has fewer than 3 numbered steps")
    return problems


def main():
    problems = validate(ENTRY_TEXT)
    if problems:
        for problem in problems:
            print("invalid entry: " + problem, file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY_TEXT:
        print("verification failed: entry.txt does not match ENTRY_TEXT",
              file=sys.stderr)
        return 1
    byte_len = len(ENTRY_TEXT.encode("utf-8"))
    print("wrote %s (%d characters, %d bytes)" % (path, len(ENTRY_TEXT),
                                                  byte_len))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
