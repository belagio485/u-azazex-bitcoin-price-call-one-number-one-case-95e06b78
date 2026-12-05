import os

TEXT = "BTC at $46,850 by 21:00 WIB today: the flush to $42,000 washed out leverage, so short-covering carries price back toward the $48,000 breakdown shelf into the US open; wrong on a close below $42,000."


def output_path():
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        return "entry.txt"


def main():
    with open(output_path(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
