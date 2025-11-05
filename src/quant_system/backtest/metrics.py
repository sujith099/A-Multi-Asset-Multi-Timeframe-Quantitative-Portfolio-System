from typing import List


def equity_curve_from_pnl(pnls: List[float]) -> List[float]:
    eq = []
    total = 0.0
    for p in pnls:
        total += p
        eq.append(total)
    return eq