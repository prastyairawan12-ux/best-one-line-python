# best-one-line-python

[![Bounty](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/prastyairawan12-ux/best-one-line-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/prastyairawan12-ux/best-one-line-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

```python
print((lambda f: f(f, 10))(lambda s, n: n if n < 2 else s(s, n - 1) + s(s, n - 2)))
```

This single line computes Fibonacci(10) = 55 with no named function at all.
It uses the classic anonymous-recursion trick: a lambda passes itself to
itself as its first argument, so it can call itself recursively without ever
being given a name. Run it as written and it prints `55`.

## Run it

```sh
python3 main.py
```

This writes the one-liner to `/output/entry.txt` and prints its sha256.

Bounty: https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875
