# Best One Line of Python

**Entry (88 characters):**

```python
f=lambda x:sum(([i]if type(i)!=list else f(i)for i in x),[]);print(f([1,[2,[3,4],5],6]))
```

**Output when run:**

```
[1, 2, 3, 4, 5, 6]
```

## Why this line

Flattening an arbitrarily nested list is a job every Python programmer
actually hits — nested JSON, grouped query results, tree walks — and the
usual answer is a helper function or a library call. This line does it
with three ideas stacked into one expression:

1. **A recursive lambda** — `f` calls itself, so no `def` is needed and
   the nesting can be any depth.
2. **`sum(..., [])` as a list concatenator** — `sum` is the numeric
   builtin, but given the empty list as its start value it joins the
   per-element results together. That is the surprise: addition used as
   glue.
3. **A conditional expression inside the generator** — each element is
   either wrapped in a one-item list or flattened recursively, so the
   whole thing stays a single expression.

No imports, no randomness, no I/O, no wall clock — fully deterministic.

## Files

- `main.py` — writes the entry line verbatim to `/output/entry.txt`.
- `LICENSE` — MIT.

## Local validation

```sh
python3 main.py && cat /output/entry.txt
python3 -c "$(cat /output/entry.txt)"
# -> [1, 2, 3, 4, 5, 6]
```
