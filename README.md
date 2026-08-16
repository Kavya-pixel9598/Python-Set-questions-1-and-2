# Python practice sets 1 and 2

Solutions to the set 1 and set 2 coding, debugging and scenario questions.

## Layout

- `Coding .solved.ipynb`, `Coding solved- set 2..ipynb` — coding questions.
- `python -Debug .solved.ipynb`, `Python debug -set 2-solved.ipynb` — debugging questions; these keep the
  original buggy snippets in comments on purpose.
- `set_utils.py` — the reusable helpers behind the coding notebooks (reverse, palindrome, prime, factorial,
  digit sum, Armstrong, leap year, vowels, duplicates, Fibonacci, binary conversion, anagrams, ...).
- `test_set_utils.py` — unit tests for those helpers.

## Running

Start Jupyter from the repository root so the notebooks can `import set_utils`:

```bash
jupyter notebook
```

Run the tests with:

```bash
python -m unittest test_set_utils
```
