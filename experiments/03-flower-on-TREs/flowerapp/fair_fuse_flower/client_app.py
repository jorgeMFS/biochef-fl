import random
from pathlib import Path

import numpy as np
import torch
from flwr.app import Context
from flwr.clientapp import ClientApp

from .core import FlowerClient, REGIONS


def client_fn(context: Context):
    region = context.node_config["region"]
    if region not in REGIONS:
        raise ValueError(f"Unknown client region: {region}")

    data_path = Path(context.node_config["data-path"])
    if not data_path.is_file():
        raise FileNotFoundError(f"Client data file does not exist: {data_path}")

    run_config = context.run_config
    seed = int(run_config["seed"])
    region_seed = seed + REGIONS.index(region)
    random.seed(region_seed)
    np.random.seed(region_seed)
    torch.manual_seed(region_seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(region_seed)

    return FlowerClient(
        region=region,
        data_path=str(data_path),
        learning_rate=float(run_config["learning-rate"]),
        reset_optimizer=bool(run_config["reset-optimizer"]),
        train_only_scaler=not bool(run_config["full-series-scaler"]),
        seed=seed,
        context=context,
    ).to_client()


app = ClientApp(client_fn=client_fn)
