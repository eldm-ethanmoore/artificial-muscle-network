# AMN Roadmap

## Good First Issues

These are beginner-friendly contributions:

### New Objectives
- [ ] `DeadlineObjective` - Penalize tasks completed after deadline
- [ ] `PreferenceObjective` - Soft preferences for specific assignments
- [ ] `MinimizeMaxLoadObjective` - Minimize the maximum load on any resource

### New Constraints
- [ ] `PrecedenceConstraint` - Task A must complete before Task B
- [ ] `ExclusionConstraint` - Certain tasks cannot be assigned to certain resources
- [ ] `TimeSlotConstraint` - Resources only available during specific windows

### Router Enhancements
- [ ] TSP solver (single vehicle, visit all)
- [ ] Multi-depot support
- [ ] Route sequencing (order stops optimally)

### Allocator Enhancements
- [ ] Covariance matrix estimation from historical returns
- [ ] Black-Litterman model integration
- [ ] Transaction cost modeling

### Documentation
- [ ] Jupyter notebook tutorials
- [ ] Video walkthrough
- [ ] More real-world examples

### Testing
- [ ] Property-based tests with Hypothesis
- [ ] Benchmark regression tests
- [ ] Edge case coverage

## Future Major Features

- **Streaming/Online optimization** - Update solutions as new tasks arrive
- **Warm starting** - Resume optimization from previous solution
- **Parallel objectives** - Compute gradients in parallel
- **WASM build** - Run in browser via Pyodide
- **CLI tool** - `amn solve problem.yaml`

## Non-Goals

Things we intentionally don't plan to add:
- NumPy/SciPy dependency (zero-dep is core value prop)
- Exact/optimal solvers (use OR-Tools for that)
- Support for Python < 3.9
