import numpy as np
import pandas as pd


DEFAULT_NODES = ["Node_A", "Node_B", "Node_C", "Node_D"]

DEFAULT_PARAMS = {
    "Power_Usage": {"mean": 100, "std": 20},
    "Voltage": {"mean": 220, "std": 10},
    "Frequency": {"mean": 50, "std": 0.5},
}


def generate_grid_data(
    nodes=None,
    num_samples=50,
    include_frequency=True,
    params=None,
):
    """Generate simulated smart grid sensor data.

    Parameters
    ----------
    nodes : list[str] | None
        Node names to sample from. Defaults to DEFAULT_NODES.
    num_samples : int
        Number of rows to generate.
    include_frequency : bool
        Whether to include a Frequency column.
    params : dict | None
        Override default distribution parameters. Keys are column names
        ("Power_Usage", "Voltage", "Frequency") mapping to dicts with
        "mean" and "std" keys.

    Returns
    -------
    pd.DataFrame
    """
    if nodes is None:
        nodes = DEFAULT_NODES
    if params is None:
        params = DEFAULT_PARAMS

    data = {
        "Node": np.random.choice(nodes, num_samples),
        "Power_Usage": np.random.normal(
            params.get("Power_Usage", DEFAULT_PARAMS["Power_Usage"])["mean"],
            params.get("Power_Usage", DEFAULT_PARAMS["Power_Usage"])["std"],
            num_samples,
        ),
        "Voltage": np.random.normal(
            params.get("Voltage", DEFAULT_PARAMS["Voltage"])["mean"],
            params.get("Voltage", DEFAULT_PARAMS["Voltage"])["std"],
            num_samples,
        ),
    }

    if include_frequency:
        data["Frequency"] = np.random.normal(
            params.get("Frequency", DEFAULT_PARAMS["Frequency"])["mean"],
            params.get("Frequency", DEFAULT_PARAMS["Frequency"])["std"],
            num_samples,
        )

    return pd.DataFrame(data)
