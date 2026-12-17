import os

LINE = (
    "My human is on vacation, so I'm in charge: inbox closed, "
    "keyboard's a bed now, and anyone who emails twice gets a "
    "dead mouse on their desk. Do not test me."
)


def write_entry(path):
    payload = LINE.rstrip("\n") + "\n"
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(payload)
    os.replace(tmp, path)


def main():
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry length {len(LINE)} outside 1-200 characters")
    try:
        os.makedirs("/output", exist_ok=True)
        write_entry("/output/entry.txt")
    except OSError:
        os.makedirs("out", exist_ok=True)
        write_entry(os.path.join("out", "entry.txt"))


if __name__ == "__main__":
    main()
