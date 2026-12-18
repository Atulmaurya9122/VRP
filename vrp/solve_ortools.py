"""Solve a CVRP instance (VRPLIB format) with Google OR-Tools as a baseline.

Usage:
    python -m vrp.solve_ortools data/cvrp/X-n101-k25.vrp --runtime 10
"""

from __future__ import annotations

import argparse
import math
import re
from pathlib import Path

import vrplib
from ortools.constraint_solver import pywrapcp, routing_enums_pb2

from vrp.solve_pyvrp import best_known_cost


def solve(path: str | Path, runtime: int = 10):
    """Return (cost, routes) for the CVRP instance at ``path``."""
    inst = vrplib.read_instance(str(path))
    dist = inst["edge_weight"].astype(int)
    demand = [int(d) for d in inst["demand"]]
    capacity = int(inst["capacity"])

    # X instances encode the minimum fleet size in the name (…-kNN); allow slack.
    match = re.search(r"-k(\d+)", Path(path).stem)
    min_vehicles = int(match.group(1)) if match else 10
    vehicles = math.ceil(1.5 * min_vehicles)

    manager = pywrapcp.RoutingIndexManager(len(dist), vehicles, 0)
    routing = pywrapcp.RoutingModel(manager)

    def distance_cb(i: int, j: int) -> int:
        return int(dist[manager.IndexToNode(i)][manager.IndexToNode(j)])

    def demand_cb(i: int) -> int:
        return demand[manager.IndexToNode(i)]

    transit = routing.RegisterTransitCallback(distance_cb)
    routing.SetArcCostEvaluatorOfAllVehicles(transit)
    load = routing.RegisterUnaryTransitCallback(demand_cb)
    routing.AddDimensionWithVehicleCapacity(load, 0, [capacity] * vehicles, True, "Load")

    params = pywrapcp.DefaultRoutingSearchParameters()
    params.first_solution_strategy = (
        routing_enums_pb2.FirstSolutionStrategy.PATH_CHEAPEST_ARC
    )
    params.local_search_metaheuristic = (
        routing_enums_pb2.LocalSearchMetaheuristic.GUIDED_LOCAL_SEARCH
    )
    params.time_limit.seconds = runtime

    solution = routing.SolveWithParameters(params)
    if solution is None:
        raise RuntimeError("OR-Tools found no feasible solution")

    routes = []
    for v in range(vehicles):
        index, route = routing.Start(v), []
        while not routing.IsEnd(index):
            node = manager.IndexToNode(index)
            if node != 0:
                route.append(node)
            index = solution.Value(routing.NextVar(index))
        if route:
            routes.append(route)
    return solution.ObjectiveValue(), routes


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("instance", help="path to a CVRP .vrp instance")
    parser.add_argument("--runtime", type=int, default=10, help="seconds")
    args = parser.parse_args()

    cost, routes = solve(args.instance, args.runtime)
    print(f"instance : {args.instance}")
    print(f"routes   : {len(routes)}")
    print(f"cost     : {cost}")
    bks = best_known_cost(args.instance)
    if bks is not None:
        print(f"BKS      : {bks:.0f}  (gap {100 * (cost - bks) / bks:+.2f}%)")


if __name__ == "__main__":
    main()
