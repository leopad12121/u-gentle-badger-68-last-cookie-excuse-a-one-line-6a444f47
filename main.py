"""Write the last-cookie excuse to entry.txt.

Pure reflex, formally stated: the cookie was falling
and the mouth was the nearest safety net. The line is
fixed, so every run writes identical bytes.
"""

import os

# Excuse first, verdict second: rescue, then judgement
# on how tidy Christmas heroism tends to be.
RESCUE = "It was falling off the plate, so I caught it with my mouth. "
VERDICT = "Christmas heroism is rarely tidy."
ENTRY_TEXT = RESCUE + VERDICT  # 93 characters, cap is 120


def cookie_folder():
    """The runner's designated output directory."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    folder = cookie_folder()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    # Verify the saved bytes; the gate is a character
    # cap and a partial write would waste the entry.
    with open(path, encoding="utf-8") as handle:
        saved = handle.read()
    assert saved == ENTRY_TEXT, "excuse was not written in full"
    print(f"excuse delivered: {len(saved)} characters")


if __name__ == "__main__":
    main()
