import os

SENTENCE = (
    "Whisk an egg yolk with a spoonful of Japanese mayo in the bowl, "
    "then stream in hot noodle broth: it emulsifies into a silky "
    "pale-gold sauce clinging glossily to every strand."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
