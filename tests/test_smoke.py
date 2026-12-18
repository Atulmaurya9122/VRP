"""Smoke tests: both solvers return feasible, complete solutions on small instances."""

from pathlib import Path

import vrplib

from vrp.solve_ortools import solve as solve_ortools
from vrp.solve_pyvrp import best_known_cost, solve as solve_pyvrp

DATA = Path(__file__).resolve().parent.parent / "data"
CVRP = DATA / "cvrp" / "X-n101-k25.vrp"
VRPTW = DATA / "vrptw" / "solomon" / "C101.vrp"


def _served(routes):
    return sorted(c for route in routes for c in route)


def test_pyvrp_cvrp_serves_every_customer():
    cost, feasible, routes = solve_pyvrp(CVRP, runtime=2)
    n_customers = vrplib.read_instance(str(CVRP))["dimension"] - 1
    assert feasible
    assert _served(routes) == list(range(1, n_customers + 1))
    assert cost >= best_known_cost(CVRP)  # nothing beats the BKS


def test_pyvrp_vrptw_is_feasible():
    cost, feasible, routes = solve_pyvrp(VRPTW, runtime=2)
    assert feasible
    assert _served(routes) == list(range(1, 101))
    assert cost >= best_known_cost(VRPTW) - 1e-6


def test_ortools_cvrp_serves_every_customer():
    cost, routes = solve_ortools(CVRP, runtime=2)
    n_customers = vrplib.read_instance(str(CVRP))["dimension"] - 1
    assert _served(routes) == list(range(1, n_customers + 1))
    assert cost >= best_known_cost(CVRP)
