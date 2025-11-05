from quant_system.wfo.wfo import rolling_windows


def main():
    windows = rolling_windows(n=1000, window=200, step=100)
    print("WFO windows:", windows[:5], "...")


if __name__ == "__main__":
    main()