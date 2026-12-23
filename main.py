import os

ENTRY = (
    "Mr. Ortiz has turned my service key every Friday for six years without a hello, "
    "so I stopped between 9 and 10 and made him say it to the intercom."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    with open(path, encoding="utf-8") as f:
        written = f.read().strip()
    assert written == ENTRY and 1 <= len(written) <= 160


if __name__ == "__main__":
    main()
