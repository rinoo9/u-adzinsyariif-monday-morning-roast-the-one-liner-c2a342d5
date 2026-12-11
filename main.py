import os

ENTRY = (
    "Monday is the only day my alarm and I lie to each other nine times before "
    "7 a.m., then my inbox schedules a 'quick sync' that outlasts my will to live."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
