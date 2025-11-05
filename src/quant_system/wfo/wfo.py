from typing import List, Tuple


def rolling_windows(n: int, window: int, step: int) -> List[Tuple[int, int]]:
    res = []
    i = 0
    while i + window <= n:
        res.append((i, i + window))
        i += step
    return res