import os

LINE = (
    "My human is on vacation, so I'm in charge: inbox closed, "
    "keyboard's a bed now, and anyone who emails twice gets a "
    "dead mouse on their desk. Do not test me."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        os.makedirs("out", exist_ok=True)
        with open(os.path.join("out", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
