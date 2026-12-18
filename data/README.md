# Benchmark data

All instances are public academic benchmarks, copied from the
[PyVRP Instances](https://github.com/PyVRP/Instances) repository (MIT license,
see `LICENSE-PyVRP-Instances`), which in turn took them from
[CVRPLIB](http://vrp.atd-lab.inf.puc-rio.br/). Each `.vrp` file has a matching
`.sol` file with the best known solution (BKS). Please do not report new BKS here.

| Folder | Problem | Instances | Rounding used for BKS |
|---|---|---|---|
| `cvrp/` | Capacitated VRP, X set (100 to 500 customers) | X-n101-k25, X-n153-k22, X-n200-k36, X-n251-k28, X-n303-k21, X-n502-k39 | nearest integer |
| `vrptw/solomon/` | VRP with time windows, all 56 Solomon instances (100 customers) | C1xx, C2xx, R1xx, R2xx, RC1xx, RC2xx | DIMACS (truncated to one decimal) |

The full CVRP X set (100 instances) and the Gehring and Homberger VRPTW sets
(200 to 1000 customers) are in the PyVRP Instances repository if you need more.

## References

- Uchoa, E. et al. (2017). New benchmark instances for the Capacitated Vehicle
  Routing Problem. *European Journal of Operational Research*, 257(3), 845-858.
  https://doi.org/10.1016/j.ejor.2016.08.012
- Solomon, M. M. (1987). Algorithms for the vehicle routing and scheduling
  problems with time window constraints. *Operations Research*, 35(2), 254-265.
