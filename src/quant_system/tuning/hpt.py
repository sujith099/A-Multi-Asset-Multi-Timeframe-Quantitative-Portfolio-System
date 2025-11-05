from typing import Callable, Dict, Any


def run_optuna_stub(objective: Callable[[Dict[str, Any]], float], trials: int = 10) -> Dict[str, Any]:
    """Minimal stub in case Optuna isn't installed; performs random search."""
    import random
    best = None
    best_score = float("inf")
    for _ in range(trials):
        params = {"z": random.uniform(1.0, 3.0), "lookback": random.randint(10, 50)}
        score = objective(params)
        if score < best_score:
            best_score, best = score, params
    return {"best_score": best_score, "best_params": best}