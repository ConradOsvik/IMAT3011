"""Fixed point iteration utility.

Run fixed-point iteration x_{n+1} = g(x_n) for a user-provided function expression
and an initial value x0. The function is provided as a Python expression in terms
of x, e.g. "cos(x)", "x - (x**3 - 2)/ (3*x**2)", or "0.5*(x + 2/x)".

Examples:
	uv run fixedpoint.py "cos(x)" 0.5 --tol 1e-10 --max-iter 100
	uv run fixedpoint.py "0.5*(x + 2/x)" 1.0 --verbose
"""

from __future__ import annotations

import argparse
import math
import sys
from typing import Callable, Dict


def build_parser() -> argparse.ArgumentParser:
	"""Build the argument parser for this tool.

	Expects two positional args: function expression and initial x value.
	"""
	parser = argparse.ArgumentParser(
		description=(
			"Fixed-point iteration for x_{n+1} = g(x_n). Provide g(x) as a Python "
			"expression using 'x' and math functions (e.g., 'cos(x)')."
		)
	)
	parser.add_argument(
		"func",
		help=(
			"Function expression g(x). Example: 'cos(x)' or '0.5*(x + 2/x)'. "
			"Available names: x and math.* functions like sin, cos, exp, log, pi, e."
		),
	)
	parser.add_argument("x0", type=float, help="Initial value x0 (float)")
	parser.add_argument(
		"--tol",
		type=float,
		default=1e-8,
		help="Convergence tolerance on |x_{n+1} - x_n| (default: 1e-8)",
	)
	parser.add_argument(
		"--max-iter",
		type=int,
		default=100,
		help="Maximum iterations (default: 100)",
	)
	parser.add_argument(
		"--verbose",
		action="store_true",
		help="Print each iteration value",
	)
	return parser


def _make_function(expr: str) -> Callable[[float], float]:
	"""Create a safe-ish function g(x) from a string expression.

	Supports names from Python's math module and the variable x.
	"""
	# Whitelist math module symbols
	allowed: Dict[str, object] = {k: getattr(math, k) for k in dir(math) if not k.startswith("_")}
	# Common built-ins that are safe and useful
	allowed.update({"abs": abs})
	code = compile(expr, "<expr>", "eval")

	def g(x: float) -> float:
		# Locals per call, so x is set for each evaluation
		return float(eval(code, {"__builtins__": {}}, {**allowed, "x": x}))

	return g


def fixed_point(
	g: Callable[[float], float],
	x0: float,
	*,
	tol: float = 1e-8,
	max_iter: int = 100,
	verbose: bool = False,
) -> tuple[float, int, bool]:
	"""Perform fixed-point iteration.

	Returns (x, iterations, converged).
	"""
	x = float(x0)
	for i in range(1, max_iter + 1):
		x_next = g(x)
		if not math.isfinite(x_next):
			return x_next, i, False
		if verbose:
			print(f"iter {i:3d}: x = {x_next:.12g}")
		if abs(x_next - x) < tol:
			return x_next, i, True
		x = x_next
	return x, max_iter, False


def main(func: str, x0: float, *, tol: float, max_iter: int, verbose: bool) -> int:
	"""Run the CLI logic.

	Returns an exit code (0 on success; 1 if not converged or error).
	"""
	try:
		g = _make_function(func)
	except Exception as e:  # noqa: BLE001 - surface expression errors clearly
		print(f"Invalid function expression: {e}", file=sys.stderr)
		return 1

	try:
		root, iters, ok = fixed_point(g, x0, tol=tol, max_iter=max_iter, verbose=verbose)
	except Exception as e:  # noqa: BLE001
		print(f"Error during iteration: {e}", file=sys.stderr)
		return 1

	status = "converged" if ok else "NOT converged"
	print(f"result: x = {root:.12g}  |  iterations = {iters}  |  {status}")
	return 0 if ok else 1


if __name__ == "__main__":
	parser = build_parser()
	ns = parser.parse_args()
	sys.exit(
		main(
			ns.func,
			ns.x0,
			tol=ns.tol,
			max_iter=ns.__dict__["max_iter"],  # avoid hyphen attr
			verbose=ns.verbose,
		)
	)

