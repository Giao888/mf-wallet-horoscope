"""A wallet horoscope for next week — a make.fun entry.

Writes the horoscope line to entry.txt.
"""
import os

TEXT = 'This week: you sell the bottom, buy the top, and call both strategy. Mercury accepts no responsibility.'

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
