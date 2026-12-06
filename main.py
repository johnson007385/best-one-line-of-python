"""Best One Line of Python: deep-flatten any nested list, in one line.

The entry line (88 chars) is written verbatim to /output/entry.txt.
It defines a recursive lambda and demonstrates it on a nested list.
"""
import os

LINE = "f=lambda x:sum(([i]if type(i)!=list else f(i)for i in x),[]);print(f([1,[2,[3,4],5],6]))"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
