import yaml
from pathlib import Path


def main():
    cfg_path = Path("configs/config.yml")
    cfg = yaml.safe_load(cfg_path.read_text(encoding="utf-8")) if cfg_path.exists() else {}
    print("Preparing sandbox deployment for 5 alphas...")
    print("Binance:", cfg.get("brokers", {}).get("binance", {}))
    print("IBKR:", cfg.get("brokers", {}).get("ibkr", {}))
    print("Zerodha:", cfg.get("brokers", {}).get("zerodha", {}))
    print("Data directory:", cfg.get("data", {}).get("csv_dir", "sample_data"))
    print("This is a stub. Integrate real broker SDKs and server scheduler.")


if __name__ == "__main__":
    main()