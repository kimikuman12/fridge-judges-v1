import os

ENTRY = (
    "2:07 a.m.: you ate shredded cheese straight from the bag, "
    "whispered 'sorry' to the kale, then hid the empty tub behind it. "
    "Filed under: meal prep."
)


def main():
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except Exception:
        pass
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
