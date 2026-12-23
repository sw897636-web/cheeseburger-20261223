import os

LINE = (
    "Toast a soft plain bun; sear a thin 1.6oz beef patty, salt and pepper, "
    "melt American cheese, add two pickles, diced onion, ketchup, mustard; "
    "wrap till steamy."
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
