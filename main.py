import os

LINE = "I lit you at 3 a.m. eating your roommate's lasagna with her fork, whispering 'quality control.' At breakfast you'll blame her boyfriend. He moved out in June."


def main():
    assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
    assert "\n" not in LINE, "entry must be a single line"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
