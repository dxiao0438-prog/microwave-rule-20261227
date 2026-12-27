import os

TEXT = (
    "Please cover your lunch, with thanks — my ceiling knows "
    "everyone's curry by heart and would love to retire with dignity."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
