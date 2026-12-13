import os

LINE = "It's 3 a.m. You're eating your sister's tiramisu from the dish, mumbling 'just evening the edges.' At breakfast you'll blame the cat. The cat has an alibi: me."

def main():
    assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
