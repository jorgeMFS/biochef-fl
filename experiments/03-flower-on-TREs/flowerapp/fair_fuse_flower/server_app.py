from pathlib import Path
from types import SimpleNamespace

from flwr.app import Context
from flwr.compat.server import ServerAppComponents
from flwr.server import ServerConfig
from flwr.serverapp import ServerApp

from .core import (
    NUM_CLIENTS,
    AuditedFedAvg,
    save_round_summary,
    save_run_metadata,
    weighted_average,
)


class DeploymentFedAvg(AuditedFedAvg):
    def __init__(self, *, output_dir: str, final_round: int, **kwargs):
        super().__init__(output_dir=output_dir, **kwargs)
        self.final_round = final_round

    def aggregate_evaluate(self, server_round, results, failures):
        aggregated = super().aggregate_evaluate(server_round, results, failures)
        if server_round == self.final_round:
            save_round_summary(self.output_dir)
        return aggregated


def server_fn(context: Context):
    run_config = context.run_config
    rounds = int(run_config["num-server-rounds"])
    learning_rate = float(run_config["learning-rate"])
    seed = int(run_config["seed"])
    reset_optimizer = bool(run_config["reset-optimizer"])
    train_only_scaler = not bool(run_config["full-series-scaler"])

    run_dir = Path(run_config["output-dir"]) / f"run_{context.run_id}"
    run_dir.mkdir(parents=True, exist_ok=True)
    save_run_metadata(
        str(run_dir),
        SimpleNamespace(
            seed=seed,
            lr=learning_rate,
            reset_optimizer=reset_optimizer,
            train_only_scaler=train_only_scaler,
            rounds=rounds,
        ),
        "Configured separately on each SuperNode",
    )

    strategy = DeploymentFedAvg(
        output_dir=str(run_dir),
        final_round=rounds,
        fraction_fit=1.0,
        fraction_evaluate=1.0,
        min_fit_clients=NUM_CLIENTS,
        min_evaluate_clients=NUM_CLIENTS,
        min_available_clients=NUM_CLIENTS,
        on_evaluate_config_fn=lambda server_round: {"server_round": server_round},
        evaluate_metrics_aggregation_fn=weighted_average,
    )
    return ServerAppComponents(
        config=ServerConfig(num_rounds=rounds),
        strategy=strategy,
    )


app = ServerApp(server_fn=server_fn)
