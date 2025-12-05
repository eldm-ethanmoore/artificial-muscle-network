"""Benchmark: Scheduling Problem - AMN vs OR-Tools vs Greedy

Compares performance and solution quality for task assignment problems.
"""
import time
import random
from typing import List, Tuple, Dict, Any

# AMN
from amn import Scheduler, Resource, Task, Constraint

# OR-Tools (if available)
try:
    from ortools.sat.python import cp_model
    HAS_ORTOOLS = True
except ImportError:
    HAS_ORTOOLS = False


def generate_scheduling_problem(
    n_tasks: int,
    n_resources: int,
    n_skills: int = 5,
    seed: int = 42
) -> Tuple[List[Resource], List[Task]]:
    """Generate a random scheduling problem."""
    rng = random.Random(seed)
    
    all_skills = [f"skill_{i}" for i in range(n_skills)]
    
    resources = []
    for i in range(n_resources):
        # Each resource has 2-4 random skills
        num_skills = rng.randint(2, min(4, n_skills))
        skills = set(rng.sample(all_skills, num_skills))
        capacity = rng.randint(30, 50)
        resources.append(Resource(f"R{i}", capacity=capacity, skills=skills))
    
    tasks = []
    for i in range(n_tasks):
        # Each task requires 1-2 skills
        num_required = rng.randint(1, 2)
        required = set(rng.sample(all_skills, num_required))
        duration = rng.randint(2, 8)
        tasks.append(Task(f"T{i}", duration=duration, required_skills=required))
    
    return resources, tasks


def solve_amn(resources: List[Resource], tasks: List[Task], seed: int = 42) -> Dict[str, Any]:
    """Solve with AMN."""
    constraints = [
        Constraint.skill_match(),
        Constraint.capacity(max_hours=50),
        Constraint.no_overlap(),
    ]
    
    start = time.perf_counter()
    scheduler = Scheduler(resources, tasks, constraints, seed=seed)
    solution = scheduler.optimize(max_iterations=500)
    elapsed = time.perf_counter() - start
    
    return {
        "solver": "AMN",
        "time_ms": elapsed * 1000,
        "assignments": len(solution.assignments),
        "iterations": solution.iterations,
        "converged": solution.converged,
        "energy": solution.energy,
    }


def solve_ortools(resources: List[Resource], tasks: List[Task]) -> Dict[str, Any]:
    """Solve with OR-Tools CP-SAT."""
    if not HAS_ORTOOLS:
        return {"solver": "OR-Tools", "error": "not installed"}
    
    start = time.perf_counter()
    
    model = cp_model.CpModel()
    
    # Create assignment variables: x[i][j] = 1 if task i assigned to resource j
    x = {}
    for i, task in enumerate(tasks):
        for j, resource in enumerate(resources):
            x[i, j] = model.NewBoolVar(f"x_{i}_{j}")
    
    # Constraint: Each task assigned to at most one resource
    for i in range(len(tasks)):
        model.Add(sum(x[i, j] for j in range(len(resources))) <= 1)
    
    # Constraint: Skill matching
    for i, task in enumerate(tasks):
        for j, resource in enumerate(resources):
            if not task.required_skills.issubset(resource.skills):
                model.Add(x[i, j] == 0)
    
    # Constraint: Capacity
    for j, resource in enumerate(resources):
        model.Add(
            sum(x[i, j] * int(tasks[i].duration) for i in range(len(tasks)))
            <= int(resource.capacity)
        )
    
    # Objective: Maximize assignments
    model.Maximize(sum(x[i, j] for i in range(len(tasks)) for j in range(len(resources))))
    
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 10.0
    status = solver.Solve(model)
    
    elapsed = time.perf_counter() - start
    
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        assignments = sum(
            1 for i in range(len(tasks)) for j in range(len(resources))
            if solver.Value(x[i, j]) == 1
        )
        return {
            "solver": "OR-Tools",
            "time_ms": elapsed * 1000,
            "assignments": assignments,
            "optimal": status == cp_model.OPTIMAL,
        }
    else:
        return {
            "solver": "OR-Tools",
            "time_ms": elapsed * 1000,
            "error": "no solution",
        }


def solve_greedy(resources: List[Resource], tasks: List[Task]) -> Dict[str, Any]:
    """Solve with a simple greedy heuristic."""
    start = time.perf_counter()
    
    # Sort tasks by duration (longest first)
    sorted_tasks = sorted(enumerate(tasks), key=lambda x: -x[1].duration)
    
    remaining_capacity = [r.capacity for r in resources]
    assignments = []
    
    for task_idx, task in sorted_tasks:
        # Find first resource with matching skills and capacity
        best_resource = None
        for j, resource in enumerate(resources):
            if task.required_skills.issubset(resource.skills):
                if remaining_capacity[j] >= task.duration:
                    best_resource = j
                    break
        
        if best_resource is not None:
            assignments.append((task_idx, best_resource))
            remaining_capacity[best_resource] -= task.duration
    
    elapsed = time.perf_counter() - start
    
    return {
        "solver": "Greedy",
        "time_ms": elapsed * 1000,
        "assignments": len(assignments),
    }


def run_benchmark(sizes: List[Tuple[int, int]], runs: int = 3):
    """Run benchmarks across different problem sizes."""
    print("=" * 80)
    print("SCHEDULING BENCHMARK: AMN vs OR-Tools vs Greedy")
    print("=" * 80)
    print()
    
    results = []
    
    for n_tasks, n_resources in sizes:
        print(f"Problem: {n_tasks} tasks, {n_resources} resources")
        print("-" * 60)
        
        # Generate problem
        resources, tasks = generate_scheduling_problem(n_tasks, n_resources)
        
        # Run each solver multiple times
        amn_results = []
        ortools_results = []
        greedy_results = []
        
        for run in range(runs):
            amn_results.append(solve_amn(resources, tasks, seed=42 + run))
            ortools_results.append(solve_ortools(resources, tasks))
            greedy_results.append(solve_greedy(resources, tasks))
        
        # Average results
        def avg(lst, key):
            vals = [r.get(key, 0) for r in lst if key in r]
            return sum(vals) / len(vals) if vals else 0
        
        print(f"  {'Solver':<12} {'Time (ms)':<12} {'Assigned':<12} {'Notes'}")
        print(f"  {'-'*12} {'-'*12} {'-'*12} {'-'*20}")
        
        print(f"  {'AMN':<12} {avg(amn_results, 'time_ms'):<12.1f} "
              f"{avg(amn_results, 'assignments'):<12.0f} "
              f"iters={avg(amn_results, 'iterations'):.0f}")
        
        if HAS_ORTOOLS:
            print(f"  {'OR-Tools':<12} {avg(ortools_results, 'time_ms'):<12.1f} "
                  f"{avg(ortools_results, 'assignments'):<12.0f} "
                  f"optimal={ortools_results[0].get('optimal', 'N/A')}")
        
        print(f"  {'Greedy':<12} {avg(greedy_results, 'time_ms'):<12.1f} "
              f"{avg(greedy_results, 'assignments'):<12.0f}")
        
        print()
        
        results.append({
            "n_tasks": n_tasks,
            "n_resources": n_resources,
            "amn": amn_results,
            "ortools": ortools_results,
            "greedy": greedy_results,
        })
    
    return results


if __name__ == "__main__":
    sizes = [
        (10, 3),
        (25, 5),
        (50, 10),
        (100, 15),
        (200, 20),
    ]
    
    run_benchmark(sizes)
