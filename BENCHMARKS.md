# AMN Benchmarks

Real performance comparisons against industry-standard optimization tools.

**Test Environment:** Windows 11, Python 3.12, AMD/Intel CPU  
**Competitors:** Google OR-Tools 9.14, SciPy 1.14, Greedy heuristics

---

## Scheduling: Task Assignment

**Problem:** Assign N tasks to M workers, respecting skill requirements and capacity limits.

### Results

| Problem Size | AMN | OR-Tools | Greedy |
|--------------|-----|----------|--------|
| **10 tasks, 3 workers** | | | |
| Time | 3 ms | 36 ms | <1 ms |
| Tasks Assigned | 9/10 | 9/10 ✓ optimal | 9/10 |
| **25 tasks, 5 workers** | | | |
| Time | 42 ms | 20 ms | <1 ms |
| Tasks Assigned | 23/25 | 23/25 ✓ optimal | 21/25 |
| **50 tasks, 10 workers** | | | |
| Time | 653 ms | 79 ms | <1 ms |
| Tasks Assigned | 50/50 | 50/50 ✓ optimal | 50/50 |
| **100 tasks, 15 workers** | | | |
| Time | 3.5 s | 190 ms | <1 ms |
| Tasks Assigned | 98/100 | 100/100 ✓ optimal | 100/100 |
| **200 tasks, 20 workers** | | | |
| Time | 8.9 s | 1.5 s | <1 ms |
| Tasks Assigned | 167/200 | 181/200 ✓ optimal | 146/200 |

### Analysis

**OR-Tools wins on:**
- Solution optimality (guaranteed)
- Speed for medium-large problems
- Scalability

**AMN wins on:**
- Simplicity (3 lines vs 50+ lines of code)
- Zero dependencies
- Multi-objective handling (fairness built-in)
- Small problems (< 25 tasks)

**Greedy wins on:**
- Raw speed
- Simplicity

**Greedy loses on:**
- Solution quality (worst at large scale)

### When to use what

| Scenario | Recommendation |
|----------|---------------|
| < 50 tasks, quick prototype | **AMN** - simple API, good solutions |
| Need optimal solution | **OR-Tools** - guaranteed optimality |
| > 200 tasks, production | **OR-Tools** - better scaling |
| Can't install dependencies | **AMN** - zero deps |
| Need fairness balancing | **AMN** - built-in objective |
| Real-time (< 10ms) | **Greedy** - fastest |

---

## Portfolio Allocation

**Problem:** Allocate budget across N assets balancing risk and return.

### Results (Risk Tolerance = 0.3, conservative)

| Portfolio Size | AMN | SciPy | Equal Weight |
|----------------|-----|-------|--------------|
| **5 assets** | | | |
| Time | 7.5 ms | 12.7 ms | <1 ms |
| Return | 12.5% | 8.8% | 9.7% |
| Risk | 11.1% | 3.8% | 5.1% |
| Sharpe | 1.14 | **2.32** | 1.91 |
| **10 assets** | | | |
| Time | 4.2 ms | 14.7 ms | <1 ms |
| Return | 9.9% | 8.1% | 8.4% |
| Risk | 4.4% | 2.7% | 3.3% |
| Sharpe | 2.27 | **2.96** | 2.54 |
| **25 assets** | | | |
| Time | 3.9 ms | 30.1 ms | <1 ms |
| Return | 10.5% | 9.9% | 8.8% |
| Risk | 3.4% | 2.6% | 2.6% |
| Sharpe | 3.10 | **3.78** | 3.40 |
| **50 assets** | | | |
| Time | **6.7 ms** | 50.7 ms | <1 ms |
| Return | 10.6% | 11.0% | 8.8% |
| Risk | 2.7% | 2.4% | 1.9% |
| Sharpe | 4.01 | 4.49 | **4.55** |
| **100 assets** | | | |
| Time | **11.9 ms** | 102.5 ms | <1 ms |
| Return | 10.3% | 11.9% | 8.5% |
| Risk | 1.9% | 2.1% | 1.3% |
| Sharpe | 5.48 | 5.57 | **6.33** |

### Results (Risk Tolerance = 0.7, aggressive)

| Portfolio Size | AMN | SciPy | Equal Weight |
|----------------|-----|-------|--------------|
| **5 assets** | | | |
| Time | 2.0 ms | 11.6 ms | <1 ms |
| Return | 10.7% | **12.2%** | 9.7% |
| Sharpe | **1.80** | 1.62 | 1.91 |
| **25 assets** | | | |
| Time | **3.6 ms** | 32.2 ms | <1 ms |
| Return | 10.6% | **13.1%** | 8.8% |
| Sharpe | **3.04** | 2.44 | 3.40 |
| **100 assets** | | | |
| Time | **8.5 ms** | 128.2 ms | <1 ms |
| Return | 10.4% | **14.1%** | 8.5% |
| Sharpe | **5.41** | 3.42 | 6.33 |

### Analysis

**SciPy wins on:**
- Better risk-adjusted returns (conservative mode)
- More aggressive return seeking
- Mathematical rigor

**AMN wins on:**
- **Speed: 5-15x faster** for large portfolios
- Zero dependencies
- Better Sharpe ratios in aggressive mode
- Simpler API

**Equal Weight wins on:**
- Simplicity
- Often competitive Sharpe at large scale (diversification benefit)

### Key Insight

For portfolios with 25+ assets, AMN is **5-15x faster** than SciPy while achieving competitive risk-adjusted returns. The speed advantage comes from:
- No matrix inversion
- No gradient computation via finite differences
- No dependency overhead

---

## Code Complexity Comparison

### Scheduling Problem

**AMN (8 lines):**
```python
from amn import Scheduler, Resource, Task, Constraint

scheduler = Scheduler(
    resources=[Resource("A", 40, {"skill1"})],
    tasks=[Task("Job", 4, {"skill1"})],
    constraints=[Constraint.skill_match(), Constraint.capacity(40)]
)
solution = scheduler.optimize()
```

**OR-Tools (40+ lines):**
```python
from ortools.sat.python import cp_model

model = cp_model.CpModel()
x = {}
for i, task in enumerate(tasks):
    for j, resource in enumerate(resources):
        x[i, j] = model.NewBoolVar(f"x_{i}_{j}")

for i in range(len(tasks)):
    model.Add(sum(x[i, j] for j in range(len(resources))) <= 1)

for i, task in enumerate(tasks):
    for j, resource in enumerate(resources):
        if not task.required_skills.issubset(resource.skills):
            model.Add(x[i, j] == 0)

for j, resource in enumerate(resources):
    model.Add(
        sum(x[i, j] * int(tasks[i].duration) for i in range(len(tasks)))
        <= int(resource.capacity)
    )

model.Maximize(sum(x[i, j] for i in range(len(tasks)) for j in range(len(resources))))

solver = cp_model.CpSolver()
status = solver.Solve(model)
```

### Portfolio Allocation

**AMN (5 lines):**
```python
from amn import Allocator, Asset

allocator = Allocator(assets, risk_tolerance=0.5)
solution = allocator.optimize()
weights = allocator.get_weights(solution)
```

**SciPy (25+ lines):**
```python
from scipy.optimize import minimize
import numpy as np

returns = np.array([a.expected_return for a in assets])
risks = np.array([a.risk for a in assets])

def objective(w):
    port_return = np.dot(w, returns)
    port_risk = np.sqrt(np.sum((w * risks) ** 2))
    return -0.5 * port_return + 0.5 * port_risk

constraints = {"type": "eq", "fun": lambda w: np.sum(w) - 1}
bounds = [(0, 1) for _ in range(len(assets))]
w0 = np.ones(len(assets)) / len(assets)

result = minimize(objective, w0, method="SLSQP", 
                  bounds=bounds, constraints=constraints)
weights = dict(zip([a.name for a in assets], result.x))
```

---

## Dependency Comparison

| Library | Dependencies | Install Size |
|---------|--------------|--------------|
| **AMN** | **0** | **~50 KB** |
| OR-Tools | 10+ | ~50 MB |
| SciPy | NumPy + BLAS | ~30 MB |
| CVXPY | NumPy, SciPy, ECOS, SCS | ~100 MB |
| PuLP | None (but needs solver) | ~1 MB |

---

## Conclusions

### Use AMN when:
- ✅ You need **zero dependencies**
- ✅ Problem size is **small-medium** (< 100 items)
- ✅ You want **simple, readable code**
- ✅ You need **multi-objective** balancing
- ✅ "Good enough" solutions are acceptable
- ✅ You're building **prototypes or MVPs**

### Use OR-Tools when:
- ✅ You need **optimal solutions**
- ✅ Problem size is **large** (1000+ items)
- ✅ You have complex **custom constraints**
- ✅ Dependencies are not a concern

### Use SciPy when:
- ✅ You already have NumPy in your stack
- ✅ You need **mathematical rigor**
- ✅ You're doing **continuous optimization**

---

## Running Benchmarks

```bash
cd artificial-muscle-network
pip install -e .
pip install ortools scipy  # for comparisons

python benchmarks/benchmark_scheduling.py
python benchmarks/benchmark_allocation.py
python benchmarks/run_all_benchmarks.py
```
