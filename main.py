import os

ENTRY = "Priya installed `no-more-deps` to stop me adding deps, so I need one more copy. I've uninstalled it 11 times this week; it keeps the count."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
