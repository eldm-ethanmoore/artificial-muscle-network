# Vehicle Routing (Toy Example)

from amn.core.optimizer import AMNOptimizer, Objective
from amn.core.constraints import BoundsConstraint

# Suppose 4 deliveries and 2 vehicles; start with random confidences
selection = [
    [0.8, 0.2],
    [0.1, 0.9],
    [0.6, 0.4],
    [0.3, 0.7],
]

class Compactness(Objective):
    def evaluate(self, y):
        return sum(v * (1 - v) for row in y for v in row)
    def gradient(self, y):
        return [[1 - 2*v for v in row] for row in y]

opt = AMNOptimizer(selection, [BoundsConstraint()], [Compactness(weight=1.0)])
sol = opt.optimize(max_iterations=200)

print("Assignments (row -> chosen col):", sol.assignments)
print("Energy:", sol.energy)
