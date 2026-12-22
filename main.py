import os

ENTRY = (
    "3-minute breakfast: scatter shredded Parmesan in a hot dry pan, crack "
    "one egg on top, cook until cheese becomes crisp, golden lace "
    "around a jammy yolk; tear and dip salty shards."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
