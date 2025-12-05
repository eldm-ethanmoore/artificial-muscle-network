"""Benchmark: Portfolio Allocation - AMN vs SciPy vs Equal Weight

Compares performance and solution quality for portfolio optimization.
"""
import time
import random
from typing import List, Dict, Any

# AMN
from amn import Allocator, Asset

# SciPy (if available)
try:
    from scipy.optimize import minimize
    import numpy as np
    HAS_SCIPY = True
except ImportError:
    HAS_SCIPY = False


def generate_portfolio_problem(n_assets: int, seed: int = 42) -> List[Asset]:
    """Generate a random portfolio problem."""
    rng = random.Random(seed)
    
    assets = []
    for i in range(n_assets):
        # Random return between 2% and 15%
        expected_return = rng.uniform(0.02, 0.15)
        # Risk roughly correlated with return (higher return = higher risk)
        risk = expected_return * rng.uniform(0.8, 2.0)
        assets.append(Asset(f"Asset_{i}", expected_return=expected_return, risk=risk))
    
    return assets


def solve_amn(assets: List[Asset], risk_tolerance: float, seed: int = 42) -> Dict[str, Any]:
    """Solve with AMN."""
    start = time.perf_counter()
    
    allocator = Allocator(assets, risk_tolerance=risk_tolerance, seed=seed)
    solution = allocator.optimize(max_iterations=500)
    
    elapsed = time.perf_counter() - start
    
    weights = allocator.get_weights(solution)
    exp_return = allocator.expected_return(solution)
    exp_risk = allocator.expected_risk(solution)
    
    return {
        "solver": "AMN",
        "time_ms": elapsed * 1000,
        "expected_return": exp_return,
        "expected_risk": exp_risk,
        "sharpe": exp_return / exp_risk if exp_risk > 0 else 0,
        "iterations": solution.iterations,
        "weights": weights,
    }


def solve_scipy(assets: List[Asset], risk_tolerance: float) -> Dict[str, Any]:
    """Solve with SciPy optimization."""
    if not HAS_SCIPY:
        return {"solver": "SciPy", "error": "not installed"}
    
    start = time.perf_counter()
    
    n = len(assets)
    returns = np.array([a.expected_return for a in assets])
    risks = np.array([a.risk for a in assets])
    
    def objective(w):
        # Minimize: -risk_tolerance * return + (1-risk_tolerance) * risk
        port_return = np.dot(w, returns)
        port_risk = np.sqrt(np.sum((w * risks) ** 2))
        return -risk_tolerance * port_return + (1 - risk_tolerance) * port_risk
    
    # Constraints: weights sum to 1
    constraints = {"type": "eq", "fun": lambda w: np.sum(w) - 1}
    
    # Bounds: 0 <= w <= 1
    bounds = [(0, 1) for _ in range(n)]
    
    # Initial guess: equal weight
    w0 = np.ones(n) / n
    
    result = minimize(
        objective, w0,
        method="SLSQP",
        bounds=bounds,
        constraints=constraints,
        options={"maxiter": 500}
    )
    
    elapsed = time.perf_counter() - start
    
    weights = result.x
    exp_return = float(np.dot(weights, returns))
    exp_risk = float(np.sqrt(np.sum((weights * risks) ** 2)))
    
    return {
        "solver": "SciPy",
        "time_ms": elapsed * 1000,
        "expected_return": exp_return,
        "expected_risk": exp_risk,
        "sharpe": exp_return / exp_risk if exp_risk > 0 else 0,
        "converged": result.success,
        "weights": {assets[i].name: float(weights[i]) for i in range(n)},
    }


def solve_equal_weight(assets: List[Asset]) -> Dict[str, Any]:
    """Solve with equal weight (1/N) portfolio."""
    start = time.perf_counter()
    
    n = len(assets)
    weight = 1.0 / n
    
    exp_return = sum(a.expected_return * weight for a in assets)
    exp_risk = sum((a.risk * weight) ** 2 for a in assets) ** 0.5
    
    elapsed = time.perf_counter() - start
    
    return {
        "solver": "Equal Weight",
        "time_ms": elapsed * 1000,
        "expected_return": exp_return,
        "expected_risk": exp_risk,
        "sharpe": exp_return / exp_risk if exp_risk > 0 else 0,
        "weights": {a.name: weight for a in assets},
    }


def run_benchmark(sizes: List[int], risk_tolerances: List[float], runs: int = 3):
    """Run benchmarks across different portfolio sizes."""
    print("=" * 80)
    print("PORTFOLIO ALLOCATION BENCHMARK: AMN vs SciPy vs Equal Weight")
    print("=" * 80)
    print()
    
    results = []
    
    for n_assets in sizes:
        print(f"Portfolio: {n_assets} assets")
        print("-" * 70)
        
        assets = generate_portfolio_problem(n_assets)
        
        for risk_tol in risk_tolerances:
            print(f"\n  Risk Tolerance: {risk_tol}")
            print(f"  {'Solver':<14} {'Time (ms)':<10} {'Return':<10} {'Risk':<10} {'Sharpe':<10}")
            print(f"  {'-'*14} {'-'*10} {'-'*10} {'-'*10} {'-'*10}")
            
            # Run each solver
            amn_results = []
            scipy_results = []
            equal_results = []
            
            for run in range(runs):
                amn_results.append(solve_amn(assets, risk_tol, seed=42 + run))
                scipy_results.append(solve_scipy(assets, risk_tol))
                equal_results.append(solve_equal_weight(assets))
            
            def avg(lst, key):
                vals = [r.get(key, 0) for r in lst if key in r and r.get(key) is not None]
                return sum(vals) / len(vals) if vals else 0
            
            print(f"  {'AMN':<14} {avg(amn_results, 'time_ms'):<10.2f} "
                  f"{avg(amn_results, 'expected_return'):<10.2%} "
                  f"{avg(amn_results, 'expected_risk'):<10.2%} "
                  f"{avg(amn_results, 'sharpe'):<10.3f}")
            
            if HAS_SCIPY:
                print(f"  {'SciPy':<14} {avg(scipy_results, 'time_ms'):<10.2f} "
                      f"{avg(scipy_results, 'expected_return'):<10.2%} "
                      f"{avg(scipy_results, 'expected_risk'):<10.2%} "
                      f"{avg(scipy_results, 'sharpe'):<10.3f}")
            
            print(f"  {'Equal Weight':<14} {avg(equal_results, 'time_ms'):<10.2f} "
                  f"{avg(equal_results, 'expected_return'):<10.2%} "
                  f"{avg(equal_results, 'expected_risk'):<10.2%} "
                  f"{avg(equal_results, 'sharpe'):<10.3f}")
        
        print()
        
        results.append({
            "n_assets": n_assets,
            "amn": amn_results,
            "scipy": scipy_results,
            "equal": equal_results,
        })
    
    return results


if __name__ == "__main__":
    sizes = [5, 10, 25, 50, 100]
    risk_tolerances = [0.3, 0.7]
    
    run_benchmark(sizes, risk_tolerances)
