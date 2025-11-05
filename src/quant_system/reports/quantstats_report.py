def try_quantstats_report(equity: list, output_html: str) -> bool:
    try:
        import quantstats as qs
        import pandas as pd
        s = pd.Series(equity)
        qs.reports.html(s.pct_change().fillna(0), output=output_html, title="Portfolio Report")
        return True
    except Exception:
        return False