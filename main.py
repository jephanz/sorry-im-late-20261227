import os

LINE = (
    "Sorry \u2014 I replied brilliantly in my head, but "
    "apparently my thumbs were never notified."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
