# VRP

Small toolkit for solving and benchmarking the Vehicle Routing Problem on public instances.

- **Data** (`data/`): CVRP X instances and the Solomon VRPTW set, with best known solutions. See `data/README.md` for sources and licenses.
- **PyVRP solver** (`vrp/solve_pyvrp.py`): hybrid genetic search for CVRP and VRPTW.
- **OR-Tools baseline** (`vrp/solve_ortools.py`): guided local search for CVRP.

## Setup

```bash
pip install -r requirements.txt
```

## Usage

```bash
# Capacitated VRP
python -m vrp.solve_pyvrp data/cvrp/X-n101-k25.vrp --runtime 10
python -m vrp.solve_ortools data/cvrp/X-n101-k25.vrp --runtime 10

# VRP with time windows
python -m vrp.solve_pyvrp data/vrptw/solomon/C101.vrp --runtime 10
```

Each run prints whether the solution is feasible, the number of routes, its cost and the gap to the best known solution (BKS).

## Tests

```bash
pytest
```

## Example results (5 s per run, seed 1; results vary slightly by machine)

| Instance | PyVRP | OR-Tools | BKS |
|---|---|---|---|
| X-n101-k25 (CVRP) | 27659 | 29211 | 27591 |
| C101 (VRPTW) | 827.3 | n/a | 827.3 |
