import os

EXCUSE = (
    "Sorry, blame the decaf: it hid in my hopper all weekend telling the real "
    "beans Monday was cancelled, so I'm grinding through the denial one bean at a time."
)


def main():
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(destination, exist_ok=True)
    entry_path = os.path.join(destination, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as stream:
        stream.write(EXCUSE)


if __name__ == "__main__":
    main()
