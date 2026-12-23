import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib

# Generate Sample Dataset
np.random.seed(42)

data = []

for i in range(1000):

    demand = np.random.randint(10, 100)
    stock = np.random.randint(5, 200)
    competitor_price = np.random.randint(100, 2000)
    base_price = np.random.randint(100, 2000)

    # Calculate recommended price
    if demand > 70 and stock < 50:
        price = base_price * 1.20
    elif demand < 30 and stock > 100:
        price = base_price * 0.85
    else:
        price = base_price

    data.append([
        demand,
        stock,
        competitor_price,
        base_price,
        price
    ])

df = pd.DataFrame(
    data,
    columns=[
        "Demand",
        "Stock",
        "Competitor_Price",
        "Base_Price",
        "Recommended_Price"
    ]
)

# Train Machine Learning Model
X = df[
    [
        "Demand",
        "Stock",
        "Competitor_Price",
        "Base_Price"
    ]
]

y = df["Recommended_Price"]

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

# Save Model
joblib.dump(model, "pricing_model.pkl")

print("Dynamic Pricing Model Trained Successfully!")
print("Model saved as pricing_model.pkl")