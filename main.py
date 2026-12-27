import os

TEXT = (
    "Dear colleagues, kindly cover your lunch, wipe splatters, "
    "and take leftovers home — thank you! Our microwave reheats lunch, "
    "not fish perfume or soup graffiti."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
