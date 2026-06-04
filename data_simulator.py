from utils.grid_data_generator import generate_grid_data


def generate_data():
    """Generate a small grid dataset without frequency for basic analysis."""
    return generate_grid_data(
        nodes=["Grid A", "Grid B", "Grid C", "Grid D"],
        num_samples=20,
        include_frequency=False,
        params={
            "Power_Usage": {"mean": 100, "std": 15},
            "Voltage": {"mean": 220, "std": 5},
        },
    )
