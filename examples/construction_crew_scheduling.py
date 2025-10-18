# Construction Crew Scheduling (Example)

from amn import Scheduler, Resource, Task, Constraint

resources = [
    Resource("Crew A", capacity=40, skills={"welding", "assembly"}),
    Resource("Crew B", capacity=35, skills={"painting", "assembly"}),
    Resource("Crew C", capacity=30, skills={"assembly"}),
]

tasks = [
    Task("Bridge weld", duration=8, required_skills={"welding"}),
    Task("Primer coat", duration=6, required_skills={"painting"}),
    Task("Assembly line 1", duration=10, required_skills={"assembly"}),
    Task("Assembly line 2", duration=10, required_skills={"assembly"}),
]

constraints = [
    Constraint.no_overlap(),
    Constraint.skill_match(),
    Constraint.capacity(max_hours=40),
]

scheduler = Scheduler(resources, tasks, constraints, seed=42)
solution = scheduler.optimize(max_iterations=300)

print("Assignments:")
for task, res in solution.assignments:
    print(f"- {task.name} -> {res.name}")
print(f"Energy: {solution.energy:.3f}; Converged: {solution.converged}; Iterations: {solution.iterations}")
