# Changelog

All notable changes to this project will be documented in this file.

## [2.0.0] - 2024-12-05

### Added
- **Router** - Full vehicle routing solver with distance optimization, time windows, capacity constraints
- **Allocator** - Portfolio optimization with risk/return balancing, diversification
- **ResourceAllocator** - General budget allocation solver
- **Shared objectives library** (`amn.core.objectives`):
  - `CoverageObjective`, `SparsityObjective`, `FairnessObjective`
  - `SumToOneObjective`, `EntropyObjective`
  - `LinearObjective`, `QuadraticObjective`
  - `DistanceObjective`, `PairwiseDistanceObjective`
- **Utilities module** (`amn.core.utils`) - Shared matrix operations
- **Comprehensive tests** - 28 tests covering all modules
- **Benchmarks** - Comparisons vs OR-Tools, SciPy, greedy heuristics
- `__version__` attribute for runtime version checking
- Expanded README with use cases, examples, FAQ
- BENCHMARKS.md with real performance data

### Changed
- Renamed `Constraint` to `ConstraintSpec` in scheduling (kept alias for backward compatibility)
- Refactored objectives to use shared base classes
- Updated API reference documentation

### Removed
- `setup.py` (now using `pyproject.toml` only)
- Duplicate utility functions across modules

## [0.1.0] - 2024-11-XX

### Added
- Initial release
- Core optimizer with momentum-based gradient descent
- Scheduler for task assignment problems
- Basic constraints (bounds, mask, capacity, row-one-hot)
- Examples for scheduling, routing, portfolio optimization
