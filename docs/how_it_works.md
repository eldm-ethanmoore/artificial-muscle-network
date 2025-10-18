# How It Works

AMN minimizes an energy function composed of weighted objectives. Each objective provides:
- evaluate(y): scalar energy
- gradient(y): matrix of partial derivatives

Update rule (per step):
1. Compute forces = -sum(weight * gradient)
2. Momentum update: v += forces * dt; y += v * dt
3. Project y with constraints (bounds, masks, capacities, etc.)
4. Clip to [0,1] for safety

Convergence: stop when energy change over a window < tolerance.

Decoding: convert continuous assignments to discrete decisions (e.g., argmax per task with capacity checks).
