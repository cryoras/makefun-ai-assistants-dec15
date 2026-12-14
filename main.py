import os

# The joke turns on a familiar daily habit: asking an AI to soften a text.
# It swaps a classic non-apology for a real one, so the punch is instant.
# "We're" makes the assistant a reluctant partner in the accountability.
TEXT = "My AI proofread my apology and changed 'sorry you feel that way' to 'sorry.' Apparently we're doing accountability now."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
