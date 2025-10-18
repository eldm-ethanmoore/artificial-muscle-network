# Quickstart

Install locally and run a basic scheduler:

```python
from amn import Scheduler, Resource, Task, Constraint

resources = [
    Resource("Alice", 40, {"welding", "assembly"}),
    Resource("Bob", 35, {"painting", "assembly"}),
]

tasks = [
    Task("Job 1", 4, {"welding"}),
    Task("Job 2", 3, {"painting"}),
]

constraints = [Constraint.no_overlap(), Constraint.skill_match(), Constraint.capacity(40)]

scheduler = Scheduler(resources, tasks, constraints)
solution = scheduler.optimize(max_iterations=300)
print(solution.assignments)
```
