"""Write the funniest one-line 3 A.M. cat text to /output/entry.txt."""

import os

LINE = "there is one (1) kibble in my bowl so legally i have never been fed. come fix your crime."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
