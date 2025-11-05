from pathlib import Path
from quant_system.core.event_engine import EventEngine, SignalEvent, OrderEvent
from quant_system.core.data_handler import MultiSourceDataHandler
from quant_system.core.execution import ExecutionHandler
from quant_system.core.broker import BinanceBrokerAdapter
from quant_system.core.logger import JsonLogger
from quant_system.alphas.alpha1_pairs import AlphaPairs
from quant_system.alphas.alpha2_breakout import AlphaBreakout
from quant_system.alphas.alpha3_mtf import AlphaMTF
from quant_system.alphas.alpha4_multi_asset import AlphaMultiAsset
from quant_system.alphas.alpha5_orderbook import AlphaOrderbook


def main():
    base = Path("logs")
    base.mkdir(exist_ok=True)
    logger = JsonLogger(base)

    engine = EventEngine()
    broker = BinanceBrokerAdapter()
    broker.connect()
    exec_handler = ExecutionHandler(engine, broker)

    # Register order handler
    engine.register_handler(exec_handler.on_order)

    # Simple signal -> order bridge
    def signal_to_order(ev):
        if ev.type == "SIGNAL":
            order = OrderEvent(
                type="ORDER",
                payload={"price": ev.payload.get("close", 0.0)},
                symbol=ev.symbol,
                side="BUY" if ev.payload["direction"] == "LONG" else "SELL",
                size=ev.payload.get("size", 1),
                timestamp=ev.timestamp,
            )
            engine.put(order)

    engine.register_handler(signal_to_order)

    # Alphas
    alphas = [AlphaPairs(), AlphaBreakout(), AlphaMTF(), AlphaMultiAsset(), AlphaOrderbook()]

    def alpha_handler(ev):
        if ev.type != "MARKET_DATA":
            return
        for a in alphas:
            sig = a.on_bar(ev.symbol, ev.timeframe, ev.payload)
            if sig:
                engine.put(
                    SignalEvent(
                        type="SIGNAL",
                        payload={**sig, **ev.payload},
                        symbol=ev.symbol,
                        direction=sig["direction"],
                        strength=sig["strength"],
                        timestamp=ev.timestamp,
                    )
                )

    engine.register_handler(alpha_handler)

    # Data
    dh = MultiSourceDataHandler(engine)
    sample_dir = Path("sample_data")
    sample_dir.mkdir(exist_ok=True)
    # Expect user to put CSVs here; we include a tiny synthetic if not present.
    csv1 = sample_dir / "BTCUSDT_1m.csv"
    if not csv1.exists():
        csv1.write_text("timestamp,open,high,low,close,volume\n1,100,101,99,100.5,10\n2,100.5,102,100,101.5,12\n3,101.5,103,101,102.0,8\n", encoding="utf-8")
    dh.add_csv_source("BTCUSDT", "1m", csv1)

    # Run
    while True:
        ev = dh.next()
        if ev is None:
            break
        engine.run_until_empty()
        # log market data and events
        logger.log("market_data.jsonl", {"symbol": ev.symbol, "timeframe": ev.timeframe, "payload": ev.payload})
    print("Backtest completed. Logs in ./logs")


if __name__ == "__main__":
    main()