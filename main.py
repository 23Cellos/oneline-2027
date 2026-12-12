import os

LINE = "In 2027 Bitcoin will likely finish above $60,000, and a major AI lab will likely ship an AI agent holding its own Bitcoin wallet, because agents transacting alone cannot open bank accounts."


def main():
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
