from pathlib import Path
import json
from typing import Dict, Any


def compare_trade_logs(sandbox_log: Path, backtest_log: Path) -> Dict[str, Any]:
    """
    Compare two trade logs line-by-line for equality of fills and PnL aggregation.
    Returns a dict structured like the assignment's results.json.
    """
    def load(path: Path):
        if not path.exists():
            return []
        return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]

    s_logs = load(sandbox_log)
    b_logs = load(backtest_log)
    s_pnl = sum([it.get("pnl", 0.0) for it in s_logs])
    b_pnl = sum([it.get("pnl", 0.0) for it in b_logs])
    match = "PASS" if s_logs == b_logs and abs(s_pnl - b_pnl) < 1e-6 else "FAIL"
    return {
        "portfolio_pnl": {
            "sandbox_pnl": round(s_pnl, 2),
            "backtest_pnl": round(b_pnl, 2),
            "pnl_match": match,
        }
    }