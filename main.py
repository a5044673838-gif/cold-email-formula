"""Write the cold-email subject-line formula entry to /output/entry.txt.

Entry: 119 characters (excluding the trailing newline), 19 words.
Gate: 1-280 characters and under 40 words total, so this passes both.
"""
import os

ENTRY = (
    "Formula: [Name], [their win] - but [costly leak]? "
    "Example: Maya, 40% trial growth - but onboarding emails nobody opens?"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
