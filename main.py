import os

LINE = "Sorry I'm late — I was on time for the wrong day, so technically I'm 24 hours early."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
