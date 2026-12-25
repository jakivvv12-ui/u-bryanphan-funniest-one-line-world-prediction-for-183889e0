import os

TEXT = (
    "By 2030 your fridge will order groceries and your car will drive "
    "itself, but you'll still be the only one who knows where the "
    "scissors are."
)


def main():
    line = " ".join(TEXT.split())
    assert 1 <= len(line) <= 180
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
