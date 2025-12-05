# API Reference

## Core

### amn.Optimizer
- optimize(max_iterations=500, tolerance=1e-4) -> Solution
- decode() -> List[Tuple[int, int]]

### amn.Solution
- assignments: list
- energy: float
- energies: list[float]
- converged: bool
- iterations: int

### Objectives (amn.core.objectives)
- CoverageObjective(weight=1.0, target=1.0)
- SparsityObjective(weight=1.0)
- FairnessObjective(weights, weight=1.0)
- SumToOneObjective(weight=1.0, axis="row"|"col")
- EntropyObjective(weight=1.0)
- LinearObjective(coefficients, weight=1.0, minimize=True)
- QuadraticObjective(weight=1.0)

## Scheduling (amn.problems.scheduling)
### Classes
- Resource(name: str, capacity: float, skills: Set[str])
- Task(name: str, duration: float, required_skills: Set[str])
- ConstraintSpec.no_overlap() | .skill_match() | .capacity(max_hours)
- Scheduler(resources, tasks, constraints, ...)

### Methods
- Scheduler.optimize(max_iterations=500, tolerance=1e-4) -> Solution

## Routing (amn.problems.routing)
### Classes
- Location(name: str, x: float, y: float)
- Vehicle(name: str, capacity: float, depot_index: int = 0)
- Delivery(name: str, location_index: int, demand: float, time_window: Optional[Tuple[float, float]] = None)
- Router(locations, vehicles, deliveries, ...)

### Methods
- Router.optimize(max_iterations=500, tolerance=1e-4) -> Solution
- Router.get_routes(solution) -> Dict[str, List[Delivery]]

## Allocation (amn.problems.allocation)
### Classes
- Asset(name: str, expected_return: float, risk: float, min_weight=0.0, max_weight=1.0)
- Allocator(assets, risk_tolerance=0.5, budget=1.0, ...)
- Resource(name: str, value: float, cost: float = 1.0, min_allocation=0.0, max_allocation=1.0)
- ResourceAllocator(resources, budget=1.0, ...)

### Methods
- Allocator.optimize(...) -> Solution
- Allocator.get_weights(solution) -> Dict[str, float]
- Allocator.expected_return(solution) -> float
- Allocator.expected_risk(solution) -> float
- ResourceAllocator.optimize(...) -> Solution
