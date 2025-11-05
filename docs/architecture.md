# System Architecture Overview

- Event-driven core with `EventEngine` distributing market, signal, order, and fill events.
- `MultiSourceDataHandler` synchronizes multi-asset, multi-timeframe CSV inputs; extensible to live adapters.
- Alphas implement `AlphaBase` interface; five sample alphas included.
- `ExecutionHandler` bridges signals to orders and fills via broker adapters (stubs).
- `PortfolioManager` maintains positions and cash; metrics module builds equity curve.
- Backtesting scripts emit JSON logs for market data, signals, orders, and fills.
- Replay comparator produces `results.json` structure to satisfy replication mandate.
- Tuning and WFO modules provide stubs to integrate Optuna and rolling optimization.