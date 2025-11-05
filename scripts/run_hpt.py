from quant_system.tuning.hpt import run_optuna_stub


def main():
    def objective(params):
        # Dummy objective: minimize (z-2)^2 + (lookback-30)^2
        return (params["z"] - 2.0) ** 2 + (params["lookback"] - 30) ** 2

    res = run_optuna_stub(objective, trials=20)
    print("HPT Result:", res)


if __name__ == "__main__":
    main()