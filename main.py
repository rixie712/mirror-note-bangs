import os

# Do Not Cut Your Bangs, first draft after team review.
ENTRY = "Don't cut your own bangs. You're not entering a new era, you're just tired."


def main():
    """Write the entry where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
