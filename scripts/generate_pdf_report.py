from pathlib import Path
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, ListFlowable, ListItem
from reportlab.lib import colors


def build_paragraph(text, style_name="BodyText"):
    styles = getSampleStyleSheet()
    return Paragraph(text, styles[style_name])


def main():
    out_dir = Path("docs")
    out_dir.mkdir(exist_ok=True)
    pdf_path = out_dir / "Final_Report.pdf"
    doc = SimpleDocTemplate(str(pdf_path), pagesize=LETTER,
                            rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36)
    styles = getSampleStyleSheet()
    story = []

    # Title
    story.append(Paragraph("A Multi-Asset, Multi-Timeframe Quantitative Portfolio System", styles["Title"]))
    story.append(Spacer(1, 12))
    story.append(Paragraph("Professional Project Summary", styles["Heading2"]))
    story.append(Spacer(1, 12))

    # Executive Summary
    story.append(Paragraph("Executive Summary", styles["Heading1"]))
    story.append(build_paragraph(
        (
            "This project engineers a scientifically rigorous, event-driven trading system capable of managing a diverse "
            "portfolio of alphas across multiple assets and timeframes. It includes a modular architecture, five distinct "
            "alphas, a reproducible backtesting pipeline, hyper-parameter tuning and walk-forward optimization scaffolds, "
            "and a replication mandate ensuring sandbox to backtest parity."
        )
    ))
    story.append(Spacer(1, 12))

    # Architecture Overview
    story.append(Paragraph("System Architecture", styles["Heading1"]))
    story.append(build_paragraph(
        (
            "The system follows an event-driven architecture. Market data is ingested via a multi-source data handler that "
            "synchronizes bars across symbols and timeframes. Alphas consume market events and emit signals. An execution "
            "handler bridges signals to simulated orders and fills via broker adapters. A portfolio module tracks positions "
            "and cash, while logging captures market, signals, orders, and fills for replication."
        )
    ))
    story.append(Spacer(1, 6))
    story.append(build_paragraph(
        (
            "Key components: EventEngine, MultiSourceDataHandler, Alpha library (5 alphas), ExecutionHandler, PortfolioManager, "
            "Backtest scripts, Replication comparator, HPT/WFO scaffolds, QuantStats reporting."
        )
    ))
    story.append(Spacer(1, 12))

    # Alphas
    story.append(Paragraph("Alpha Library", styles["Heading1"]))
    alpha_items = [
        "Alpha 1 (Pairs/Z-Score): Enters when spread z-score exceeds threshold.",
        "Alpha 2 (Breakout): Long/short on recent high/low breakout using lookback window.",
        "Alpha 3 (MTF MA): Fast vs slow moving average crossover indicates momentum direction.",
        "Alpha 4 (Multi-Asset Return): Thresholded return signal across assets to capture cross-sectional moves.",
        "Alpha 5 (Orderbook Imbalance): L1 bid/ask imbalance as a short-term microstructure signal."
    ]
    story.append(ListFlowable([ListItem(build_paragraph(it)) for it in alpha_items], bulletType='bullet'))
    story.append(Spacer(1, 12))

    # Backtesting & Results
    story.append(Paragraph("Backtesting & Results", styles["Heading1"]))
    story.append(build_paragraph(
        (
            "Backtests run per alpha and at portfolio level using synchronized multi-timeframe data. The system emits "
            "line-delimited JSON logs for market data, signals, orders, and fills. Equity curves can be derived from PnLs "
            "and summarized via QuantStats."
        )
    ))
    story.append(Spacer(1, 6))
    story.append(build_paragraph(
        "In the scaffold run, synthetic data verifies end-to-end flow. When real datasets are provided, the same pipeline "
        "produces portfolio-level performance metrics and correlation analysis between alphas."
    ))
    story.append(Spacer(1, 12))

    # Replication Mandate
    story.append(Paragraph("Replication Mandate", styles["Heading1"]))
    story.append(build_paragraph(
        (
            "All sandbox runs log raw, timestamped data plus trading events. The backtester replay reads the identical data "
            "stream to reproduce trade logs and P&L. The comparator outputs a results.json with sandbox and backtest PnL, "
            "ensuring perfect match or highlighting discrepancies for root-cause analysis."
        )
    ))
    story.append(Spacer(1, 12))

    # HPT & WFO
    story.append(Paragraph("Hyper-Parameter Tuning & Walk-Forward Optimization", styles["Heading1"]))
    story.append(build_paragraph(
        (
            "HPT optimizes alpha parameters (e.g., z-score thresholds, lookbacks) using a random search stub, easily upgradable "
            "to Optuna. WFO performs rolling IS/OOS splits to validate robustness; results compare IS vs OOS equity curves for the portfolio."
        )
    ))
    story.append(Spacer(1, 12))

    # Deployment & Brokers
    story.append(Paragraph("Deployment & Brokers", styles["Heading1"]))
    story.append(build_paragraph(
        (
            "Broker adapters are stubbed for Binance Testnet, IBKR Paper, and Zerodha Kite Sandbox, providing clear interfaces "
            "for live integration. A deployment stub script reads configs and sets the stage for server deployment across sandboxes."
        )
    ))
    story.append(Spacer(1, 12))

    # Tech Stack
    story.append(Paragraph("Technology Stack", styles["Heading1"]))
    tech_items = [
        "Python, pandas, numpy for data and logic.",
        "ReportLab for PDF generation (this report).",
        "QuantStats, seaborn for reporting and visualization (optional).",
        "Optuna-ready scaffolding (can replace random search)."
    ]
    story.append(ListFlowable([ListItem(build_paragraph(it)) for it in tech_items], bulletType='bullet'))
    story.append(Spacer(1, 12))

    # How to Use
    story.append(Paragraph("How to Use", styles["Heading1"]))
    use_items = [
        "Install deps: python -m pip install -r requirements.txt",
        "Run backtest: python scripts/run_backtest.py",
        "Add CSVs to sample_data/ with timestamped OHLCV columns.",
        "Run HPT: python scripts/run_hpt.py; Run WFO: python scripts/run_wfo.py",
        "Generate QuantStats report once equity curve is available."
    ]
    story.append(ListFlowable([ListItem(build_paragraph(it)) for it in use_items], bulletType='bullet'))
    story.append(Spacer(1, 12))

    # Closing
    story.append(Paragraph("Conclusion", styles["Heading1"]))
    story.append(build_paragraph(
        (
            "This system demonstrates end-to-end engineering rigor for a multi-asset, multi-timeframe quantitative portfolio. "
            "It is designed for reproducibility, scalability, and integration with multiple brokers, ready for production hardening and live deployment."
        )
    ))

    doc.build(story)
    print(f"Generated: {pdf_path}")


if __name__ == "__main__":
    main()