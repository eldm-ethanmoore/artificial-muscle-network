# Nurse Scheduling (Example)

from amn import Scheduler, Resource, Task, Constraint

nurses = [
    Resource("Nurse A", capacity=36, skills={"nursing", "icu"}),
    Resource("Nurse B", capacity=36, skills={"nursing"}),
    Resource("Nurse C", capacity=24, skills={"nursing"}),
]

shifts = [
    Task("ICU Shift", duration=12, required_skills={"icu"}),
    Task("Ward Day", duration=8, required_skills={"nursing"}),
    Task("Ward Night", duration=8, required_skills={"nursing"}),
]

constraints = [
    Constraint.no_overlap(),
    Constraint.skill_match(),
    Constraint.capacity(max_hours=36),
]

scheduler = Scheduler(nurses, shifts, constraints, seed=7)
solution = scheduler.optimize(max_iterations=300)

print("Assignments:")
for task, res in solution.assignments:
    print(f"- {task.name} -> {res.name}")
print(f"Energy: {solution.energy:.3f}; Converged: {solution.converged}")
