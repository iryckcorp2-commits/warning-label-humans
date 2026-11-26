import os

ENTRY = "WARNING: human may begin any sentence with 'actually' and cannot be switched off."

# The entry must stay exactly one line and within the 160 character limit.
assert "\n" not in ENTRY and len(ENTRY) <= 160


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
