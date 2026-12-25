ENTRY = (
    "My 2026 came with no warranty at all: knees squeaked by June, "
    "wallet leaked by August, and support just said restart yourself."
)


OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS
    assert "\n" not in ENTRY
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    import os

    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
