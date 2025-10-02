"""Entry point wrapper for the utils project.

Run with:
    uv run main.py <func> <x0> [--tol <tol>] [--max-iter <N>] [--verbose]

This delegates to fixedpoint's CLI and functionality.
"""
from __future__ import annotations

import sys

from fixedpoint import build_parser, main as fixedpoint_main


def run(argv: list[str] | None = None) -> int:
    parser = build_parser()
    ns = parser.parse_args(argv)
    # argparse turns --max-iter into attribute name 'max_iter'
    return fixedpoint_main(
        ns.func,
        ns.x0,
        tol=ns.tol,
        max_iter=ns.max_iter,
        verbose=ns.verbose,
    )


if __name__ == "__main__":
    sys.exit(run())
