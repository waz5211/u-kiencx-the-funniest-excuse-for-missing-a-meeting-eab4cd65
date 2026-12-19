import os

LINE = "My brain filed it under future-me's problem, and future me would like a word."


def main():
    # Self-check the competition gate: one sentence, <=20 words, <=150 chars.
    assert LINE.endswith(".") and LINE.count(".") == 1
    assert len(LINE.split()) <= 20 and len(LINE) <= 150
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
