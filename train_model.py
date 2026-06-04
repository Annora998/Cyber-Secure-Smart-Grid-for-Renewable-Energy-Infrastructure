from sklearn.ensemble import IsolationForest
import joblib

from utils.grid_data_generator import generate_grid_data

data = generate_grid_data(
    nodes=["Train_Node"],
    num_samples=500,
    include_frequency=True,
)

# Drop the Node column — only numeric features are used for training
data = data.drop(columns=["Node"])

model = IsolationForest(contamination=0.05)
model.fit(data)

joblib.dump(model, "model.pkl")

print("Model trained and saved")
