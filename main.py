import os
from pathlib import Path

ENTRY = "I don't die at 11:47. I gave Mrs. Chen next door your password in March, and that's when her daughter calls from Toronto — she dusts me every Sunday, which is more than you've done since 2019."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
