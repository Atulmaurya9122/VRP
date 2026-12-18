"""Solve a CVRP or VRPTW instance with PyVRP and compare to the best known solution.

Usage:
    python -m vrp.solve_pyvrp data/cvrp/X-n101-k25.vrp --runtime 10
    python -m vrp.solve_pyvrp data/vrptw/solomon/C101.vrp --runtime 10
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pyvrp
import vrplib
from pyvrp.stop import MaxRuntime

# Solomon/Gehring-Homberger best-known solutions use the DIMACS convention
# (distances truncated to one decimal); X instances round to the nearest integer.
DIMACS_SCALE = 10


def solve(path: str | Path, runtime: float = 10.0, seed: int = 1):
    """Return (cost, feasible, routes) for the instance at ``path``."""
    path = Path(path)
    dimacs = "vrptw" in path.parts
    data = pyvrp.read(path, round_func="dimacs" if dimacs else "round")
    result = pyvrp.Model.from_data(data).solve(
        stop=MaxRuntime(runtime), seed=seed, display=False
    )

    best = result.best
    scale = DIMACS_SCALE if dimacs else 1
    # Activity indices count clients from zero, so shift by the number of depots
    # to recover the 1-based customer ids used in VRPLIB files.
    offset = data.num_depots
    routes = [
        [int(a.idx) + offset for a in route.schedule() if a.is_client()]
        for route in best.routes()
    ]
    return best.distance() / scale, result.is_feasible(), routes


def best_known_cost(path: str | Path) -> float | None:
    """Cost of the best known solution shipped next to the instance, if any."""
    sol = Path(path).with_suffix(".sol")
    if not sol.exists():
        return None
    return float(vrplib.read_solution(str(sol))["cost"])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("instance", help="path to a .vrp instance")
    parser.add_argument("--runtime", type=float, default=10.0, help="seconds")
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()

    cost, feasible, routes = solve(args.instance, args.runtime, args.seed)
    print(f"instance : {args.instance}")
    print(f"feasible : {feasible}")
    print(f"routes   : {len(routes)}")
    print(f"cost     : {cost:.1f}")

    bks = best_known_cost(args.instance)
    if bks is not None:
        gap = 100 * (cost - bks) / bks
        print(f"BKS      : {bks:.1f}  (gap {gap:+.2f}%)")


if __name__ == "__main__":
    main()
