import os

# One-sentence dev horror story entry for the make.fun bounty.
# Deterministic: writes the same entry text to $MAKEFUN_OUTPUT_DIR/entry.txt

ENTRY = "I deployed on Friday at 5pm because the tests were green — they were green because the test runner had silently stopped running them."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
