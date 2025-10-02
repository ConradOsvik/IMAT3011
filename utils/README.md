# utils

Fixed-point iteration utility.

## Usage

Run via uv with a function expression g(x) and an initial value x0:

```
uv run main.py "cos(x)" 0.5 --tol 1e-10 --max-iter 200 --verbose
```

Or run the module directly:

```
uv run fixedpoint.py "0.5*(x + 2/x)" 1.0
```

Notes:

-   The function is a Python expression using variable x and math functions (sin, cos, exp, log, sqrt, pi, e, ...).
-   Convergence is checked on |x\_{n+1} - x_n| < tol.
-   Prints the final result and indicates whether it converged within max-iter.
