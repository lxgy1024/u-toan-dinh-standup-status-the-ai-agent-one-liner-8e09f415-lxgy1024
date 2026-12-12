import os

LINE = (
    "Yesterday: shipped dark mode, light mode, and a third mode nobody can describe. "
    "Today: shipping the undo button. "
    "Blocked by: my context window ends mid-s—"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
