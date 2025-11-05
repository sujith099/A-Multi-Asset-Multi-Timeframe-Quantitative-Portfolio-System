from typing import Dict, List, Tuple, Optional
import pandas as pd
from pathlib import Path
from .event_engine import MarketDataEvent, EventEngine, Event


class MultiSourceDataHandler:
    """
    Aggregates data across multiple symbols and timeframes.
    Supports CSV-based offline data and can be extended to live adapters.
    """

    def __init__(self, engine: EventEngine) -> None:
        self.engine = engine
        self.sources: Dict[Tuple[str, str], pd.DataFrame] = {}
        self.cursors: Dict[Tuple[str, str], int] = {}

    def add_csv_source(self, symbol: str, timeframe: str, csv_path: Path) -> None:
        df = pd.read_csv(csv_path)
        # Expect columns: timestamp, open, high, low, close, volume
        if "timestamp" not in df.columns:
            raise ValueError("CSV must include a 'timestamp' column")
        df = df.sort_values("timestamp").reset_index(drop=True)
        self.sources[(symbol, timeframe)] = df
        self.cursors[(symbol, timeframe)] = 0

    def next(self) -> Optional[Event]:
        """Emit the next chronological bar across all sources."""
        next_rows = []
        for key, df in self.sources.items():
            cur = self.cursors[key]
            if cur < len(df):
                row = df.iloc[cur]
                next_rows.append((key, row))
        if not next_rows:
            return None
        # pick the earliest timestamp
        key, row = min(next_rows, key=lambda kr: kr[1]["timestamp"])
        symbol, timeframe = key
        self.cursors[key] += 1
        ev = MarketDataEvent(
            type="MARKET_DATA",
            payload=row.to_dict(),
            symbol=symbol,
            timeframe=timeframe,
            timestamp=row["timestamp"],
        )
        self.engine.put(ev)
        return ev

    def run(self) -> None:
        while True:
            ev = self.next()
            if ev is None:
                break