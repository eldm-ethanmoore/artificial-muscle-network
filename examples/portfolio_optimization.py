# Portfolio Optimization (Toy Example)

from amn.core.optimizer import AMNOptimizer, Objective
from amn.core.constraints import BoundsConstraint

# Single-row weights for 4 assets
weights = [[0.25, 0.25, 0.25, 0.25]]
expected_returns = [0.10, 0.08, 0.12, 0.06]
# toy covariance diagonal (risk)
risk = [0.05, 0.04, 0.07, 0.03]

class ReturnObjective(Objective):
    # Maximize return => minimize negative return
    def evaluate(self, y):
        row = y[0]
        return -sum(r*w for r, w in zip(expected_returns, row))
    def gradient(self, y):
        return [[-r for r in expected_returns]]

class RiskObjective(Objective):
    def evaluate(self, y):
        row = y[0]
        return sum(rv*(w**2) for rv, w in zip(risk, row))
    def gradient(self, y):
        row = y[0]
        return [[2*rv*w for rv, w in zip(risk, row)]]

class BudgetNormalize(Objective):
    # Encourage sum(weights)=1
    def evaluate(self, y):
        s = sum(y[0])
        d = s - 1.0
        return d*d
    def gradient(self, y):
        s = sum(y[0])
        return [[2*(s-1.0) for _ in y[0]]]

opt = AMNOptimizer(
    variables=weights,
    constraints=[BoundsConstraint(0.0, 1.0)],
    objectives=[ReturnObjective(1.0), RiskObjective(0.5), BudgetNormalize(2.0)],
)
sol = opt.optimize(max_iterations=300)
print("Weights:", sol.assignments)  # indices selected by argmax (not the weights); inspect opt.y for continuous
print("Energy:", sol.energy)
