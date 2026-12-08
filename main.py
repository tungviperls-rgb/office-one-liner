import os
import sys

LINE = "Our 15-minute standup started at 9:00; by 10:47 my manager was still reading my own spreadsheet aloud to me, so I started invoicing my soul in 15-minute increments."

def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 280, f"entry must be 1-280 chars, got {len(line)}"
    assert line.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)
    print(f"chars: {len(line)}")

if __name__ == "__main__":
    main()
