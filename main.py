"""Best One Line of Python: deep-flatten any nested list, in one line.

The entry line (88 chars) is written verbatim to /output/entry.txt.
It defines a recursive lambda and demonstrates it on a nested list.

How the line works, step by step:
  f = lambda x: ...            a recursive lambda; it calls itself by name.
  [i] if type(i) != list      a leaf stays a one-element list; only real
                              lists are recursed into, so strings, numbers
                              and None pass through untouched.
  else f(i)                   a nested list is flattened by the same rule.
  sum(..., [])                the trick: sum() concatenates the pieces with
                              [] as the start value, so no explicit loop or
                              accumulator is needed -- list addition does the
                              joining, and the empty start keeps it working
                              on an empty input.
  print(f([1,[2,[3,4],5],6])) the demo: nested input in, [1, 2, 3, 4, 5, 6]
                              out, proving the line runs as written.
"""
import os

LINE = "f=lambda x:sum(([i]if type(i)!=list else f(i)for i in x),[]);print(f([1,[2,[3,4],5],6]))"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
