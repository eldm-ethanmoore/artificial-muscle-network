# API Reference

## amn.Optimizer
- optimize(max_iterations=500, tolerance=1e-4) -> Solution
- decode() -> List[Tuple[int, int]]

## amn.Scheduler
- optimize(max_iterations=500, tolerance=1e-4) -> Solution

## amn.Resource
- name: str, capacity: float, skills: Set[str]

## amn.Task
- name: str, duration: float, required_skills: Set[str]

## amn.Constraint
- no_overlap(), skill_match(), capacity(max_hours)
